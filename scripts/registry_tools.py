#!/usr/bin/env python3
"""Registry validation, deduplication, integration, and derived calculation tools (stdlib only)."""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

SCHEMA_KEYS = (
    "ts",
    "provider",
    "url",
    "status",
    "vcpu",
    "ram_gb",
    "disk_gb",
    "score",
    "region",
    "card_required",
    "kyc",
    "limits",
    "notes",
)
VALID_STATUS = {"candidate", "signup-ok", "exec-ok", "blocked", "dead"}
UPDATE_MARKERS = ("[material-change]", "[conflict-check]")


def norm_name(text: str) -> str:
    """Normalize provider name to lowercase alphanumeric for dedupe."""
    return re.sub(r"[^a-z0-9]", "", (text or "").lower())


def norm_host(url: str) -> str:
    """Extract normalized host (lowercase, strip leading www.) from URL."""
    if not url:
        return ""
    parsed = urlparse(url if "://" in url else f"https://{url}")
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    return host


def is_num_or_none(val: Any) -> bool:
    return val is None or (isinstance(val, (int, float)) and not isinstance(val, bool))


def is_bool_or_unknown(val: Any) -> bool:
    return isinstance(val, bool) or val == "unknown"


def validate_row(row: Any, line_label: str) -> list[str]:
    """Validate a single JSONL record against the 13-field recon schema."""
    errors: list[str] = []
    if not isinstance(row, dict):
        return [f"{line_label}: row is not a JSON object"]
    keys = tuple(row.keys())
    if set(keys) != set(SCHEMA_KEYS):
        missing = sorted(set(SCHEMA_KEYS) - set(keys))
        extra = sorted(set(keys) - set(SCHEMA_KEYS))
        errors.append(f"{line_label}: schema mismatch missing={missing} extra={extra}")
        return errors
    if not isinstance(row["ts"], str) or not row["ts"].strip():
        errors.append(f"{line_label}: 'ts' must be non-empty string")
    if not isinstance(row["provider"], str) or not row["provider"].strip():
        errors.append(f"{line_label}: 'provider' must be non-empty string")
    if not isinstance(row["url"], str) or not row["url"].strip():
        errors.append(f"{line_label}: 'url' must be non-empty string")
    if row["status"] not in VALID_STATUS:
        errors.append(f"{line_label}: invalid status {row['status']!r}")
    for num_key in ("vcpu", "ram_gb", "disk_gb"):
        if not is_num_or_none(row[num_key]):
            errors.append(f"{line_label}: '{num_key}' must be number or null")
    score = row["score"]
    if not isinstance(score, int) or isinstance(score, bool) or not (0 <= score <= 100):
        errors.append(f"{line_label}: 'score' must be int in 0..100")
    if not isinstance(row["region"], str):
        errors.append(f"{line_label}: 'region' must be string")
    if not is_bool_or_unknown(row["card_required"]):
        errors.append(f"{line_label}: 'card_required' must be bool or 'unknown'")
    if not is_bool_or_unknown(row["kyc"]):
        errors.append(f"{line_label}: 'kyc' must be bool or 'unknown'")
    if not isinstance(row["limits"], str):
        errors.append(f"{line_label}: 'limits' must be string")
    if not isinstance(row["notes"], str):
        errors.append(f"{line_label}: 'notes' must be string")
    return errors


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    if not path.exists():
        return rows
    with path.open("r", encoding="utf-8") as fh:
        for idx, raw in enumerate(fh, 1):
            line = raw.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{idx}: invalid JSON ({exc})") from exc
            errs = validate_row(obj, f"{path}:{idx}")
            if errs:
                raise ValueError("; ".join(errs))
            rows.append(obj)
    return rows


