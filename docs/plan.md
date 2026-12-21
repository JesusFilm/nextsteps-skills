# Repository plan

## Destination

A small public repository that helps creators use their own assistant to plan, build, translate and review good NextSteps journeys. A reader or agent can start at the main README, find the relevant feature page or skill, and install a useful subset.

## Decisions

- The repository is `JesusFilm/nextsteps-skills`, licensed MIT.
- The main README is the navigation page. Current features, upcoming work, future possibilities and the skills home page are separate documents.
- Five specialist skills cover plan, build/improve, Watch videos, translate/adapt and review/refine. NextSteps assistant is the recommended single entry point and selects the workflow within one conversation. The skills home page explains selection, installation and use.
- Skills install independently. Runtime references stay inside each skill folder; no skill depends on a sibling skill or repository-level document being installed. The assistant packages generated copies of the canonical workflow content, current capabilities and setup, loaded only as needed.
- Audience-sensitive journey design guidance lives in docs/journey-guidelines.md and is packaged into all six skills. It covers pacing, choices, explanations, visuals, endings and translation intent without promising conversion improvements.
- The Watch-video workflow covers official-site discovery, exact video and language resolution, transcript evidence, meaningful breaks and reflection questions. It bundles the build workflow for authorized edits. Untimed transcripts and unverified variants do not justify exact clip timing. The assistant includes the same workflow without requiring a separate install.
- The main focus is helping the creator plan their journey. Ideas and creative decisions come from the human; AI clarifies the direction and does the heavy drafting and editing work. If the creator is unsure, offer 3–5 relevant choices for them to select or adapt before expanding the plan. Clear requests can proceed directly without a fixed interview or repeated approval of routine details.
- Translation uses existing MCP editing and language/media discovery. It preserves structure unless the creator asks for adaptation and records content needing review.
- Current capabilities include the surrounding Admin experience, including activity indication, eligibility badges, saved-change refresh, setup and connection controls.
- Every capability statement distinguishes implementation, staging evidence and production availability. Future possibilities are not release commitments.
- The MCP service remains in `JesusFilm/core`. This repository contains guidance and examples, not another backend.
- Work is planned and implemented in this session. There is no decision-ticket tree or PR stack for the initial content.

## Structure

```text
README.md
skills/
  README.md
  nextsteps-assistant/
    SKILL.md
    agents/openai.yaml
    references/
  nextsteps-plan-journey/
    SKILL.md
    agents/openai.yaml
    references/journey-guidelines.md
  nextsteps-build-journey/
    SKILL.md
    agents/openai.yaml
    references/journey-guidelines.md
  nextsteps-watch-videos/
    SKILL.md
    agents/openai.yaml
    references/
      journey-guidelines.md
      nextsteps-build-journey.md
  nextsteps-translate-journey/
    SKILL.md
    agents/openai.yaml
    references/journey-guidelines.md
  nextsteps-review-journey/
    SKILL.md
    agents/openai.yaml
    references/journey-guidelines.md
docs/
  current-features.md
  journey-guidelines.md
  upcoming-features.md
  future-features.md
  setup.md
  plan.md
  validation.md
examples/
  README.md
  plan-and-outline.md
  watch-videos.md
  translation.md
  review.md
CONTRIBUTING.md
GLOSSARY.md
LICENSE
scripts/check.py
scripts/build-assistant.py
.github/workflows/checks.yml
```

## Initial content and verification

Use the current MCP instruction and feature audit as factual input, with public source links in the capability pages. Instruction-derived product behaviors become feature explanations or shared authoring principles; protocol-specific retry and authorization details remain technical workflow rules.

Verify the six skill formats, names and metadata, all local document links, and standalone packaging. Exercise realistic planning, video segmentation, editing, translation and review scenarios without writing to live services. Test the installer's discovery and selected-skill installation in an isolated folder before publishing. Check the public repository and its default branch after the first push.

## Later decisions

Pilot feedback will determine additional skills, richer examples and specialist language guidance. Client-specific distribution may expand where the host supports it. The initial content does not set a release date for broader NextSteps capabilities.

[Initial validation results](validation.md)
