# Working in this repository

This repository contains creator-facing NextSteps skills and documentation. The MCP service and backend remain in JesusFilm/core.

- Start with README.md and skills/README.md. Read GLOSSARY.md when a product term is unclear.
- Keep the main README short. Current features, upcoming work and future ideas have separate pages under docs/.
- Each skill must work when its folder is installed alone. Runtime references belong inside that skill folder. The skills home page is a catalog, not another installable skill.
- Check current MCP tools and permissions before claiming an operation is available. Record source revision, environment and verification limits on capability changes.
- Distinguish agent work from AI eligibility, published edits from publication, and creator usage tracking from journey-performance analytics.
- Keep planning flexible and grounded in the creator's context. Preserve journey structure during translation unless the user asks to adapt it.
- Public examples use fictional content. Private meetings, direct messages, credentials and customer journeys do not belong here.
- Run `python3 scripts/build-assistant.py` after changing the specialist skills or bundled docs, then `python3 scripts/check.py` before committing. For changed skill behavior, also exercise a realistic scenario without writing to a live service.
- Update docs/plan.md when the repository structure or agreed initial scope changes. A ticket tree is not required for ordinary content edits.
