# Current features

Last source review: 18 December 2026. These are implemented capabilities of the NextSteps MCP feature branch and its surrounding Admin experience. They are not a claim of general production availability. Individual operations depend on current account rights, connection approval, journey eligibility, feature availability and configured media services.

## Work on existing journeys

| Capability | What it enables | Boundary |
| --- | --- | --- |
| Discover and read | Find eligible journeys, read content, settings and routes | A public link is not authorization. Only eligible ordinary draft or published journeys are included. |
| Build and improve | Add, edit, duplicate, remove and organize Steps and content inside an existing journey | Whole-journey creation, duplication, template adoption and lifecycle changes are not MCP tools. |
| Branching and navigation | Configure buttons, choices, default continuation and actions | Removing a Step reports affected incoming routes. Repairs need requested or accepted changes. |
| Save related changes together | Combine supported changes in a bounded atomic save and one undo entry | Large work can need several saves. The assistant must explain a split that changes the requested atomic result. |
| Recover edits | Look up saved operations and use retained undo/redo across chats on the same connection | History is limited, permission-checked and conflict-aware. A new connection does not inherit it. |
| Private preview | Inspect saved playback with a route checklist | Human Admin sign-in is required. Visitor events, submissions and external actions are disabled. |

The person publishes through Admin. Supported edits to an already published journey are live saved changes; they are not held as a separate draft awaiting approval.

## Cards, writing and forms

- Edit plain multiline text, typography, alignment, buttons, icons, spacing, colors and card layouts.
- Use six card starters: intro, video, poll, form, quote and call to action. These are recipes inside a journey, not whole-journey templates.
- Add and edit polls, multiselect questions, response fields and supported existing legacy signup controls.
- Choose existing permitted follow-up destinations for supported name/email fields. Creating integration credentials, exporting visitor responses and managing external sync are outside these tools.
- Configure permitted fonts, title and description, website mode and menus, display controls, contact links, tracking labels and card-level AI chat where the creator has the relevant feature access.

Card-level AI chat is an audience-facing journey capability. It is distinct from the external assistant the creator uses for authoring. Setting tracking labels is distinct from asking the assistant to query journey-performance analytics.

## Translate and adapt

The connected assistant can translate supported text and metadata through ordinary editing commands, preserve the route structure, set a verified Journey language, and find available internal video language variants. The [translation skill](../skills/nextsteps-translate-journey/SKILL.md) makes that a reusable workflow.

Changing the language setting alone does not translate the text or media. There is no dedicated whole-journey translation job, automatic dubbing operation, or promise of specialist translation accuracy in this MCP. A separate language copy must already exist, for example after a person duplicates it through Admin. Supported captions depend on the media source and available tracks.

## Media and authoring guidance

| Capability or guided behavior | What the assistant can do |
| --- | --- |
| Find suitable media | Search permitted ready images and video sources; resolve a Jesus Film Watch video and its exact language variant. Optional sources depend on configuration. |
| Place images for their purpose | Choose covers, standalone images, social-share images, logos, poll images and video posters; set supported alt text, crop and focal controls. |
| Choose readable mobile layouts | Use Contained, Expanded or plain card backgrounds according to content and readability. Expanded covers can be cropped and blurred; use a standalone image when detail matters. |
| Place playable video | Use a dedicated foreground video card or muted ambient cover motion; configure supported clip timing, fit, playback and captions. |
| Continue after video | Set the intended next screen and supported playback-end action while respecting explicit existing choices. |
| Upload files | Allocate an image/video upload through the existing Media flow, transfer directly to the provider, check readiness, then attach the asset in a separate edit. The client must support the transfer. |
| Generate an image | Request configured image generation when the user asks for it or accepts a generation suggestion, then check progress and attach a ready result. Ordinary editing does not generate images. |
| Complete social-share previews | Fill missing title, description and a suitable authorized image during authoring, preserving existing choices. |

