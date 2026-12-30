#!/usr/bin/env python3
"""Backwards-compatible entrypoint for scripts/build_playlist.py."""

from scripts.build_playlist import build_playlist, parse_args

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
