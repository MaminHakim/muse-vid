import subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class InstallerTests(unittest.TestCase):
 def test_dry_run_does_not_create_destination(self):
  with tempfile.TemporaryDirectory() as tmp:
   dest=Path(tmp)/"skills"
   r=subprocess.run([sys.executable,str(ROOT/"scripts/install.py"),"--dest",str(dest),"--dry-run"],capture_output=True,text=True)
   self.assertEqual(r.returncode,0,r.stderr); self.assertFalse(dest.exists())
 def test_all_skills_have_skill_md(self):
  for d in (ROOT/"skills").iterdir():
   if d.is_dir(): self.assertTrue((d/"SKILL.md").is_file(),d.name)
if __name__=="__main__": unittest.main()
