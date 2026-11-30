# Shotkit

**AI Commercial Video Production Toolkit** — a portable, agent-readable system for campaigns combining generative video, real photography, real footage, logos, product assets, sound and post-production.

Shotkit is a workflow and skill library, not a video model. It orchestrates compatible agents and tools; provider access, model capabilities and commercial rights must be verified separately.

## Features
- Commercial brief → concept → script → storyboard → shot prompts → edit → QA.
- Real assets and AI-generated media in one project.
- Asset provenance, usage rights, identity locks and permitted transformations.
- Provider-neutral workflow with Meta-specific guidance.
- Portable Agent Skills, installer, templates, schemas and local utilities.

## Install
```bash
git clone https://github.com/MaminHakim/muse-vid.git
cd muse-vid
python3 scripts/install.py --target auto
```
See [quick start](docs/quickstart.md), [agent installation](docs/agent-installation.md), [skills](docs/skills.md), [asset management](docs/assets.md), [Meta adapter](adapters/meta/README.md).

## Skills
`shotkit`, `director`, `story`, `cinema`, `prompt`, `brand`, `assets`, `reference`, `footage`, `sound`, `edit`, `review`, `campaign`.

## Safety
Preserve original assets. Never regenerate exact logos or legal/product text. Do not misrepresent generated scenes as documentary evidence. Do not invent product claims or operational facts. Confirm rights and releases. Never publish, upload or spend credits without authorization.

## Status
Portable Agent Skills and documented workflows are included. This repository does not claim an official Meta Muse plugin/API, guaranteed provider availability or autonomous generation without connected tools and credentials. See [limitations](docs/limitations.md).
