from __future__ import annotations

import argparse
import ipaddress
import json
import sys
from pathlib import Path


def analyze(lines: list[str]) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    networks: list[tuple[int, ipaddress.IPv4Network | ipaddress.IPv6Network]] = []
    errors: list[dict[str, object]] = []
    for line_no, raw in enumerate(lines, 1):
        value = raw.split("#", 1)[0].strip()
        if not value:
            continue
        try:
            networks.append((line_no, ipaddress.ip_network(value, strict=False)))
        except ValueError as exc:
            errors.append({"line": line_no, "value": value, "error": str(exc)})
    overlaps: list[dict[str, object]] = []
    ordered = sorted(networks, key=lambda item: (item[1].version, int(item[1].network_address), item[1].prefixlen))
    for index, (line_a, net_a) in enumerate(ordered):
        for line_b, net_b in ordered[index + 1:]:
            if net_a.version != net_b.version:
                continue
            if int(net_b.network_address) > int(net_a.broadcast_address):
                break
            if not net_a.overlaps(net_b):
                continue
            if net_a == net_b:
                relation = "duplicate"
            elif net_a.supernet_of(net_b):
                relation = "contains"
            elif net_b.supernet_of(net_a):
                relation = "contained-by"
            else:
                relation = "partial-overlap"
            overlaps.append({"left": str(net_a), "left_line": line_a, "right": str(net_b),
                             "right_line": line_b, "relation": relation})
    return overlaps, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Find overlapping CIDR ranges without contacting the network.")
    parser.add_argument("file", type=Path, help="Text file with one IPv4/IPv6 CIDR per line")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    parser.add_argument("--fail-on-overlap", action="store_true", help="Exit 1 when any overlap is found")
    args = parser.parse_args()
    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    overlaps, errors = analyze(lines)
    result = {"file": str(args.file), "overlap_count": len(overlaps), "invalid_count": len(errors),
              "overlaps": overlaps, "invalid_entries": errors}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for item in overlaps:
            print(f"{item['relation']}: {item['left']} (line {item['left_line']}) ↔ {item['right']} (line {item['right_line']})")
        for item in errors:
            print(f"invalid line {item['line']}: {item['value']} — {item['error']}")
        if not overlaps and not errors:
            print("No overlaps found.")
        print(f"Summary: {len(overlaps)} overlap(s), {len(errors)} invalid entr(y/ies).")
    if errors:
        return 2
    return 1 if args.fail_on_overlap and overlaps else 0


if __name__ == "__main__":
    raise SystemExit(main())
