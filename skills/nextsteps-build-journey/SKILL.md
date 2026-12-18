---
name: nextsteps-build-journey
license: MIT
description: Build or improve content, cards, media, forms and routes inside an existing AI-enabled NextSteps journey through MCP. Use when the creator wants supported changes saved.
---

# Build or improve a NextSteps journey

Turn the creator's supplied or selected direction into supported edits to an existing journey. Do the heavy lifting of drafting and applying changes while preserving their intended audience, message and next step. A specific, actionable request can go straight to authoring; planning is optional when the intent is already clear.

## Establish the target and current state

Use the connected MCP's current discovery and tool schemas to identify the authorized journey and available operations. Read the affected content, settings, routes and dependencies at the current revision, following pages as needed. An outline is not a lossless replacement document.

If the list is empty, help the creator check account, environment, connection approval, current rights and **Allow AI editing** in the journey's settings. Retry discovery after the relevant change. Do not infer inaccessible journey names or treat one empty filtered page as a complete account inventory.

Whole-journey creation, duplication and template adoption are not part of the current toolset. When such an operation is needed, use an actually available supported operation or a human Admin handoff, then discover the prepared journey. A public URL does not grant access.

Check whether the target is published. Explain that saving edits to a published journey can change live content. A feedback-only request authorizes feedback, not edits. Follow the requested scope without adding unrelated changes or repeated approval steps to already authorized work.

## Author the requested result

For substantive writing or flow changes, consult [journey design guidelines](references/journey-guidelines.md). Check transitions, honest answer choices and understandable invitations. A narrow formatting edit does not authorize rewriting approved content or adding new branches.

Use meaningful screens, concise copy and intentional routes. Preserve existing IDs, content, media, explicit actions and settings outside the requested scope.

- Use the current typed commands for text, buttons, spacing, card appearance, forms and navigation. Reuse permitted fonts and current feature availability.
- For a new non-video card, look for a relevant permitted existing image when media discovery is available. Choose Contained, Expanded or plain according to full mobile content height and readability. Expanded covers can blur/crop detail; use a standalone image with useful alt text when detail matters.
- Give a foreground video its own fullscreen card. Use ambient cover motion only when the card is understandable without sound or waiting. Resolve the exact available video and language rather than replacing playback with a link. Explain a missing source and obtain agreement before changing that interaction.
- Set video continuation intentionally, preserving explicit existing actions. Do not make video the opening screen unless the creator asks for it.
- Use forms for an actual purpose. Read permitted existing destinations before assigning supported name/email fields; do not invent credentials, delivery results or follow-up ownership.
- Check stored social-preview settings on substantive authoring. Fill missing text and a suitable authorized image while preserving existing values. Generation requires a user request or accepted suggestion.
- When authoring in a requested language, resolve its catalog ID and set the journey language with the related changes. Preserve it on unrelated edits.

Use card recipes when they fit. Complete the recipe's sample text and routes. A recipe is not a whole journey, and a maximum option count is not a recommended poll size.

## Keep the editor and save state coherent

Signal agent activity when substantive work starts on an editable journey, renew on substantive follow-ups and finish when done using the current tool contract. Reuse an activity ID returned by a save when appropriate. Activity does not lock the creator out.

Save related changes in a coherent atomic batch within the current limits. Supply the current revision and preserve exact request identity after an uncertain response. Look up an operation or retry the same request before issuing a new save. If there is a revision conflict, reread and reconcile the creator's intent with newer work rather than overwriting it.

An upload allocation is not a ready asset. Use advertised media operations, transfer files only through the supported client/provider path, check provider readiness, then attach through a current-revision edit. Explain missing transfer support. For uncertain image generation, observe the existing job rather than starting another. Keep private provider URLs and credentials out of chat.

## Verify and hand back

Read back the changed content and routes. Use private preview and its checklist where available. Check that intended branches and endings remain reachable and identify any external behavior preview suppresses.

Summarize saved changes, remaining gaps and the appropriate next action. Distinguish an applied save from a proposal or failed attempt. Admin publishes a draft; edits to a published journey may already be live. Saved remote changes can reset local Admin undo history. MCP undo/redo is a separate, limited history on the same connection and must respect current permissions and conflicts.
