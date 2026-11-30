# Quick start

1. Preview and install skills:
```bash
python3 scripts/install.py --target auto --dry-run
python3 scripts/install.py --target auto
```
2. Copy `templates/project/` into a workspace.
3. Fill `brief/brief.md`; put source files in `assets/inbox/`.
4. Inventory files:
```bash
python3 scripts/asset_inventory.py /path/to/project/assets/inbox --output /path/to/project/assets/inventory.json
```
5. Ask your agent: "Use Shotkit to plan a 30-second commercial. Inspect my brief and assets, build a manifest and shot list, then recommend which shots use real footage, reference-guided generation or compositing. Do not generate or publish until I approve the concept."
6. Generate using a confirmed connected provider; log outputs per shot.
7. Complete `templates/qa-checklist.md` before delivery.

Inventory records basic file metadata only. It does not determine copyright, consent, identity or factual truth.