def load_known_sets(known_path: Path) -> tuple[set[str], set[str]]:
    """Return (known_names, known_hosts) from handoff-known-providers.json."""
    names: set[str] = set()
    hosts: set[str] = set()
    if not known_path.exists():
        return names, hosts
    data = json.loads(known_path.read_text(encoding="utf-8"))
    buckets = (
        "watched_existing",
        "shortlist_pending_kreko",
        "already_logged_do_not_repeat",
        "open_conflicts",
    )
    for bucket in buckets:
        for entry in data.get(bucket, []):
            pname = norm_name(entry.get("provider", ""))
            if pname:
                names.add(pname)
            for alias in entry.get("aliases", []):
                if "." in alias:
                    hosts.add(norm_host(alias))
                aname = norm_name(alias)
                if aname:
                    names.add(aname)
    return names, hosts


def has_update_marker(row: dict[str, Any]) -> bool:
    notes_lower = (row.get("notes") or "").lower()
    return any(m in notes_lower for m in UPDATE_MARKERS)


def cmd_calc_hours(args: argparse.Namespace) -> int:
    if args.rate <= 0:
        print("Error: --rate must be > 0", file=sys.stderr)
        return 2
    hours = args.credit / args.rate
    print(f"turunan: ${args.credit:g} / ${args.rate:g}/jam = {hours:.1f} jam")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2
    try:
        rows = load_jsonl(path)
    except ValueError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1
    seen_non_updates: set[str] = set()
    dups: list[str] = []
    for idx, row in enumerate(rows, 1):
        key = norm_name(row["provider"])
        if key in seen_non_updates and not has_update_marker(row):
            dups.append(f"line {idx}: duplicate provider '{row['provider']}' without [material-change]/[conflict-check]")
        seen_non_updates.add(key)
    if dups:
        print("Validation failed (duplicates):\n" + "\n".join(dups), file=sys.stderr)
        return 1
    print(f"OK: {path} ({len(rows)} valid rows, 0 duplicates)")
    return 0


