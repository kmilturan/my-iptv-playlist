#!/usr/bin/env python3
"""
Automated AZ/TR IPTV playlist & trimmed XMLTV EPG builder.

Pure Python standard library (uses system `ffprobe` for live stream checks).
Generates:
  - playlist.m3u        (primary + Ehtiyat backup streams, root URL preserved)
  - playlist_clean.m3u  (single best-scored stream per channel)
  - epg.xml.gz          (compact XMLTV EPG trimmed to playlist channels)
  - report.json         (machine-readable stats & CI geo-protected cache)
  - STATUS.md           (human-readable Turkish status dashboard)
"""

from __future__ import annotations

import argparse
import gzip
import ipaddress
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USER_AGENT = "VLC/3.0.20 LibVLC/3.0.20"
DEFAULT_MAX_STREAMS = 2
REPO_ROOT = Path(__file__).resolve().parent.parent

ATTR_RE = re.compile(r'([a-zA-Z0-9_-]+)="([^"]*)"')
RES_TAG_RE = re.compile(r"\s*\(\d{3,4}[pi]\)", re.IGNORECASE)
STATUS_TAG_RE = re.compile(r"\s*\[(geo-blocked|not\s*24/7|4k|uhd|fhd|hd|sd)\]", re.IGNORECASE)
PREFIX_RE = re.compile(r"^(tr|az)\s*:\s*", re.IGNORECASE)
TR_CHAR_MAP = str.maketrans({
    "ə": "e", "Ə": "e",
    "ı": "i", "İ": "i", "I": "i",
    "ğ": "g", "Ğ": "g",
    "ü": "u", "Ü": "u",
    "ş": "s", "Ş": "s",
    "ö": "o", "Ö": "o",
    "ç": "c", "Ç": "c",
})


@dataclass
class RawEntry:
    name: str
    url: str
    tvg_id: str = ""
    tvg_name: str = ""
    tvg_logo: str = ""
    group_title: str = ""
    vlcopts: list[str] = field(default_factory=list)
    source_key: str = ""
    source_priority: int = 0
    geo_tagged: bool = False
    not_247: bool = False


@dataclass
class ProbeResult:
    ok: bool
    height: int = 0
    width: int = 0
    codec: str = ""
    has_audio: bool = False
    latency_ms: int = 0
    error: str = ""
    geo_preserved: bool = False


@dataclass
class Candidate:
    channel_id: str
    name: str
    group: str
    url: str
    tvg_logo: str = ""
    vlcopts: list[str] = field(default_factory=list)
    source_key: str = ""
    source_priority: int = 0
    geo_protected: bool = False
    probe: ProbeResult | None = None
    score: float = 0.0
    epg_label: str = ""


def normalize_text(value: str) -> str:
    """Lowercase and transliterate AZ/TR diacritics for matching."""
    text = value.translate(TR_CHAR_MAP).lower().strip()
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def clean_channel_name(raw_name: str) -> tuple[str, bool, bool]:
    """Strip quality/status tags and country prefixes while keeping flags."""
    lower = raw_name.lower()
    geo_tagged = ("geo-blocked" in lower) or ("Ⓖ" in raw_name)
    not_247 = "not 24/7" in lower
    name = raw_name.replace("Ⓖ", "").strip()
    name = PREFIX_RE.sub("", name)
    name = STATUS_TAG_RE.sub("", name)
    name = RES_TAG_RE.sub("", name)
    name = re.sub(r"\s+", " ", name).strip(" -|")
    return name, geo_tagged, not_247


def base_tvg_id(tvg_id: str) -> str:
    """Strip @SD/@HD/@Plus suffix from iptv-org tvg-id values."""
    return tvg_id.split("@", 1)[0].strip() if tvg_id else ""


def canonical_url_key(url: str) -> str:
    """Scheme-agnostic canonical key for URL deduplication."""
    parsed = urllib.parse.urlsplit(url.strip())
    host = parsed.netloc.lower()
    path = parsed.path.rstrip("/")
    query = parsed.query
    # Keep query parameters that identify the stream, drop transient session IDs
    if query:
        pairs = urllib.parse.parse_qsl(query, keep_blank_values=True)
        filtered = [(k, v) for k, v in pairs if k.lower() not in {"sid", "session", "sessionid"}]
        query = urllib.parse.urlencode(sorted(filtered))
    return f"{host}{path}?{query}" if query else f"{host}{path}"


def is_ip_host(url: str) -> bool:
    host = (urllib.parse.urlsplit(url).hostname or "").strip("[]")
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


def has_ephemeral_token(url: str) -> bool:
    query = urllib.parse.urlsplit(url).query.lower()
    return any(k in query for k in ("token=", "expires=", "signature=", "hmac=", "sid="))


