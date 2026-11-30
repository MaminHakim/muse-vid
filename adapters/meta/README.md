# Meta adapter

This adapter describes using Shotkit instructions alongside Meta products only where the user's account and current product support the workflow.

## Capability boundary
This repository does not provide an official Meta Muse plugin, API client or guaranteed custom-skill installer. Do not assume Meta AI/Muse exposes a filesystem, CLI, public generation API or Agent Skills discovery folder.

## Workflow
1. Check current official Meta documentation and the user's account UI.
2. Verify custom instructions, file uploads, reference images, video inputs and generation features individually.
3. Supply `skills/shotkit/SKILL.md` and relevant specialist skills through supported UI mechanisms.
4. Use supplied brand assets and footage as references only when supported.
5. Composite exact logo artwork after generation.
6. Log prompt, model/version, output, failures and review state.

Maintain a capability matrix: feature, official URL, account availability, tested input/output, limitations and date checked.

If a needed feature is unavailable, use a compatible provider adapter without changing project manifests or shot IDs.
