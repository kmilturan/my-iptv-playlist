#!/usr/bin/env python3
"""
Parallel standalone IPTV playlist validator using ffprobe.

Preserves #EXTVLCOPT headers, checks streams concurrently, appends clean
resolution info only when missing, and never overwrites the playlist with
an empty file if ffprobe is unavailable or all probes fail.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from scripts.build_playlist import parse_m3u, probe_stream, write_text_atomic

RES_PRESENT_RE = re.compile(r"\b(\d{3,4}[pi]|\d{3,4}x\d{3,4})\b", re.IGNORECASE)


def validate_playlist(
    input_path: Path,
    output_path: Path,
    workers: int = 12,
    timeout: int = 6,
    append_resolution: bool = False,
) -> int:
    if shutil.which("ffprobe") is None:
        print("HATA: ffprobe bulunamadı! Lütfen ffmpeg paketini kurun.", file=sys.stderr)
        return 1
    if not input_path.exists():
        print(f"HATA: {input_path} bulunamadı!", file=sys.stderr)
        return 1

    content = input_path.read_text(encoding="utf-8")
    header_line = content.splitlines()[0] if content.startswith("#EXTM3U") else "#EXTM3U"
    entries = parse_m3u(content)
    print(f"Toplam {len(entries)} kanal paralel test ediliyor (workers={workers}, timeout={timeout}s)...")

    working_blocks: list[tuple[int, str]] = []
    broken_count = 0

    with ThreadPoolExecutor(max_workers=workers) as ex:
        future_map = {
            ex.submit(probe_stream, entry.url, entry.vlcopts, timeout): (idx, entry)
            for idx, entry in enumerate(entries)
        }
        for fut in as_completed(future_map):
            idx, entry = future_map[fut]
            res = fut.result()
            if res.ok:
                display = entry.name
                if append_resolution and res.height > 0 and not RES_PRESENT_RE.search(display):
                    display = f"{display} ({res.height}p)"
                attrs = []
                if entry.tvg_id:
                    attrs.append(f'tvg-id="{entry.tvg_id}"')
                attrs.append(f'tvg-name="{display}"')
                if entry.tvg_logo:
                    attrs.append(f'tvg-logo="{entry.tvg_logo}"')
                if entry.group_title:
                    attrs.append(f'group-title="{entry.group_title}"')
                block = "\n".join([f'#EXTINF:-1 {" ".join(attrs)},{display}', *entry.vlcopts, entry.url]) + "\n"
                working_blocks.append((idx, block))
                print(f"  ✅ {display} ({res.width}x{res.height}, {res.latency_ms} ms)")
            else:
                broken_count += 1
                print(f"  ❌ {entry.name}: {res.error}")

    if not working_blocks:
        print("GÜVENLİK UYARISI: Hiçbir çalışan yayın bulunamadı, hedef dosya değiştirilmedi.", file=sys.stderr)
        return 1

    working_blocks.sort(key=lambda x: x[0])
    write_text_atomic(output_path, header_line + "\n" + "".join(b for _, b in working_blocks))
    print(f"\nTamamlandı! Çalışan: {len(working_blocks)}, Elenen: {broken_count} -> {output_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an M3U playlist concurrently with ffprobe.")
    parser.add_argument("-i", "--input", type=Path, default=Path("playlist.m3u"), help="Input M3U file.")
    parser.add_argument("-o", "--output", type=Path, default=Path("playlist_verified.m3u"), help="Output M3U file.")
    parser.add_argument("--workers", type=int, default=12, help="Parallel worker count.")
    parser.add_argument("--timeout", type=int, default=6, help="Per-stream timeout in seconds.")
    parser.add_argument("--append-resolution", action="store_true", help="Append detected height (e.g. 1080p) to name.")
    args = parser.parse_args()
    return validate_playlist(args.input, args.output, args.workers, args.timeout, args.append_resolution)


if __name__ == "__main__":
    raise SystemExit(main())
