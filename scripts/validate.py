#!/usr/bin/env python3
"""Validate skill frontmatter and JSON files."""
import json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; errors=[]
for d in sorted((ROOT/"skills").iterdir()):
 if d.is_dir():
  f=d/"SKILL.md"
  if not f.is_file(): errors.append(f"missing {f.relative_to(ROOT)}"); continue
  s=f.read_text(encoding="utf-8")
  if not s.startswith("---\n") or "\nname: " not in s: errors.append(f"invalid frontmatter: {f.relative_to(ROOT)}")
for f in (ROOT/"schemas").glob("*.json"):
 try: json.loads(f.read_text(encoding="utf-8"))
 except Exception as e: errors.append(f"invalid JSON {f.relative_to(ROOT)}: {e}")
if errors: print("\n".join(errors),file=sys.stderr); raise SystemExit(1)
print("Shotkit validation passed.")
