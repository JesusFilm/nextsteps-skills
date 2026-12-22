# Upcoming features

This page separates the next work on the skills suite from active work on the underlying MCP. It records direction and tracked work, not release dates. Last reviewed 18 December 2026.

## Skills suite

The suite contains a main assistant skill, five specialist workflows for planning, building, Watch videos, translation and review, the skills home page, setup instructions and examples. Next, use them with experienced creators and improve the parts that cause real friction:

- Check how well assistants find the right skill from the home page and ordinary requests.
- Exercise the workflows with real pilot journeys and different languages, keeping source and translated versions clear.
- Improve examples for branching, appropriate writing, mobile card length, media choices and follow-up.
- Link the public suite from NextSteps' MCP setup experience once that integration is implemented and verified.
- Add client-specific installation notes where the client actually supports skill installation.

The suite is maintained under [Create skills suite for using the NextSteps MCP](https://github.com/JesusFilm/core/issues/11085). The repository's [plan](plan.md) records its initial structure and scope.

## Shared video search for the editor and MCP

Explore bringing the updated Watch search to the NextSteps editor’s Video Library and to MCP. Creators and assistants could find the same Jesus Film videos by title, topic, and language. Results should follow Journeys visibility rules and resolve to the exact catalog video and language version. Keep the existing checks that the selected stream can be used on a card.

Compare the same searches in the editor and MCP, then verify that an eligible result can be attached and played.

## Image Library and Image History in MCP

Explore letting assistants find and reuse images from the Image Library and a journey’s Image History. This would help creators reuse existing visuals when building or updating cards. Apply the same access rules as the editor and make each source discoverable when the connection can use it.

Verify that an assistant can reuse an eligible image from each source and that images outside the connection’s access stay unavailable.

## Copy links to individual cards

Let creators copy a direct link to a specific card in a journey, making it easier to share that card or point someone to it. Define whether the link opens the editor, preview or published journey, then verify that it opens the intended card with the appropriate journey access.

## Active MCP work

The following links are the source of current work status. Their appearance here does not mean the changes are already deployed.

| Work | Intended improvement |
| --- | --- |
| [Staging follow-up checks](https://github.com/JesusFilm/core/issues/11081) | Record the deployed revisions and verify the user-visible result of each fix. |
| [Copyable setup prompt](https://github.com/JesusFilm/core/issues/11088) | Improve setup instructions and help when no eligible journeys appear. |
| [Connection management](https://github.com/JesusFilm/core/issues/11078) | Make connection rename, access and expiry changes work reliably. |
| [Disconnect confirmation](https://github.com/JesusFilm/core/issues/11100) | Make the confirmation consistent with the edit dialog. |
| [Navigation defaults](https://github.com/JesusFilm/core/issues/11086) | Align a lone navigation button with an empty default continuation. |
| [Expanded-image guidance](https://github.com/JesusFilm/core/issues/11093) | Explain blurred backgrounds and when image detail calls for a different treatment. |
| [Poll option limits](https://github.com/JesusFilm/core/issues/11099) | Apply the same maximum to poll creation and additions. |
| [AI setup styling](https://github.com/JesusFilm/core/issues/11094) | Give setup and connection controls a consistent visual treatment. |
| [Feature integration](https://github.com/JesusFilm/core/issues/11024) | Integrate the MCP application work into the main codebase. |

Client acceptance, deployment and production rollout remain separate from source completion. The [current features page](current-features.md#implementation-and-verification) records the evidence boundary.

[Future possibilities](future-features.md) · [Skills home](../skills/README.md) · [Main README](../README.md)