Layout, image selection and opening-screen recommendations are instructions for the assistant. They are not guarantees that every model will make the right design choice. Provider availability, permissions, quotas and source restrictions still apply. The retired MCP-specific browser upload link is not the current upload path; normal Admin uploads remain a manual alternative.

The [Watch-video skill](../skills/nextsteps-watch-videos/SKILL.md) adds guidance for official-site discovery, transcript-based breaks and questions between video cards. It does not add a transcript retrieval tool or change which media operations the connection supports. Its source-review notes are separate from this page's baseline.

## What creators see in Admin

- **AI agent active.** A green editor status indicates agent work, including substantive planning. Activity expires after inactivity. It is informational and people can continue editing.
- **AI eligibility.** The human-controlled **Allow AI editing** setting and journey-card/title badges identify journeys available to otherwise authorized agents. Eligibility does not mean an agent is currently working.
- **Saved changes appear.** Agent saves refresh the open editor and can recenter the map on the changed Step at the current zoom. Applying remote content can cancel stale drafts and clear local Admin undo history. Presence-only signals do not have that effect.
- **Setup assistance.** A Home/editor banner and collapsed AI button lead to environment-specific connection instructions, access steps and Try now.
- **Connection controls.** Named agent connections have access and expiry information, an edit flow, renewal and disconnect. Consent offers View only or View and edit under the existing Admin permissions.

## Implementation and verification

The source baseline is feature commit [`1791d142e`](https://github.com/JesusFilm/core/tree/1791d142eecdcbd92aaed710f9ce50d223f05556), reviewed while [the MCP feature integration](https://github.com/JesusFilm/core/pull/11023) remained a draft against main. This repository's initial validation exercises skill behavior and packaging without a live MCP connection. It does not replace end-to-end client acceptance.

| Evidence | What it establishes | Remaining qualification |
| --- | --- | --- |
| [Staging follow-up tracker](https://github.com/JesusFilm/core/issues/11081) | Manual QA and active follow-ups cover setup, connection controls, navigation, media guidance and poll limits | Check the current linked issues and deployed revisions before reporting a fix as available. |
| [Video creation retest](https://github.com/JesusFilm/core/issues/11092) | Native Claude Code and Codex retests saved a video placeholder; the closing note records attachment and playback with captions | The original failure cause and exact MCP image digest were unverified. No code fix was claimed in that issue. |
| [OAuth/client implementation](https://github.com/JesusFilm/core/issues/11083) | Source work addresses several hosted and native client flows | The written handoff leaves live hosted-client verification separate from code completion. |
| [Connection management follow-up](https://github.com/JesusFilm/core/issues/11078) | Rename/access/expiry problems have tracked implementation work | A merged change or source test alone is not a successful staging operation. |

### Source references

- [MCP tool instructions](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/mcps/next-steps/src/protocol.ts) and [media guidance](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/mcps/next-steps/src/mediaCapabilities.ts).
- [Appearance and tracking](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/libs/yoga/src/mcp/appearanceContract.ts), [forms](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/libs/yoga/src/mcp/formContract.ts), and [media commands](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/libs/yoga/src/mcp/mediaContract.ts).
- [Activity indicator](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/apps/journeys-admin/src/components/Editor/Slider/JourneyFlow/JourneyFlow.tsx#L669), [saved-change refresh](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/apps/journeys-admin/src/libs/useAdminJourneyQuery/useAdminJourneyQuery.ts#L119), and [focus after save](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/apps/journeys-admin/src/components/Editor/Slider/JourneyFlow/CommittedJourneyFocus/CommittedJourneyFocus.tsx).
- [Eligibility](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/apps/journeys-admin/src/components/JourneyAiEditing/JourneyAiEditing.tsx) and [connection controls](https://github.com/JesusFilm/core/blob/1791d142eecdcbd92aaed710f9ce50d223f05556/apps/journeys-admin/src/components/ConnectedAgents/ConnectedAgents.tsx).

[Upcoming features](upcoming-features.md) · [Future possibilities](future-features.md) · [Skills home](../skills/README.md) · [Main README](../README.md)