def parse_m3u(content: str, source_key: str = "", source_priority: int = 0) -> list[RawEntry]:
    """Parse M3U content while preserving #EXTVLCOPT headers and #EXTINF metadata."""
    entries: list[RawEntry] = []
    current_meta: dict[str, str] | None = None
    current_name = ""
    current_vlcopts: list[str] = []

    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        if line.startswith("#EXTINF:"):
            # Split header attributes from channel display name at the last comma outside quotes
            in_quotes = False
            split_idx = -1
            for idx, ch in enumerate(line):
                if ch == '"':
                    in_quotes = not in_quotes
                elif ch == "," and not in_quotes:
                    split_idx = idx
            header = line[:split_idx] if split_idx != -1 else line
            current_name = line[split_idx + 1:].strip() if split_idx != -1 else ""
            current_meta = dict(ATTR_RE.findall(header))
            current_vlcopts = []
            # Promote http-user-agent / http-referrer attributes if present
            ua = current_meta.get("http-user-agent", "").strip()
            ref = current_meta.get("http-referrer", "").strip()
            if ref:
                current_vlcopts.append(f"#EXTVLCOPT:http-referrer={ref}")
            if ua:
                current_vlcopts.append(f"#EXTVLCOPT:http-user-agent={ua}")
            continue

        if line.startswith("#EXTVLCOPT:"):
            if current_meta is not None and line not in current_vlcopts:
                current_vlcopts.append(line)
            continue

        if line.startswith("#"):
            continue

        if current_meta is not None and line.startswith(("http://", "https://")):
            cleaned, geo_tagged, not_247 = clean_channel_name(current_name or current_meta.get("tvg-name", ""))
            if not cleaned:
                cleaned = current_meta.get("tvg-id", "") or "Unknown"
            entries.append(
                RawEntry(
                    name=cleaned,
                    url=line,
                    tvg_id=current_meta.get("tvg-id", "").strip(),
                    tvg_name=current_meta.get("tvg-name", "").strip(),
                    tvg_logo=current_meta.get("tvg-logo", "").strip(),
                    group_title=current_meta.get("group-title", "").strip(),
                    vlcopts=list(current_vlcopts),
                    source_key=source_key,
                    source_priority=source_priority,
                    geo_tagged=geo_tagged,
                    not_247=not_247,
                )
            )
            current_meta = None
            current_name = ""
            current_vlcopts = []

    return entries


