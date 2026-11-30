#!/usr/bin/env python3
"""Create a JSON file inventory; no media is uploaded or interpreted."""
import argparse,json
from pathlib import Path

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("directory",type=Path); p.add_argument("--output",type=Path,default=Path("asset-inventory.json"))
 a=p.parse_args(); root=a.directory.expanduser().resolve()
 if not root.is_dir(): p.error(f"not a directory: {root}")
 rows=[]
 for f in sorted(root.rglob("*")):
  if f.is_file():
   try:
    st=f.stat(); rows.append({"path":str(f.relative_to(root)),"name":f.name,"extension":f.suffix.lower(),"size_bytes":st.st_size})
   except OSError as e: rows.append({"path":str(f),"error":str(e)})
 a.output.parent.mkdir(parents=True,exist_ok=True)
 a.output.write_text(json.dumps({"root":str(root),"files":rows},indent=2),encoding="utf-8")
 print(f"Inventoried {len(rows)} files -> {a.output}")
if __name__=="__main__": main()
