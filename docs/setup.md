# Connect your assistant

Skill installation and MCP connection are separate. [Install skills](../skills/README.md) for reusable guidance. Connect MCP so your assistant can discover and use the supported NextSteps actions under your approved access.

## Start in NextSteps

1. Sign in to the NextSteps environment you intend to use.
2. Open **Connected agents** and **Add an agent**, or use the AI setup banner. Copy the MCP URL or agent-assisted setup text shown there. This keeps the URL aligned with your environment.
3. Add the remote MCP connection using your client's supported flow. If it offers scope selection, request both `journeys:read` and `journeys:edit` so the NextSteps approval page can offer both access choices.
4. On the NextSteps **Connect an agent** page, choose **View only** or **View and edit**, review duration and approve yourself.
5. In the existing journey's details, enable **Allow AI editing**. Your current Admin rights still apply. Ask the assistant to list its eligible journeys again.

Use an unpublished draft when you want to review before publication. Changes to an already published journey can change live content. **Try now** on Home creates a published starter through Admin and hands that existing journey to the assistant.

## Client setup references

| Client | Official guide |
| --- | --- |
| ChatGPT | [Connect a custom MCP server](https://developers.openai.com/plugins/deploy/connect-chatgpt) |
| Codex | [MCP connections](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) |
| Claude Code | [Connect tools with MCP](https://code.claude.com/docs/en/mcp) |
| Claude hosted clients | [Custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) |

These clients are addressed by the implementation. Their settings and compatibility can change, and a listed guide is not proof that every live client flow has passed staging verification. Use the [current evidence](current-features.md#implementation-and-verification) when reporting support.

## If the journey list is empty

Check that you signed in to the intended account and environment, approved the connection, have access to the journey, and enabled **Allow AI editing** in that journey's settings. Ask the assistant to retry discovery after the change. An empty filtered page alone does not prove you have no accessible journeys.

## During editing

The green **AI agent active** indicator shows agent work, including planning when the agent signals it. AI badges on the journey list and title show eligibility. Saved agent changes refresh the open editor. Applying remote changes can reset its local undo history; retained MCP edits have their own connection-scoped history.

Connection management is in **Connected agents**. Treat changes to access, duration or disconnect as separate connection operations, and check the saved result. Disconnecting does not delete journey content or successful media assets. See the [known verification gaps](current-features.md#implementation-and-verification).

## Report a connection problem

Identify the first failing stage: adding the server, starting sign-in, loading NextSteps consent, returning after approval, or listing journeys. Include the client, environment and a short error summary. Omit tokens, cookies, secrets, full OAuth URLs and private journey content. Do not repeatedly change connection settings to investigate an uncertain failure.

[Skills home](../skills/README.md) · [Main README](../README.md)