def extract_vlcopt_headers(vlcopts: list[str]) -> tuple[str | None, str | None]:
    """Return (user_agent, referrer) extracted from #EXTVLCOPT lines."""
    ua = None
    ref = None
    for opt in vlcopts:
        if "=" not in opt:
            continue
        key, val = opt.split("=", 1)
        key_l = key.lower().strip()
        val = val.strip()
        if "http-user-agent" in key_l and val:
            ua = val
        elif "http-referrer" in key_l and val:
            ref = val
    return ua, ref


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def fetch_bytes(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def fetch_text(url: str, timeout: int = 15) -> str:
    return fetch_bytes(url, timeout=timeout).decode("utf-8", errors="ignore")


def load_m3u_sources(sources_cfg: dict[str, Any], repo_root: Path) -> list[dict[str, Any]]:
    sources = list(sources_cfg.get("m3u_sources", []))
    seen_urls = {s["url"].strip() for s in sources}

    # Backwards-compatible support for custom extra links in sources.txt
    legacy_name = sources_cfg.get("legacy_sources_file", "sources.txt")
    legacy_path = repo_root / legacy_name
    if legacy_path.exists():
        idx = 1
        with legacy_path.open("r", encoding="utf-8") as f:
            for line in f:
                url = line.strip()
                if not url or url.startswith("#") or url in seen_urls:
                    continue
                sources.append({"key": f"custom_{idx}", "url": url, "priority": 65})
                seen_urls.add(url)
                idx += 1
    return sources


class ChannelClassifier:
    """Matches raw M3U entries against curated catalog & safe fallback rules."""

    def __init__(self, channels_cfg: dict[str, Any]) -> None:
        self.cfg = channels_cfg
        self.group_order: list[str] = list(channels_cfg.get("group_order", []))
        self.exclude_name_res = [
            re.compile(p, re.IGNORECASE) for p in channels_cfg.get("exclude_name_patterns", [])
        ]
        self.exclude_domains = {d.lower() for d in channels_cfg.get("exclude_domains", [])}
        self.exclude_url_substrings = [s.lower() for s in channels_cfg.get("exclude_url_substrings", [])]
        self.exclude_urls = {u.strip() for u in channels_cfg.get("exclude_urls", [])}
        self.prefer_http_hosts = {h.lower() for h in channels_cfg.get("prefer_http_hosts", [])}
        self.channels: list[dict[str, Any]] = list(channels_cfg.get("channels", []))
        self.channel_by_id: dict[str, dict[str, Any]] = {c["id"]: c for c in self.channels}

        self.auto_source_map: dict[str, dict[str, Any]] = {}
        for rule in channels_cfg.get("auto_include_sources", []):
            for sk in rule.get("source_keys", []):
                self.auto_source_map[sk] = rule

        # Lookup indexes
        self.id_index: dict[str, dict[str, Any]] = {}
        self.alias_index: dict[str, dict[str, Any]] = {}
        self.url_hint_index: list[tuple[str, dict[str, Any]]] = []
        for ch in self.channels:
            self.id_index[base_tvg_id(ch["id"]).lower()] = ch
            for alias in ch.get("aliases", []):
                norm = normalize_text(alias)
                if norm:
                    self.alias_index[norm] = ch
            for hint in ch.get("url_hints", []):
                self.url_hint_index.append((hint.lower(), ch))

    def is_excluded(self, name: str, url: str) -> bool:
        if url.strip() in self.exclude_urls:
            return True
        url_l = url.lower()
        host = (urllib.parse.urlsplit(url).hostname or "").lower()
        if any(host == d or host.endswith(f".{d}") for d in self.exclude_domains):
            return True
        if any(sub in url_l for sub in self.exclude_url_substrings):
            return True
        return any(rx.search(name) for rx in self.exclude_name_res)

    def _infer_country_hint(self, entry: RawEntry) -> str:
        sk = entry.source_key.lower()
        url_l = entry.url.lower()
        tid_l = base_tvg_id(entry.tvg_id).lower()
        if tid_l.endswith(".az") or ".az/" in url_l or ".az:" in url_l or sk.endswith("_az"):
            return "az"
        if tid_l.endswith(".tr") or ".tr/" in url_l or ".tr:" in url_l or sk.endswith("_tr"):
            return "tr"
        return ""

    def _fallback_group(self, entry: RawEntry, default_group: str) -> str:
        text = f" {normalize_text(entry.group_title)} {normalize_text(entry.name)} "
        if any(re.search(rf"\b{k}\b", text) for k in ("idman", "sport", "sports", "spor", "futbol")):
            return "İdman"
        if any(re.search(rf"\b{k}\b", text) for k in ("xeber", "haber", "news", "ekonomi", "business")):
            return "Xəbər"
        if any(
            re.search(rf"\b{k}\b", text)
            for k in ("usaq", "cocuk", "kids", "animation", "cartoon", "senedli", "belgesel", "documentary")
        ):
            return "Uşaq və Sənədli"
        if any(
            re.search(rf"\b{k}\b", text)
            for k in ("musiqi", "muzik", "music", "medeniyyet", "kultur", "culture")
        ):
            return "Musiqi və Mədəniyyət"
        if default_group:
            return default_group
        hint = self._infer_country_hint(entry)
        if hint == "az":
            return "Azərbaycan"
        return "Digər"

    def match(self, entry: RawEntry) -> tuple[str, str, str, bool] | None:
        """Return (channel_id, display_name, group, geo_protected) or None if excluded/skipped."""
        if self.is_excluded(entry.name, entry.url):
            return None

        url_l = entry.url.lower()
        # 1. Explicit URL hints (prevents e.g. azstartv.com from colliding with Turkish Star TV)
        for hint, ch in self.url_hint_index:
            if hint in url_l:
                return ch["id"], ch["name"], ch["group"], bool(ch.get("geo_protected", False))

        # 2. Disambiguate bare "ATV" using country hint
        norm_name = normalize_text(entry.name)
        country_hint = self._infer_country_hint(entry)
        if norm_name == "atv":
            if country_hint == "az":
                ch = self.channel_by_id.get("AzadTV.az")
                if ch:
                    return ch["id"], ch["name"], ch["group"], bool(ch.get("geo_protected", False))
            elif country_hint == "tr":
                ch = self.channel_by_id.get("ATV.tr")
                if ch:
                    return ch["id"], ch["name"], ch["group"], bool(ch.get("geo_protected", False))

        # 3. Exact base tvg-id match
        tid_base = base_tvg_id(entry.tvg_id).lower()
        if tid_base and tid_base in self.id_index:
            ch = self.id_index[tid_base]
            return ch["id"], ch["name"], ch["group"], bool(ch.get("geo_protected", False))

        # 4. Exact normalized alias match
        if norm_name in self.alias_index:
            ch = self.alias_index[norm_name]
            return ch["id"], ch["name"], ch["group"], bool(ch.get("geo_protected", False))

        # 5. Auto-include remaining channels from trusted AZ/TR sources
        auto_rule = self.auto_source_map.get(entry.source_key)
        if auto_rule:
            group = self._fallback_group(entry, auto_rule.get("default_group", "Digər"))
            cid = base_tvg_id(entry.tvg_id) or f"extra-{re.sub(r'[^a-z0-9]+', '', norm_name)}.{country_hint or 'tv'}"
            return cid, entry.name, group, bool(entry.geo_tagged)

        return None


def probe_stream(
    url: str,
    vlcopts: list[str],
    timeout_sec: int = 7,
) -> ProbeResult:
    """Verify stream liveness, resolution, codec, audio, and latency via ffprobe."""
    ua, ref = extract_vlcopt_headers(vlcopts)
    cmd = [
        "ffprobe",
        "-v", "error",
        "-rw_timeout", str(timeout_sec * 1_000_000),
        "-user_agent", ua or USER_AGENT,
    ]
    if ref:
        cmd.extend(["-headers", f"Referer: {ref}\r\n"])
    cmd.extend([
        "-show_entries", "stream=codec_type,codec_name,width,height",
        "-of", "json",
        url,
    ])

    start = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=timeout_sec + 3,
        )
        elapsed_ms = int((time.monotonic() - start) * 1000)
        if proc.returncode != 0:
            err = (proc.stderr or "").strip().splitlines()
            short_err = err[-1][:140] if err else f"exit {proc.returncode}"
            return ProbeResult(ok=False, latency_ms=elapsed_ms, error=short_err)

        payload = json.loads(proc.stdout or "{}")
        streams = payload.get("streams", [])
        video = next((s for s in streams if s.get("codec_type") == "video" and s.get("width", 0) > 0), None)
        has_audio = any(s.get("codec_type") == "audio" for s in streams)
        if not video:
            return ProbeResult(ok=False, latency_ms=elapsed_ms, has_audio=has_audio, error="no video stream")
        return ProbeResult(
            ok=True,
            width=int(video.get("width", 0) or 0),
            height=int(video.get("height", 0) or 0),
            codec=str(video.get("codec_name", "") or ""),
            has_audio=has_audio,
            latency_ms=elapsed_ms,
        )
    except subprocess.TimeoutExpired:
        elapsed_ms = int((time.monotonic() - start) * 1000)
        return ProbeResult(ok=False, latency_ms=elapsed_ms, error="timeout")
    except Exception as exc:
        elapsed_ms = int((time.monotonic() - start) * 1000)
        return ProbeResult(ok=False, latency_ms=elapsed_ms, error=str(exc)[:140])


