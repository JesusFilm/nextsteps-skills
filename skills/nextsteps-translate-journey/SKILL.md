---
name: nextsteps-translate-journey
license: MIT
description: Translate or adapt an existing NextSteps journey, or apply language-review feedback, while preserving its structure and setting the correct journey language through MCP.
---

# Translate and adapt a NextSteps journey

Use the creator's target language, audience, terminology and reviewed wording. Translate the intended meaning and interaction, and make cultural adaptation explicit when requested. A clear translation request does not require another planning interview.

## Establish source, destination and scope

Identify the existing authorized journey, whether it is published, the source and target language, and which content the creator wants changed. Use current MCP discovery and schemas; a skill adds guidance, not tool permissions.

If the creator wants to keep the original as a separate language version, first use an actually supported duplication operation or ask them to prepare the copy in Admin. The current MCP has no whole-journey duplication tool. Do not translate the original while waiting for a destination.

Read all relevant content, settings and dependencies, following pagination. Inventory supported visible fields: typography, buttons, poll/multiselect options, form labels, placeholders and hints, supported signup submit text, image alt text and any requested journey/social metadata. Identify text embedded in images or unsupported fields rather than silently omitting it.

Resolve the target language through the catalog. Journey language, Admin form-label locale, video language and caption language are related choices with different availability. Changing a language setting does not translate content.

When the creator asks to review before application, show the proposed changes by field or screen, the content that will be kept, and any missing inputs. Keep that proposal separate from saving, and wait for the requested review before applying it.

## Translate without changing the interaction accidentally

Use [journey design guidelines](references/journey-guidelines.md#translation-and-review) when translating tone, options and calls to action. Preserve the intent of the source interaction; report design concerns separately unless adaptation is requested.

Preserve block IDs, branch destinations, contact details, integration IDs, tracking, media and unrelated settings unless the creator asks to change them. Keep approved text unchanged when applying narrowly scoped reviewer feedback.

Use supplied terminology and an appropriate level of formality. For ministry content, make uncertainty about theological or culturally loaded terms visible to the creator; specialist accuracy needs appropriate review. Back-translation can help discussion but does not certify correctness.

Use explicit supported text edits for the translation. Existing social-preview text can be translated when included in scope; automatic missing-preview fill-in would preserve it instead. Keep form defaults within the available locale support or supply the intended explicit labels.

Set the verified `journey_details_set.languageId` with the related translated-content batch. Keep the change within the current save limits. Do not silently split a translation the creator specifically requires to be atomic; explain the constraint and offer a workable scope.

For available media, look for the correct playable language variant and supported captions. Do not silently substitute another language, replace playback with an external button, or imply that editing the journey can dub a video. Report unavailable variants and leave the media decision explicit.

## Save and review

For an editable target, follow current activity signaling during substantive translation and finish it when done. Use current revisions, coherent saves and the exact original request after uncertain responses. Reread on conflicts to preserve newer changes. Use retained connection-scoped undo/redo only when the requested reversal is still permitted.

Preview saved content for expanded text, clipping, font/script coverage, right-to-left layout where relevant, visible labels and complete routes. Preserve navigation while correcting language fit. Preview suppresses submissions and external actions; it cannot validate delivery or linguistic accuracy.

Report what was saved, which language setting was applied, what was deliberately retained, and every unresolved field, media variant or review item. Distinguish proposals from completed edits. Use an unpublished draft for review-before-publication; changes saved to an already published journey can affect live content. Claim complete translation only when the agreed inventory is accounted for, including explicitly reported exceptions.
