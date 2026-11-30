#!/usr/bin/env python3
"""Install Shotkit Agent Skills into a folder-based skills directory."""
import argparse, shutil, sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAMES = ["shotkit","director","story","cinema","prompt","brand","assets","reference","footage","sound","edit","review","campaign"]
TARGETS = {
 "claude": Path(".claude/skills"), "agents": Path(".agents/skills"),
 "codex": Path(".agents/skills"), "cursor": Path(".cursor/skills"),
 "project": Path(".shotkit/skills")
}

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--target",choices=[*TARGETS,"auto"],default="auto")
 p.add_argument("--dest",help="Explicit skills directory")
 p.add_argument("--dry-run",action="store_true")
 p.add_argument("--force",action="store_true",help="Back up and replace existing Shotkit skill folders")
 p.add_argument("--uninstall",action="store_true")
 a=p.parse_args(); cwd=Path.cwd()
 if a.dest:
  dest=Path(a.dest).expanduser()
  dest=(cwd/dest).resolve() if not dest.is_absolute() else dest.resolve()
 elif a.target=="auto":
  candidates=[cwd/TARGETS["claude"],cwd/TARGETS["agents"],cwd/TARGETS["cursor"]]
  found=[x for x in candidates if x.exists()]
  dest=found[0] if found else cwd/TARGETS["project"]
  print("Auto-selected:",dest)
 else: dest=cwd/TARGETS[a.target]
 print(("DRY RUN: " if a.dry_run else "")+("Uninstall " if a.uninstall else "Install to ")+str(dest))
 if a.uninstall:
  for name in NAMES:
   target=dest/name
   if target.exists():
    print("REMOVE",target)
    if not a.dry_run: shutil.rmtree(target)
  return 0
 for name in NAMES:
  src=SKILLS/name
  if not (src/"SKILL.md").is_file():
   print("Missing",src/"SKILL.md",file=sys.stderr); return 2
 stamp=datetime.now().strftime("%Y%m%d-%H%M%S")
 for name in NAMES:
  src=SKILLS/name; dst=dest/name
  if dst.exists() and not a.force:
   print("SKIP (exists; use --force):",dst); continue
  print("COPY",src,"->",dst)
  if a.dry_run: continue
  dest.mkdir(parents=True,exist_ok=True)
  if dst.exists():
   backup=dest/(name+".backup-"+stamp); shutil.move(str(dst),str(backup)); print("BACKUP",backup)
  shutil.copytree(src,dst)
 print("Done. Reload agent if required."); return 0

if __name__=="__main__": raise SystemExit(main())
