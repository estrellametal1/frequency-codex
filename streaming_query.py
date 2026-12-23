#!/usr/bin/env python3
"""Portable streaming query tool for the Frequency Codex.

Reads directly from the compressed `waves/*.zip` archives in this repository
(no manual unzipping required), or from extracted `FC_PHASE2_WAVE*/cells_*.ndjson`
directories via `--root`. Uses only the Python standard library.

Examples:
    python streaming_query.py --measurand vickers_hardness_MPa --limit 10
    python streaming_query.py --material main-Si --domain optical --limit 5
    python streaming_query.py --material ELMREF-Pt --wave 1B --limit 10
    python streaming_query.py --measurand brinell --json --limit 3
"""

import argparse
import io
import json
import sys
import zipfile
from pathlib import Path


def iter_ndjson_streams(root: Path, wave_filter: str | None = None):
    """Yield (source_label, text_line_iterator) for every wave cells file."""
    waves_dir = root / "waves"
    wf = wave_filter.lower() if wave_filter else None

    # Preferred layout: compressed wave zips inside <root>/waves/
    if waves_dir.is_dir():
        zips = sorted(waves_dir.glob("*.zip"))
        if zips:
            for zp in zips:
                if wf and wf not in zp.name.lower():
                    continue
                with zipfile.ZipFile(zp, "r") as zf:
                    members = sorted(
                        m for m in zf.namelist()
                        if m.lower().endswith(".ndjson")
                    )
                    for member in members:
                        with zf.open(member, "r") as raw:
                            wrapper = io.TextIOWrapper(raw, encoding="utf-8")
                            yield zp.stem, wrapper
            return

    # Fallback layout: extracted FC_PHASE2_WAVE*/cells_*.ndjson folders
    for d in sorted(root.iterdir()):
        if not (d.is_dir() and d.name.startswith("FC_PHASE2_WAVE")):
            continue
        if wf and wf not in d.name.lower():
            continue
        for cf in sorted(d.glob("cells_*.ndjson")):
            with cf.open("r", encoding="utf-8") as fh:
                yield d.name, fh


def matches(cell: dict, args) -> bool:
    if args.material:
        mid = str(cell.get("material_id", "")).lower()
        if args.material.lower() not in mid:
            return False
    if args.measurand:
        meas = str(cell.get("measurand", "")).lower()
        if args.measurand.lower() not in meas:
            return False
    if args.domain:
        dom = str(cell.get("domain", "")).lower()
        if args.domain.lower() not in dom:
            return False
    if args.status:
        st = str(cell.get("status", "")).lower()
        if args.status.lower() not in st:
            return False
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Stream-query Frequency Codex wave archives (zero dependencies)."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Repo root containing waves/*.zip (default: script directory).",
    )
    parser.add_argument("--wave", help="Case-insensitive filter on wave archive/folder name.")
    parser.add_argument("--material", help="Case-insensitive substring match on material_id.")
    parser.add_argument("--measurand", help="Case-insensitive substring match on measurand.")
    parser.add_argument("--domain", help="Case-insensitive substring match on domain.")
    parser.add_argument("--status", help="Case-insensitive substring match on status.")
    parser.add_argument("--limit", type=int, default=10, help="Max sample rows to display (default: 10).")
    parser.add_argument("--json", action="store_true", help="Print matching sample cells as JSON lines.")
    parser.add_argument("--count-only", action="store_true", help="Only print total scanned and matching counts.")
    args = parser.parse_args()

    total = 0
    hits = 0
    samples = []
    sources = 0

    for label, stream in iter_ndjson_streams(args.root, args.wave):
        sources += 1
        for line in stream:
            line = line.strip()
            if not line:
                continue
            total += 1
            cell = json.loads(line)
            if matches(cell, args):
                hits += 1
                if not args.count_only and len(samples) < args.limit:
                    samples.append((label, cell))

    if sources == 0:
        print(f"No wave NDJSON files found under {args.root}", file=sys.stderr)
        return 1

    if args.json:
        for _, cell in samples:
            print(json.dumps(cell, ensure_ascii=False))
    else:
        print(f"waves scanned: {sources}")
        print(f"total cells:   {total:,}")
        print(f"hits:          {hits:,}")
        for label, cell in samples:
            val = cell.get("value", {})
            usable = val.get("usable") if isinstance(val, dict) else val
            units = (
                (val.get("usable_unit") or val.get("reported_unit") or val.get("units") or "")
                if isinstance(val, dict) else ""
            )
            print(
                f"  [{label}] {cell.get('material_id')} | {cell.get('domain')} | "
                f"{cell.get('measurand')} = {usable} {units} | status={cell.get('status')}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