def score_candidate(cand: Candidate, prefer_http_hosts: set[str]) -> float:
    """Multi-factor stream quality score for ordering primary vs backup streams."""
    score = float(cand.source_priority) * 0.4
    host = (urllib.parse.urlsplit(cand.url).hostname or "").lower()

    if cand.url.startswith("https://"):
        score += 12 if host not in prefer_http_hosts else -5
    elif host in prefer_http_hosts:
        score += 10

    if not is_ip_host(cand.url):
        score += 10
    if not has_ephemeral_token(cand.url):
        score += 6
    if cand.url.endswith(".m3u8"):
        score += 3
    if "master.m3u8" in cand.url.lower():
        score += 5
    if cand.tvg_logo.startswith("https://"):
        score += 2

    if cand.probe:
        if cand.probe.geo_preserved:
            score += 40
        elif cand.probe.ok:
            score += 60
            # Resolution tier bonus
            h = cand.probe.height
            if h >= 1080:
                score += 40
            elif h >= 720:
                score += 28
            elif h >= 540:
                score += 16
            elif h >= 360:
                score += 8
            if cand.probe.has_audio:
                score += 8
            # Lower latency bonus (up to +25)
            score += max(0.0, 25.0 - (cand.probe.latency_ms / 400.0))

    return round(score, 2)


def load_logos_map(logos_api_url: str) -> dict[str, str]:
    """Fetch iptv-org logos.json and index preferred HTTPS logo URLs by channel ID."""
    if not logos_api_url:
        return {}
    try:
        raw = json.loads(fetch_bytes(logos_api_url, timeout=20).decode("utf-8", errors="ignore"))
    except Exception as exc:
        print(f"Logo API okunamadı ({logos_api_url}): {exc}")
        return {}

    logos: dict[str, str] = {}
    for item in raw:
        cid = str(item.get("channel", "")).strip()
        url = str(item.get("url", "")).strip()
        if not cid or not url:
            continue
        key = cid.lower()
        existing = logos.get(key)
        # Prefer PNG/HTTPS logos
        if not existing:
            logos[key] = url
        elif existing.startswith("http://") and url.startswith("https://"):
            logos[key] = url
        elif not existing.lower().endswith(".png") and url.lower().endswith(".png") and url.startswith("https://"):
            logos[key] = url
    return logos


def load_previous_verified(report_path: Path) -> dict[str, dict[str, Any]]:
    """Load previously verified geo_protected streams for CI preservation."""
    if not report_path.exists():
        return {}
    try:
        data = load_json(report_path)
    except Exception:
        return {}
    result: dict[str, dict[str, Any]] = {}
    for item in data.get("channels", []):
        if item.get("geo_protected") and item.get("url"):
            result[canonical_url_key(item["url"])] = item
    return result


