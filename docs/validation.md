# Initial validation

Checked on 18 December 2026. These results cover repository packaging and synthetic skill behavior. No live NextSteps connection, journey edit, translation save, provider job or publication was performed by these checks.

| Check | Result |
| --- | --- |
| Five skill entry points | All passed the skill-creator frontmatter and scaffold validator. |
| Agent UI metadata | YAML parsed, and each default prompt names its skill. |
| Local Markdown references | All referenced files resolve. Skill runtime references remain within the installed skill folder. |
| Generated assistant guidance | Bundled workflow, capability and setup references match their canonical sources. Each skill includes the MIT license. |
| Checker failure cases | Missing document links, references escaping a standalone skill and stale generated guidance are rejected. |
| CLI discovery | Skills CLI 1.11.0 discovered all five skills from the local repository. |
| Selected installation | The assistant and translation skills installed into an isolated project for Codex. The assistant included all six references without requiring sibling skills. |
| Standalone assistant scenario | An independent evaluation produced a campus prayer plan without MCP access, preserved context and correctly qualified account creation, automatic copies and performance-query requests. |
| Translation and review scenario | A second independent evaluation produced a reviewable translation proposal, preserved approved wording and routes, required a prepared separate destination, and kept feedback-only route/form findings separate from edits. |

The translation exercise used provisional language and did not validate linguistic accuracy. A review-before-application clarification was added after the exercise so the skill explicitly presents proposed changes, preserved content and missing inputs before saving.

Automated checks can be repeated with the commands in [Contributing](../CONTRIBUTING.md). Live client acceptance and staging evidence remain on the [current features page](current-features.md#implementation-and-verification).
