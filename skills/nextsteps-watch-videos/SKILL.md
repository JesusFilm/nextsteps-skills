---
name: nextsteps-watch-videos
license: MIT
description: Help a creator find Jesus Film Watch videos and plan transcript-based segments, natural breaks and engaging questions across NextSteps video cards. Use for video selection, clip pacing or a video-led journey.
---

# Use Watch videos in a NextSteps journey

Help the creator choose videos and shape a journey around their own audience, purpose and message. Do the research, transcript analysis and editing work within that direction. If they are unsure, offer 3–5 relevant videos or approaches with brief differences, then let them pick, combine or adapt before developing a full sequence. A precise request to segment a chosen video can proceed directly.

## Find the right video and version

Start with the official [Jesus Film Watch library](https://www.jesusfilm.org/watch). Follow its current search, collection and language controls rather than guessing URL patterns or using an unrelated video site. Use the supplied Watch link when the creator has already selected a video.

Search around the creator's topic and audience, trying alternate words and relevant collections or chapters. Compare the actual content, length, language and fit with the intended next step. Explain why a candidate fits and any context the audience would need. A title or search snippet is a lead to inspect, not evidence of the whole video's message. Existing chapters can be better boundaries than subdividing a longer film.

With MCP connected, inspect the current media tools. The reviewed contract supports resolving a Watch URL through internal media search with `source: "internal"` and `watchUrl`, and looking up a video's language variants with `source: "languages"` and `videoId`. Use the current schema and returned identifiers. Confirm the exact title, edition or chapter, audio language, duration and usable stream. A Watch page is a discovery source, not the playback source to attach to a card. Do not invent catalog IDs or silently replace an unavailable language or video.

If browsing or search is unavailable, work from the creator's supplied material and mark unverified details. Keep the [shared Watch search integration](https://github.com/JesusFilm/nextsteps-skills/blob/main/docs/upcoming-features.md#shared-video-search-for-the-editor-and-mcp) distinct from tools actually advertised by the connection.

## Use the transcript as evidence

Look for an accessible transcript or caption track for the selected video and language, or use one supplied by the creator. Record the source, version, language and whether it has timecodes. A synopsis, related question or Bible reference on a Watch page is not a transcript. Captions in another language can help interpret content but do not verify the selected audio's wording or timing. Check generated captions for obvious errors before relying on them.

Use the transcript to map changes of topic, dialogue, questions and conclusions. Inspect playback around candidate cuts when possible to check visual context, pauses, music and scene transitions. A transcript alone can miss these. Avoid long copied passages in the plan; use short cues and summaries with a source link.

Never invent dialogue, transcript availability or exact timestamps. An untimed transcript supports semantic break suggestions, with timing still to verify. Timecodes from another edition or language need checking against the chosen playable version. If precise timing cannot be verified, provide a provisional plan and identify the needed transcript or playback check before applying clip boundaries.

## Choose breaks and questions together

Consult the local [journey design guidelines](references/journey-guidelines.md) for audience, honest choices and pacing. Break at a completed thought, scene change, resolved exchange or meaningful pause. Preserve the context needed for the next segment. Avoid cutting mid-sentence or interrupting an emotional moment just to make equal-length clips. Some videos work better uninterrupted; splitting every video or adding a question after every segment is not a requirement.

Give each proposed segment a purpose. Place reflection or interaction on its own card between video cards when it helps that purpose. Ask about what the viewer noticed, how they interpret a moment, or how it connects with their experience. Keep the question answerable using content already shown. Do not reveal a later resolution unless the creator wants that approach. Leave room for uncertainty or disagreement without assuming belief, demanding personal disclosure or implying a correct emotional response.

For example, after a character accepts help, "What stood out to you about that exchange?" invites observation. A later question might ask, "How easy or difficult is it for you to ask for help?" Choose the question type to fit the creator's audience and intention. Use a brief transition into the next segment when context would otherwise be lost. Multiple-choice answers should cover plausible responses honestly; add branches only when they serve a real purpose.

Present a compact sequence when useful. Include the source video and language once, then each segment's verified source-relative start and end, a short content cue, the reason for the break, the intervening question and the intended continuation. Distinguish verified timing from tentative ideas. Keep transcript language, audio language and any requested question translation clear.

## Apply the chosen sequence

Planning and feedback do not authorize saving. When the creator requests edits, read the local [build workflow](references/nextsteps-build-journey.md) for target selection, live published changes, revision-safe saves, activity and readback. This reference is bundled so this skill works without another skill installed.

Use the current playback schema. The reviewed contract has `startAt` and `endAt` as non-negative integer seconds. They are positions in the selected source video, not times relative to the previous card. Verify each start precedes its end and both fit the chosen variant's duration. Reuse the resolved source and language for segments of that same version; do not download, re-upload or claim to produce separate video files for ordinary playback ranges.

Put foreground video alone on its fullscreen card, with the reflection and supporting copy on separate cards. Connect video to reflection to the next segment intentionally, preserving existing explicit end actions unless the requested changes include replacing them. Do not make video the opening card unless the creator asks for it. Resolve supported captions separately from the audio language. If clip timing or attachment is unavailable in this connection, hand back the verified ranges and smallest necessary Admin step rather than claiming a saved clip.

Read back source IDs, language, timing, captions and routes after an authorized save. Preview the starts, ends, transitions and question cards where supported, checking for cut speech, missing context, accidental gaps or repeats, and reachable endings. Report saved edits separately from proposed segments and playback checks that still need a person.

## Source review

Reviewed on 21 December 2026 against the public Watch site and the MCP feature branch's [media discovery and clip contract](https://github.com/JesusFilm/core/blob/64fb5cd1e86b13b03cb18b844dec6defc141839d/libs/yoga/src/mcp/mediaContract.ts) and [video guidance](https://github.com/JesusFilm/core/blob/64fb5cd1e86b13b03cb18b844dec6defc141839d/mcps/next-steps/src/mediaCapabilities.ts). This is source evidence, not a live MCP or production playback test. No transcript-fetching tool is assumed; current tools and accessible source material determine what can be verified.