def build_trimmed_epg(
    epg_sources: list[dict[str, Any]],
    selected_channels: dict[str, dict[str, Any]],
    channels_cfg: dict[str, Any],
    output_path: Path,
) -> tuple[int, int, dict[str, str]]:
    """Download XMLTV sources, keep only selected playlist channels, write compact epg.xml.gz."""
    if not epg_sources or not selected_channels:
        return 0, 0, {}

    channel_cfg_map = {c["id"]: c for c in channels_cfg.get("channels", [])}
    epg_sources_sorted = sorted(epg_sources, key=lambda s: -int(s.get("priority", 0)))

    # Map (source_key, epg_id_lower) -> target channel_id
    explicit_map: dict[tuple[str, str], str] = {}
    name_to_targets: dict[str, list[str]] = defaultdict(list)
    for cid, meta in selected_channels.items():
        cfg = channel_cfg_map.get(cid, {})
        for src_key, epg_id in cfg.get("epg_candidates", []):
            explicit_map[(src_key, str(epg_id).lower())] = cid
        if not cfg.get("disable_epg_fuzzy", False):
            norm_cid = normalize_text(base_tvg_id(cid).split(".")[0])
            norm_name = normalize_text(meta["name"])
            if norm_cid:
                name_to_targets[norm_cid].append(cid)
            if norm_name and norm_name != norm_cid:
                name_to_targets[norm_name].append(cid)

    matched_channel_elements: dict[str, ET.Element] = {}
    matched_labels: dict[str, str] = {}
    programmes_by_target: dict[str, list[ET.Element]] = defaultdict(list)

    for src in epg_sources_sorted:
        src_key = src["key"]
        src_url = src["url"]
        if len(matched_channel_elements) >= len(selected_channels):
            break
        try:
            raw = fetch_bytes(src_url, timeout=40)
            if raw[:2] == b"\x1f\x8b":
                xml_bytes = gzip.decompress(raw)
            else:
                xml_bytes = raw
        except Exception as exc:
            print(f"EPG kaynağı indirilemedi ({src_key}): {exc}")
            continue

        # Parse channels first to build src_id -> target_cid mapping for this source
        src_id_to_target: dict[str, str] = {}
        try:
            root = ET.fromstring(xml_bytes)
        except ET.ParseError as exc:
            print(f"EPG XML ayrıştırılamadı ({src_key}): {exc}")
            continue

        for ch_el in root.findall("channel"):
            src_id = (ch_el.get("id") or "").strip()
            if not src_id:
                continue
            target_cid = explicit_map.get((src_key, src_id.lower()))
            if not target_cid:
                # Try exact normalized display name if channel not yet matched
                for dn in ch_el.findall("display-name"):
                    norm_dn = normalize_text(dn.text or "")
                    cands = name_to_targets.get(norm_dn, [])
                    for cand_cid in cands:
                        if cand_cid not in matched_channel_elements:
                            target_cid = cand_cid
                            break
                    if target_cid:
                        break
            if target_cid and target_cid not in matched_channel_elements:
                new_ch = ET.Element("channel", id=target_cid)
                dn_el = ET.SubElement(new_ch, "display-name")
                dn_el.text = selected_channels[target_cid]["name"]
                logo = selected_channels[target_cid].get("logo", "")
                if logo:
                    ET.SubElement(new_ch, "icon", src=logo)
                matched_channel_elements[target_cid] = new_ch
                matched_labels[target_cid] = f"{src_key}:{src_id}"
                src_id_to_target[src_id] = target_cid

        if src_id_to_target:
            for prog_el in root.findall("programme"):
                src_ch = (prog_el.get("channel") or "").strip()
                target_cid = src_id_to_target.get(src_ch)
                if not target_cid:
                    continue
                prog_el.set("channel", target_cid)
                programmes_by_target[target_cid].append(prog_el)

        print(f"EPG {src_key}: toplam {len(matched_channel_elements)}/{len(selected_channels)} kanal eşleşti.")

    out_root = ET.Element("tv", {"generator-info-name": "kmilturan/my-iptv-playlist"})
    total_progs = 0
    for cid in selected_channels:
        if cid in matched_channel_elements:
            out_root.append(matched_channel_elements[cid])
    for cid in selected_channels:
        for prog in programmes_by_target.get(cid, []):
            out_root.append(prog)
            total_progs += 1

    xml_out = ET.tostring(out_root, encoding="utf-8", xml_declaration=True)
    tmp_path = output_path.with_suffix(output_path.suffix + ".tmp")
    with gzip.open(tmp_path, "wb", compresslevel=6) as gz:
        gz.write(xml_out)
    tmp_path.replace(output_path)

    return len(matched_channel_elements), total_progs, matched_labels


def format_m3u_entry(cand: Candidate, display_name: str) -> str:
    attrs = [f'tvg-id="{cand.channel_id}"', f'tvg-name="{display_name}"']
    if cand.tvg_logo:
        attrs.append(f'tvg-logo="{cand.tvg_logo}"')
    attrs.append(f'group-title="{cand.group}"')
    lines = [f'#EXTINF:-1 {" ".join(attrs)},{display_name}']
    lines.extend(cand.vlcopts)
    lines.append(cand.url)
    return "\n".join(lines) + "\n"


def write_text_atomic(path: Path, content: str) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        f.write(content)
    tmp.replace(path)


def render_status_md(
    *,
    mode: str,
    updated_at: str,
    full_entries: list[tuple[Candidate, str]],
    clean_entries: list[Candidate],
    epg_matched: int,
    epg_total_progs: int,
    epg_size_kb: float,
    total_raw: int,
    total_probed: int,
    dropped_count: int,
    target_playlist_url: str,
    target_clean_url: str,
    target_epg_url: str,
) -> str:
    unique_count = len(clean_entries)
    epg_pct = (epg_matched / unique_count * 100.0) if unique_count else 0.0
    group_counts = Counter(c.group for c, _ in full_entries)
    res_counts = Counter()
    for c in clean_entries:
        if c.probe and c.probe.geo_preserved:
            res_counts["Geo-Korumalı"] += 1
        elif c.probe and c.probe.height >= 1080:
            res_counts["1080p+"] += 1
        elif c.probe and c.probe.height >= 720:
            res_counts["720p"] += 1
        elif c.probe and c.probe.height > 0:
            res_counts["SD (<720p)"] += 1
        else:
            res_counts["Kontrol Edilmedi"] += 1

    lines = [
        "# IPTV Yayın Listesi Durum Raporu",
        "",
        f"- **Son Güncelleme:** {updated_at}",
        f"- **Çalışma Modu:** `{mode}`",
        f"- **Benzersiz Kanal:** {unique_count}",
        f"- **Toplam Kayıt (Yedekli):** {len(full_entries)}",
        f"- **Taranan / Elenen:** {total_raw} ham → {total_probed} aday test → {dropped_count} çalışmayan elendi",
        f"- **EPG Kapsamı:** {epg_matched}/{unique_count} kanal (**%{epg_pct:.1f}**)",
        f"- **EPG Program Sayısı:** {epg_total_progs} (`epg.xml.gz`, {epg_size_kb:.1f} KB)",
        "",
        "## Hızlı Bağlantılar",
        "",
        "| Dosya | Açıklama | Raw URL |",
        "|---|---|---|",
        f"| `playlist.m3u` | Ana liste (Yedekli) | `{target_playlist_url}` |",
        f"| `playlist_clean.m3u` | Sade liste (Her kanaldan 1 en iyi yayın) | `{target_clean_url}` |",
        f"| `epg.xml.gz` | Sıkıştırılmış XMLTV EPG | `{target_epg_url}` |",
        "",
        "## Gruplara Göre Dağılım",
        "",
        "| Grup | Kayıt Sayısı |",
        "|---|---:|",
    ]
    for grp, cnt in group_counts.items():
        lines.append(f"| {grp} | {cnt} |")

    lines.extend([
        "",
        "## Kalite Dağılımı (Benzersiz Kanallar)",
        "",
        "| Kalite | Kanal Sayısı |",
        "|---|---:|",
    ])
    for tier, cnt in res_counts.items():
        lines.append(f"| {tier} | {cnt} |")

    lines.extend([
        "",
        "## Kanal Detayları",
        "",
        "| Grup | Kanal | TVG-ID | Kaynak | Çözünürlük | Gecikme (ms) | EPG |",
        "|---|---|---|---|---:|---:|---|",
    ])
    for cand, display_name in full_entries:
        if cand.probe and cand.probe.geo_preserved:
            res_str = "Geo"
            lat_str = "-"
            src_str = "`ci_geo_preserved`"
        elif cand.probe and cand.probe.ok and cand.probe.height > 0:
            res_str = f"{cand.probe.height}p"
            lat_str = str(cand.probe.latency_ms)
            src_str = f"`{cand.source_key}`"
        else:
            res_str = "-"
            lat_str = "-"
            src_str = f"`{cand.source_key}`"
        epg_str = f"`{cand.epg_label}`" if cand.epg_label else "-"
        lines.append(
            f"| {cand.group} | {display_name} | `{cand.channel_id}` | {src_str} | {res_str} | {lat_str} | {epg_str} |"
        )
    lines.append("")
    return "\n".join(lines)