def cmd_integrate(args: argparse.Namespace) -> int:
    lanes_dir = Path(args.lanes_dir)
    reg_path = Path(args.registry)
    known_path = Path(args.known)
    reg_path.parent.mkdir(parents=True, exist_ok=True)

    known_names, known_hosts = load_known_sets(known_path)

    # Load ALL recon/*.jsonl files for full multi-day deduplication
    existing_names: set[str] = set()
    existing_hosts: set[str] = set()
    recon_files = sorted(reg_path.parent.glob("*.jsonl"))
    for rf in recon_files:
        for row in load_jsonl(rf):
            existing_names.add(norm_name(row["provider"]))
            h = norm_host(row["url"])
            if h:
                existing_hosts.add(h)

    pattern = str(lanes_dir / f"lane-*-{args.date}.jsonl")
    lane_files = sorted(Path(p) for p in glob.glob(pattern))
    if not lane_files:
        print(json.dumps({"error": f"No lane files found matching {pattern}"}))
        return 1

    accepted: list[dict[str, Any]] = []
    skipped: list[dict[str, str]] = []
    cycle_names: set[str] = set()
    cycle_hosts: set[str] = set()

    for lf in lane_files:
        rows = load_jsonl(lf)
        for row in rows:
            pname = norm_name(row["provider"])
            phost = norm_host(row["url"])
            is_update = has_update_marker(row)

            in_known = pname in known_names or (phost and phost in known_hosts)
            in_existing = pname in existing_names or (phost and phost in existing_hosts)
            in_cycle = pname in cycle_names or (phost and phost in cycle_hosts)

            if in_cycle and not is_update:
                skipped.append({"provider": row["provider"], "lane": lf.name, "reason": "duplicate_in_cycle"})
                continue
            if (in_known or in_existing) and not is_update:
                reason = "already_in_known_handoff" if in_known else "already_in_recent_registry"
                skipped.append({"provider": row["provider"], "lane": lf.name, "reason": reason})
                continue

            accepted.append(row)
            cycle_names.add(pname)
            if phost:
                cycle_hosts.add(phost)

    with reg_path.open("a", encoding="utf-8") as fh:
        for row in accepted:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    by_status: dict[str, int] = {}
    for row in accepted:
        by_status[row["status"]] = by_status.get(row["status"], 0) + 1

    summary = {
        "lane_files": [lf.name for lf in lane_files],
        "added_count": len(accepted),
        "skipped_count": len(skipped),
        "skipped_duplicates": skipped,
        "by_status_added": by_status,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    path = Path(args.file)
    rows = load_jsonl(path)
    counts = {s: 0 for s in sorted(VALID_STATUS)}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1

    candidates = [r for r in rows if r["status"] == "candidate"]
    candidates.sort(
        key=lambda r: (
            r["score"],
            1 if r["card_required"] is False else 0,
            r["vcpu"] or 0,
            r["ram_gb"] or 0,
        ),
        reverse=True,
    )
    out = {
        "file": str(path),
        "scan_total": len(rows),
        "counts": counts,
        "top_candidates": [
            {
                "provider": c["provider"],
                "url": c["url"],
                "score": c["score"],
                "vcpu": c["vcpu"],
                "ram_gb": c["ram_gb"],
                "disk_gb": c["disk_gb"],
                "card_required": c["card_required"],
                "kyc": c["kyc"],
                "limits": c["limits"],
            }
            for c in candidates[:10]
        ],
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


def cmd_dump_known(args: argparse.Namespace) -> int:
    recon_dir = Path(args.recon_dir)
    known_path = Path(args.known)
    out_path = Path(args.out)

    display_names: set[str] = set()
    hosts: set[str] = set()

    if known_path.exists():
        data = json.loads(known_path.read_text(encoding="utf-8"))
        for bucket in ("watched_existing", "shortlist_pending_kreko", "already_logged_do_not_repeat", "open_conflicts"):
            for entry in data.get(bucket, []):
                if entry.get("provider"):
                    display_names.add(entry["provider"])
                for alias in entry.get("aliases", []):
                    if "." in alias:
                        hosts.add(norm_host(alias))

    for rf in sorted(recon_dir.glob("*.jsonl")):
        for row in load_jsonl(rf):
            display_names.add(row["provider"])
            h = norm_host(row["url"])
            if h:
                hosts.add(h)

    snapshot = {
        "count_providers": len(display_names),
        "count_hosts": len(hosts),
        "providers": sorted(display_names, key=str.lower),
        "hosts": sorted(hosts),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"OK: wrote {out_path} ({snapshot['count_providers']} providers, {snapshot['count_hosts']} hosts)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Recon registry helper tools")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_calc = sub.add_parser("calc-hours", help="Compute derived hours from credit / hourly rate")
    p_calc.add_argument("--credit", type=float, required=True)
    p_calc.add_argument("--rate", type=float, required=True)
    p_calc.set_defaults(func=cmd_calc_hours)

    p_val = sub.add_parser("validate", help="Validate JSONL registry file")
    p_val.add_argument("--file", required=True)
    p_val.set_defaults(func=cmd_validate)

    p_int = sub.add_parser("integrate", help="Integrate & dedupe lane JSONL files into registry")
    p_int.add_argument("--lanes-dir", required=True)
    p_int.add_argument("--date", required=True)
    p_int.add_argument("--registry", required=True)
    p_int.add_argument("--known", required=True)
    p_int.set_defaults(func=cmd_integrate)

    p_st = sub.add_parser("stats", help="Print validated counts and top candidates")
    p_st.add_argument("--file", required=True)
    p_st.set_defaults(func=cmd_stats)

    p_dk = sub.add_parser("dump-known", help="Dump all known providers and hosts across handoff + all recon/*.jsonl")
    p_dk.add_argument("--recon-dir", required=True)
    p_dk.add_argument("--known", required=True)
    p_dk.add_argument("--out", required=True)
    p_dk.set_defaults(func=cmd_dump_known)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
