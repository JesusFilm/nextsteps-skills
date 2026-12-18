# Contributing

Useful contributions make an assistant's next decision better: a clearer skill boundary, a tested example, a corrected capability statement or guidance grounded in actual creator feedback.

## Before changing a skill

Read [the skills home page](skills/README.md) and the relevant skill. Use a realistic request to explain the missing behavior. Keep each skill independently installable and keep its purpose distinct from the others. Put supporting files inside the skill folder, and link them only where they are needed.

Preserve creator intent. Planning should use existing context. Translation should distinguish a faithful translation from a requested adaptation. Review findings should identify a concrete Step or route and a useful next action.

## Capability changes

Check the current MCP source and applicable deployment evidence. Update the relevant [current](docs/current-features.md), [upcoming](docs/upcoming-features.md) or [future](docs/future-features.md) page. Record the date, environment and source revision when a claim changes. Tool descriptions and backend permissions remain authoritative at runtime.

Private meetings, direct messages and real customer journeys are not public examples. Use fictional content and public evidence. A language-specific guide needs a named maintainer and an explicit validation method before it is described as reviewed.

## Checks

The main assistant packages generated workflow, capability and setup references from their canonical sources. The canonical [journey design guidelines](docs/journey-guidelines.md) are also packaged into every skill. Each skill includes the MIT license so it survives a standalone install. After changing those sources, rebuild them, then validate:

```sh
python3 scripts/build-assistant.py
python3 scripts/check.py
```

This checks the repository's single-line skill frontmatter convention, metadata, Markdown links and skill-reference portability. It does not prove writing quality or live MCP behavior.

For a changed workflow, try a representative request with synthetic inputs and simulated MCP responses. Check the observable outcome, including preservation of unrelated content, handling of missing capabilities and truthful reporting of what was saved. Use isolated local files; live edits need the user's authorization and suitable fixtures.

This repository follows the [Agent Skills format](https://agentskills.io/specification). Skills use automatic discovery where supported, and the available client decides how they are loaded. Keep the main README short and navigation-focused.

[Initial validation results](docs/validation.md)
