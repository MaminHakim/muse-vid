# Installation

## Requirements
Python 3.9+, Git, and an agent supporting folder-based skills or manual instruction import. FFmpeg is optional and installed separately.

## Install
```bash
git clone https://github.com/MaminHakim/muse-vid.git
cd muse-vid
python3 scripts/install.py --target auto --dry-run
python3 scripts/install.py --target auto
```

Targets: `claude` → `.claude/skills`; `agents` and `codex` → `.agents/skills`; `cursor` → `.cursor/skills`; `project` → `.shotkit/skills`. Use `--dest /absolute/path` for a documented custom skills directory.

Existing skill folders are skipped unless `--force` is passed; replaced folders are backed up. Uninstall removes only Shotkit-named skill directories from the selected destination. Review paths before execution.

Verify:
```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
```

The Agent Skills format is portable, but product discovery behavior differs. This installer does not guarantee that every agent auto-loads every destination. Meta Muse instructions are in `adapters/meta/README.md`.
