# Skills home

Give your assistant this page together with what you want to accomplish. For a general starting point, install [NextSteps assistant](nextsteps-assistant/SKILL.md). Its main role is to help you plan your journey from your own ideas, then carry out the heavy editing work in the direction you choose. It selects the appropriate guidance without requiring you to know the skill names.

If you are unsure about a direction, the assistant can offer 3–5 relevant choices and help you compare them. You can pick one, combine them, adapt them or bring another idea. Once your intent is clear, it can draft the details and apply supported edits without asking you to decide every technical detail.

Before explaining what is available, use the [current features and verification limits](../docs/current-features.md). Check the source-review date, environment and known gaps, then use live MCP discovery when connected. The [upcoming work](../docs/upcoming-features.md) and [future possibilities](../docs/future-features.md) are separate from current tools. The assistant skill includes a dated capability reference for installations without browsing.

Planning works without an MCP connection; saving changes requires the connection described in [setup](../docs/setup.md).

## Choose the guidance you need

| You want to… | Skill | Useful result |
| --- | --- | --- |
| Get help in ordinary conversation, including choosing what to do next | [NextSteps assistant](nextsteps-assistant/SKILL.md) | One entry point with all five specialist workflows bundled and loaded as needed. Recommended for most creators. |
| Work out what a journey should achieve and how it should flow | [Plan a journey](nextsteps-plan-journey/SKILL.md) | A brief and connected route outline based on your audience, intent and existing context. |
| Turn an outline into cards, or change an existing journey | [Build or improve a journey](nextsteps-build-journey/SKILL.md) | Supported saved edits, with unrelated content preserved. |
| Find Watch videos and shape a journey around them | [Use Watch videos](nextsteps-watch-videos/SKILL.md) | Verified sources and languages, transcript-based breaks, and questions between video cards. |
| Translate a journey or apply language-review feedback | [Translate and adapt a journey](nextsteps-translate-journey/SKILL.md) | Translated supported fields, the correct language setting, and a list of unresolved content or media. |
| Assess a journey and decide what needs refining | [Review and refine a journey](nextsteps-review-journey/SKILL.md) | Specific findings across routes, copy, layout, media and follow-up. |

The assistant skill alone includes all five specialist workflows and is the simplest installation for most people. The specialist skills are useful when you want a focused entry point or your client selects them directly. Install a relevant subset or all six if you want every entry point. Each skill works independently; the assistant uses packaged references rather than requiring the specialist skills to be installed alongside it.

An assistant choosing skills should use the task and available creator context. Reading this catalog alone is not a request to install or edit anything. When installation is requested, choose the relevant skills, explain the selection briefly, and use the client's normal project or personal skill location. Confirm an installation only after verifying the files are discoverable. A request to install the full suite includes the six skills in this repository, not every other agent supported by an installer.

## Install with a supported local agent

The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) can discover and install this repository. It currently requires Node.js 22.20 or later. Run it where you want the skills installed.

List the available skills:

```sh
npx skills add JesusFilm/nextsteps-skills --list
```

Choose skills and the agent interactively:

```sh
npx skills add JesusFilm/nextsteps-skills
```

For most creators, install the assistant for your client:

```sh
npx skills add JesusFilm/nextsteps-skills --skill nextsteps-assistant --agent codex
```

For a focused task, install only translation for Codex:

```sh
npx skills add JesusFilm/nextsteps-skills --skill nextsteps-translate-journey --agent codex
```

To install all six entry points for one agent explicitly:

```sh
npx skills add JesusFilm/nextsteps-skills \
  --skill nextsteps-assistant \
  --skill nextsteps-plan-journey \
  --skill nextsteps-build-journey \
  --skill nextsteps-watch-videos \
  --skill nextsteps-translate-journey \
  --skill nextsteps-review-journey \
  --agent codex
```

Substitute the client supported by your installer, for example `claude-code`. Installation is project-local by default; add `--global` if you want the skills available across projects. The installer may display a security review before copying files. Review it normally.

You can also copy the chosen skill folders into your client's documented skill directory. Keep each folder intact, including its `SKILL.md`, `agents/` metadata and any supporting files. Do not copy this catalog as an installable skill.

## Use the skills

In a client that discovers installed skills, ask in ordinary language or name a skill explicitly. A focused request is enough:

- Help plan a short journey for students who are curious about prayer.
- Build this outline in the existing AI-enabled journey, keeping the current contact destination.
- Help me find a Watch video, choose natural breaks and write reflection questions between the video cards.
- Translate this journey into Japanese using our reviewed terminology, preserving the routes.
- Review this journey for dead ends, unclear choices and text that is too long on mobile.

Bring any context your assistant does not already have, such as the intended audience, reviewed wording, source material or who will handle responses. You do not need to complete a fixed questionnaire.

The [journey design guidelines](../docs/journey-guidelines.md) explain pacing, honest choices, understandable faith language, visuals and endings. Each skill includes its own installable copy and loads it when the task calls for that guidance.

## Hosted chat clients

Connecting MCP does not install these skills. A hosted client may support its own instructions, files or skill mechanism. Follow that client's supported method; otherwise share the relevant skill document as task guidance. Reading a document is not the same as a persistent installation, and it does not add tools to the client.

[Current features](../docs/current-features.md) · [Connect your assistant](../docs/setup.md) · [Examples](../examples/README.md) · [Main README](../README.md)