def build_playlist(
    *,
    mode: str = "local",
    workers: int = 12,
    timeout: int = 7,
    no_probe: bool = False,
    no_epg: bool = False,
    no_logos: bool = False,
    min_channels: int = 20,
    repo_root: Path = REPO_ROOT,
) -> int:
    sources_cfg = load_json(repo_root / "config" / "sources.json")
    channels_cfg = load_json(repo_root / "config" / "channels.json")
    classifier = ChannelClassifier(channels_cfg)

    if not no_probe and shutil.which("ffprobe") is None:
        print("HATA: ffprobe bulunamadı! ffmpeg kurun veya --no-probe kullanın.", file=sys.stderr)
        return 1

    target_playlist_url = sources_cfg["target_playlist_url"]
    target_clean_url = sources_cfg.get("target_clean_playlist_url", target_playlist_url)
    target_epg_url = sources_cfg["target_epg_url"]

    # 1. Fetch M3U sources concurrently
    m3u_sources = load_m3u_sources(sources_cfg, repo_root)
    print(f"Aktif M3U kaynak sayısı: {len(m3u_sources)}")
    raw_entries: list[RawEntry] = []

    def _fetch_one(src: dict[str, Any]) -> list[RawEntry]:
        try:
            text = fetch_text(src["url"], timeout=15)
            parsed = parse_m3u(text, source_key=src["key"], source_priority=int(src.get("priority", 0)))
            print(f"  ✓ {src['key']}: {len(parsed)} kayıt")
            return parsed
        except Exception as exc:
            print(f"  ✗ {src['key']} okunamadı ({src['url']}): {exc}")
            return []

    with ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(_fetch_one, m3u_sources):
            raw_entries.extend(res)

    total_raw = len(raw_entries)
    print(f"Toplam ham kayıt: {total_raw}")

    # 2. Load logos API (optional enrichment)
    logos_map: dict[str, str] = {} if no_logos else load_logos_map(sources_cfg.get("logos_api_url", ""))
    if logos_map:
        print(f"Logo API yüklendi: {len(logos_map)} kanal logosu")

    # 3. Classify & deduplicate candidates by canonical URL
    candidates_by_url: dict[str, Candidate] = {}
    channel_logo_fallback: dict[str, str] = {}

    for entry in raw_entries:
        matched = classifier.match(entry)
        if not matched:
            continue
        cid, disp_name, group, geo_protected = matched

        logo = entry.tvg_logo
        if not logo:
            logo = logos_map.get(cid.lower(), "") or logos_map.get(base_tvg_id(entry.tvg_id).lower(), "")
        if logo and cid not in channel_logo_fallback:
            channel_logo_fallback[cid] = logo

        ukey = canonical_url_key(entry.url)
        existing = candidates_by_url.get(ukey)
        cand = Candidate(
            channel_id=cid,
            name=disp_name,
            group=group,
            url=entry.url,
            tvg_logo=logo,
            vlcopts=entry.vlcopts,
            source_key=entry.source_key,
            source_priority=entry.source_priority,
            geo_protected=geo_protected or entry.geo_tagged,
        )
        if not existing:
            candidates_by_url[ukey] = cand
        else:
            host = (urllib.parse.urlsplit(entry.url).hostname or "").lower()
            prefer_http = host in classifier.prefer_http_hosts
            # Keep HTTPS over HTTP unless host prefers HTTP; otherwise higher priority or more metadata
            replace = False
            if prefer_http and existing.url.startswith("https://") and cand.url.startswith("http://"):
                replace = True
            elif not prefer_http and existing.url.startswith("http://") and cand.url.startswith("https://"):
                replace = True
            elif cand.source_priority > existing.source_priority:
                replace = True
            if replace:
                if not cand.tvg_logo:
                    cand.tvg_logo = existing.tvg_logo
                if not cand.vlcopts:
                    cand.vlcopts = existing.vlcopts
                candidates_by_url[ukey] = cand
            else:
                if not existing.tvg_logo and cand.tvg_logo:
                    existing.tvg_logo = cand.tvg_logo
                if not existing.vlcopts and cand.vlcopts:
                    existing.vlcopts = cand.vlcopts
                if cand.geo_protected:
                    existing.geo_protected = True

    # Inject curated extra_urls fallbacks from config/channels.json
    for ch in channels_cfg.get("channels", []):
        cid = ch["id"]
        for extra_url in ch.get("extra_urls", []):
            ukey = canonical_url_key(extra_url)
            if ukey not in candidates_by_url:
                candidates_by_url[ukey] = Candidate(
                    channel_id=cid,
                    name=ch["name"],
                    group=ch["group"],
                    url=extra_url,
                    tvg_logo=logos_map.get(cid.lower(), "") or channel_logo_fallback.get(cid, ""),
                    source_key="curated_fallback",
                    source_priority=95,
                    geo_protected=bool(ch.get("geo_protected", False)),
                )

    # Backfill missing logos from API or sibling streams
    for cand in candidates_by_url.values():
        if not cand.tvg_logo:
            cand.tvg_logo = logos_map.get(cand.channel_id.lower(), "") or channel_logo_fallback.get(cand.channel_id, "")

    candidates = list(candidates_by_url.values())
    total_probed = len(candidates)
    print(f"Benzersiz aday yayın sayısı: {total_probed}")

    # 4. Probe live streams concurrently (or skip in --no-probe mode)
    prev_verified = load_previous_verified(repo_root / "report.json") if mode == "ci" else {}
    dropped: list[dict[str, Any]] = []
    live_candidates: list[Candidate] = []

    if no_probe:
        live_candidates = candidates
    else:
        print(f"ffprobe ile {total_probed} yayın test ediliyor (workers={workers}, timeout={timeout}s)...")
        geo_fallback_by_channel: dict[str, list[Candidate]] = defaultdict(list)

        def _is_geo_or_timeout(err_msg: str) -> bool:
            low = (err_msg or "").lower()
            return any(tok in low for tok in ("403", "451", "forbidden", "timeout", "timed out"))

        with ThreadPoolExecutor(max_workers=workers) as ex:
            future_map = {
                ex.submit(probe_stream, c.url, c.vlcopts, timeout): c for c in candidates
            }
            done_count = 0
            for fut in as_completed(future_map):
                cand = future_map[fut]
                done_count += 1
                res = fut.result()
                cand.probe = res
                if res.ok:
                    live_candidates.append(cand)
                elif mode == "ci" and cand.geo_protected and canonical_url_key(cand.url) in prev_verified:
                    cand.probe = ProbeResult(ok=True, geo_preserved=True, error=res.error)
                    live_candidates.append(cand)
                else:
                    if (
                        mode == "ci"
                        and cand.geo_protected
                        and cand.channel_id in classifier.channel_by_id
                        and _is_geo_or_timeout(res.error)
                    ):
                        geo_fallback_by_channel[cand.channel_id].append(cand)
                    dropped.append({
                        "channel_id": cand.channel_id,
                        "name": cand.name,
                        "url": cand.url,
                        "reason": res.error,
                    })
                if done_count % 40 == 0 or done_count == total_probed:
                    print(f"  İlerleme: {done_count}/{total_probed} (Çalışan/Korunan: {len(live_candidates)})")

        if mode == "ci" and geo_fallback_by_channel:
            live_ids = {c.channel_id for c in live_candidates}
            preserved_count = 0
            for cid, fallback_cands in geo_fallback_by_channel.items():
                if cid in live_ids:
                    continue
                for c in fallback_cands:
                    c.score = score_candidate(c, classifier.prefer_http_hosts)
                fallback_cands.sort(key=lambda c: -c.score)
                best = fallback_cands[0]
                best.probe = ProbeResult(ok=True, geo_preserved=True, error=best.probe.error if best.probe else "geo")
                live_candidates.append(best)
                preserved_count += 1
            if preserved_count:
                print(f"  Geo-korumalı {preserved_count} ana kanal CI modunda korundu.")

    if len(live_candidates) < min_channels:
        print(
            f"GÜVENLİK UYARISI: Yalnızca {len(live_candidates)} kanal bulundu (min={min_channels}). "
            "Mevcut playlist.m3u korunuyor!",
            file=sys.stderr,
        )
        return 1

    # 5. Score, group, and limit backup streams per channel
    for cand in live_candidates:
        cand.score = score_candidate(cand, classifier.prefer_http_hosts)

    by_channel: dict[str, list[Candidate]] = defaultdict(list)
    for cand in live_candidates:
        by_channel[cand.channel_id].append(cand)

    group_rank = {g: i for i, g in enumerate(classifier.group_order)}
    channel_rank = {c["id"]: i for i, c in enumerate(channels_cfg.get("channels", []))}

    sorted_channel_ids = sorted(
        by_channel.keys(),
        key=lambda cid: (
            group_rank.get(by_channel[cid][0].group, 999),
            channel_rank.get(cid, 9999),
            normalize_text(by_channel[cid][0].name),
        ),
    )

    full_entries: list[tuple[Candidate, str]] = []
    clean_entries: list[Candidate] = []
    selected_for_epg: dict[str, dict[str, Any]] = {}

    for cid in sorted_channel_ids:
        streams = sorted(by_channel[cid], key=lambda c: -c.score)
        max_s = int(classifier.channel_by_id.get(cid, {}).get("max_streams", DEFAULT_MAX_STREAMS))
        kept = streams[:max_s]
        clean_entries.append(kept[0])
        selected_for_epg[cid] = {
            "name": kept[0].name,
            "logo": kept[0].tvg_logo,
            "group": kept[0].group,
        }
        for idx, st in enumerate(kept):
            label = st.name if idx == 0 else f"{st.name} (Ehtiyat)"
            full_entries.append((st, label))

    # 6. Build trimmed compact EPG
    epg_path = repo_root / "epg.xml.gz"
    epg_matched = 0
    epg_total_progs = 0
    epg_labels: dict[str, str] = {}
    if not no_epg:
        epg_matched, epg_total_progs, epg_labels = build_trimmed_epg(
            sources_cfg.get("epg_sources", []),
            selected_for_epg,
            channels_cfg,
            epg_path,
        )
        for cand, _ in full_entries:
            cand.epg_label = epg_labels.get(cand.channel_id, "")
    epg_size_kb = (epg_path.stat().st_size / 1024.0) if epg_path.exists() else 0.0

    # 7. Write playlists, report.json, and STATUS.md atomically
    header = f'#EXTM3U url-tvg="{target_epg_url}" x-tvg-url="{target_epg_url}"\n'
    full_m3u = header + "".join(format_m3u_entry(c, label) for c, label in full_entries)
    clean_m3u = header + "".join(format_m3u_entry(c, c.name) for c in clean_entries)

    write_text_atomic(repo_root / "playlist.m3u", full_m3u)
    write_text_atomic(repo_root / "playlist_clean.m3u", clean_m3u)

    updated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    status_md = render_status_md(
        mode=mode,
        updated_at=updated_at,
        full_entries=full_entries,
        clean_entries=clean_entries,
        epg_matched=epg_matched,
        epg_total_progs=epg_total_progs,
        epg_size_kb=epg_size_kb,
        total_raw=total_raw,
        total_probed=total_probed,
        dropped_count=len(dropped),
        target_playlist_url=target_playlist_url,
        target_clean_url=target_clean_url,
        target_epg_url=target_epg_url,
    )
    write_text_atomic(repo_root / "STATUS.md", status_md)

    report = {
        "updated_at": updated_at,
        "mode": mode,
        "stats": {
            "raw_entries": total_raw,
            "unique_candidates": total_probed,
            "unique_channels": len(clean_entries),
            "full_entries": len(full_entries),
            "dropped": len(dropped),
            "epg_matched_channels": epg_matched,
            "epg_programmes": epg_total_progs,
            "epg_size_kb": round(epg_size_kb, 1),
        },
        "channels": [
            {
                "id": c.channel_id,
                "name": label,
                "group": c.group,
                "url": c.url,
                "logo": c.tvg_logo,
                "source": c.source_key,
                "geo_protected": c.geo_protected,
                "height": c.probe.height if c.probe else 0,
                "latency_ms": c.probe.latency_ms if c.probe else 0,
                "geo_preserved": bool(c.probe.geo_preserved) if c.probe else False,
                "score": c.score,
                "epg": c.epg_label,
            }
            for c, label in full_entries
        ],
        "dropped_sample": dropped[:50],
    }
    write_text_atomic(repo_root / "report.json", json.dumps(report, ensure_ascii=False, indent=2) + "\n")

    print(
        f"\nTamamlandı! {len(clean_entries)} benzersiz kanal ({len(full_entries)} yedekli kayıt), "
        f"EPG: {epg_matched}/{len(clean_entries)} kanal ({epg_total_progs} program, {epg_size_kb:.1f} KB)."
    )
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build verified AZ/TR IPTV playlist and trimmed XMLTV EPG.")
    parser.add_argument("--mode", choices=["local", "ci"], default="local", help="Build mode (ci preserves geo-blocked streams).")
    parser.add_argument("--workers", type=int, default=12, help="Parallel ffprobe worker count.")
    parser.add_argument("--timeout", type=int, default=7, help="Per-stream ffprobe timeout in seconds.")
    parser.add_argument("--no-probe", action="store_true", help="Skip ffprobe checks (fast dry build).")
    parser.add_argument("--no-epg", action="store_true", help="Skip EPG download and trimming.")
    parser.add_argument("--no-logos", action="store_true", help="Skip iptv-org logos API lookup.")
    parser.add_argument("--min-channels", type=int, default=20, help="Safety threshold before overwriting playlist.m3u.")
    return parser.parse_args(argv)


if __name__ == "__main__":
    args = parse_args()
    raise SystemExit(
        build_playlist(
            mode=args.mode,
            workers=args.workers,
            timeout=args.timeout,
            no_probe=args.no_probe,
            no_epg=args.no_epg,
            no_logos=args.no_logos,
            min_channels=args.min_channels,
        )
    )
