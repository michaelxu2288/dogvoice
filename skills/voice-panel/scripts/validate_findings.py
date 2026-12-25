#!/usr/bin/env python3
"""Validate critic findings before the arbiter sees them.

The whole panel rests on one property: every `span` appears verbatim in the source. If it does not,
the arbiter cannot apply the change and will either guess or silently drop it. Catch that here.

  python3 validate_findings.py <source-file> [.panel dir]

Exit 0 = safe to arbitrate. Exit 1 = something needs fixing first.
"""
import json, sys, pathlib
from collections import Counter

src_path = pathlib.Path(sys.argv[1])
panel = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else src_path.parent / ".panel"
src = src_path.read_text(encoding="utf-8")

merged, problems = [], []
for letter in ("A", "B", "C"):
    f = panel / f"{letter}-findings.json"
    if not f.exists():
        problems.append(f"MISSING  {f.name} - critic {letter} did not report")
        continue
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        problems.append(f"BAD JSON {f.name}: {e}")
        continue
    print(f"  {f.name:20} {len(data):3} findings")
    for item in data:
        for key in ("id", "span", "suggestion", "severity", "rationale"):
            if key not in item:
                problems.append(f"{item.get('id','?')}: missing key '{key}'")
        if item.get("span") and item["span"] not in src:
            problems.append(f"{item['id']}: span not found verbatim -> {item['span'][:60]!r}")
        merged.append(item)

ids = [i.get("id") for i in merged]
for dup, n in Counter(ids).items():
    if n > 1:
        problems.append(f"duplicate id {dup} ({n}x)")

# overlapping spans are legal but the arbiter must be told, so surface them
overlaps = []
for i, a in enumerate(merged):
    for b in merged[i + 1:]:
        sa, sb = a.get("span", ""), b.get("span", "")
        if sa and sb and sa != sb and (sa in sb or sb in sa):
            overlaps.append(f"{a['id']} and {b['id']} overlap")

print(f"\n  total {len(merged)} findings   severity {dict(Counter(i.get('severity') for i in merged))}")

# content-introducing findings must carry a safe fallback, or the voice fix is lost
adds = [i for i in merged if i.get("introduces_content")]
if adds:
    print(f"\n  {len(adds)} finding(s) INTRODUCE CONTENT - never auto-applied:")
    for i in adds:
        safe = i.get("safe_suggestion")
        mark = "no safe_suggestion!" if not safe else ("safe=NONE" if safe == "NONE" else "has safe fallback")
        print(f"    {i['id']:4} adds: {str(i.get('added','<unspecified>'))[:52]:52} [{mark}]")
        if not safe:
            problems.append(f"{i['id']}: introduces_content but no safe_suggestion")
if overlaps:
    print(f"\n  overlapping spans (arbiter must pick one per span):")
    for o in overlaps[:15]:
        print(f"    {o}")

if problems:
    print(f"\n  {len(problems)} PROBLEM(S):")
    for p in problems:
        print(f"    {p}")
    sys.exit(1)

(panel / "merged.json").write_text(json.dumps(merged, indent=1), encoding="utf-8")
print(f"\n  OK - wrote {panel / 'merged.json'}")
