# Agent self-installation protocol

Give this repository to an autonomous coding/desktop agent and ask it to install Shotkit.

## Procedure
1. Read AGENTS.md and this document.
2. Identify current agent product/version and official skill discovery path.
3. Do not guess hidden paths. Prefer official docs or a user-specified destination.
4. If folder-based skills are supported, run `python3 scripts/install.py --dest <documented-absolute-path> --dry-run`.
5. Inspect planned changes; then install without `--dry-run`.
6. If no supported path exists, install project-local: `python3 scripts/install.py --target project`, then instruct the agent to read `.shotkit/skills/shotkit/SKILL.md`.
7. Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests`.
8. Report destination, skills, backups, validation results and limitations.

## Meta Muse
Do not claim direct installation unless the current Meta product/account exposes a documented import mechanism. If available, cite Meta's official documentation and use that mechanism. Otherwise provide relevant SKILL.md instructions through supported file/context upload or custom-instruction UI. Distinguish "instructions supplied" from "installed and auto-discovered skills". Use external connected tools for generation/editing unless native capabilities are verified.

Never store credentials in this repository or upload assets without permission.
