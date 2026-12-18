# Getting started

Canaria is a remote MCP server at:

```
https://api.decanaria.com/mcp
```

It speaks Streamable HTTP. There is nothing to install. You connect in one of two ways:

- **Sign in with OAuth.** Claude and ChatGPT do this for you. You sign in to Canaria in your browser and pick what the connection may use.
- **Send an API key.** Editors and other MCP clients send your Canaria API key (it starts with `cn_`) in the `X-API-Key` header. `Authorization: Bearer cn_...` works too.

## Which account do I need?

There are two kinds of access.

| | Personal aggregate access | Organisation access |
|---|---|---|
| Who | Anyone with a verified personal email address | Anyone with a Canaria organisation and API key |
| How you connect | Claude or ChatGPT sign-in only ([why](#where-personal-access-is-offered)) | OAuth sign-in in any client that supports it, or an API key in any client |
| Credits | 1,000 a month, just for you | Your organisation's plan: Free with a work email (1,000 a month) or a paid plan |
| Tools | Counts, grouped counts, hiring series and `usage` | Every tool your organisation's licence includes |
| Individual records, file exports, REST API | No | Yes, depending on plan |

### Work email accounts

Sign up at [app.decanaria.com](https://app.decanaria.com) with your work email. A Free organisation gets 1,000 credits every UTC calendar month.

- Up to 20 organisations per company email domain each get the free credits. The 21st organisation and every later one on that domain gets no free credits. You can ask to join your domain's first organisation instead. The app can send it a join request.
- A personal email address (for example a Gmail address) never gets organisation free credits. Personal aggregate access is separate; see [Personal email accounts](#personal-email-accounts).
- Creating an API key on the Free plan needs a verified work email.
- To connect in Claude or ChatGPT, you pick one of your organisation's API keys during sign-in. The connection then has exactly that key's access and credits.

### Personal email accounts

A verified personal email (for example a Gmail address) can choose **Personal aggregate access** when connecting from Claude or ChatGPT.

What you get:

- 1,000 credits a month, reset at the start of each UTC calendar month.
- Exact counts are free, up to 200 a day (UTC).
- Grouped counts and hiring series cost credits at the standard tool prices.
- Up to seven tools: `count`, `aggregate`, `company_hiring_series`, `compare_companies` and `usage`, plus `sector_series` and `soc_state_series` when the current data release carries their data.
- Grouped counts can use country, state, occupation (SOC) and industry sector dimensions for jobs, companies and places.

One allowance per person. It does not include individual records, file exports or the REST API. For those, use an organisation API key, which needs a verified work email on the Free plan or a paid plan. See [plans](https://decanaria.com/api/pricing).

### Where personal access is offered

The Canaria sign-in page shows **Personal aggregate access** only when all of these hold:

- the connection is being added in Claude (web, desktop and mobile connectors) or in ChatGPT, and
- you signed in with a verified personal email address.

Every other OAuth client, including Claude Code, Cursor, VS Code and any other MCP client, is offered only your organisation's API keys. With a personal email and no organisation, there is no key to pick, so these clients cannot connect. Connect from Claude or ChatGPT instead. To use these clients, you need an organisation API key: on the Free plan that needs a verified work email, so with only a personal email you need an organisation on a paid plan ([plans](https://decanaria.com/api/pricing)). Then use the key through sign-in or in the `X-API-Key` header.

## Claude (web, desktop and mobile)

1. In Claude, open **Customize**, then **Connectors**.
2. Search for **Canaria** in the directory and choose **Connect**.
   Or choose **Add custom connector**, name it Canaria and enter `https://api.decanaria.com/mcp`.
   On Team and Enterprise plans, an organisation owner may need to add the connector first, under **Organization settings > Connectors**.
3. Your browser opens the Canaria sign-in page. Sign in with Google, GitHub or email. Accept the Data Licence if asked.
4. Choose **Personal aggregate access** (personal email), or pick one of your organisation's API keys. Choose **Allow**.
5. Turn Canaria on for your conversation and ask a question.

Once connected, Canaria works in Claude on the web, desktop and mobile. You can disconnect it in Claude at any time.

On Claude Team and Enterprise, administrators can connect members who also belong to your Canaria organisation, without a sign-in screen: see [Auto-connect](auto-connect.md).

Claude's own guide: [custom connectors with remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## ChatGPT

1. In ChatGPT, open [Plugins](https://chatgpt.com/plugins), select the plus button, then **Add custom MCP server**.
2. Enter a name (Canaria) and a short description. Under **Connection**, enter the server URL `https://api.decanaria.com/mcp`, and choose OAuth for authentication.
3. Sign in to Canaria in the browser window that opens.
4. Choose **Personal aggregate access** (personal email), or pick one of your organisation's API keys. Choose **Allow**.

The personal allowance is one per person, whether you connect from Claude, ChatGPT or both. Account and workspace policies in ChatGPT decide who may add custom MCP servers. Menu names in ChatGPT change from time to time; for the current steps, see OpenAI's guide [Connect and test your plugin: Add the MCP server](https://developers.openai.com/plugins/deploy/connect-chatgpt#add-the-mcp-server).

## Claude Code

With an API key:

```sh
claude mcp add --transport http canaria https://api.decanaria.com/mcp --header "X-API-Key: cn_..."
claude mcp get canaria
```

Or add it without a key and sign in through the browser: run the same command without `--header`, then open `/mcp` in Claude Code and choose to authenticate Canaria. During sign-in, pick one of your organisation's API keys. Claude Code is not offered personal access ([why](#where-personal-access-is-offered)).

See the [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp).

## Cursor

Add this to `~/.cursor/mcp.json` (every project) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "canaria": {
      "url": "https://api.decanaria.com/mcp",
      "headers": { "X-API-Key": "cn_..." }
    }
  }
}
```

## VS Code

Add this to `.vscode/mcp.json` in your workspace, or to your user configuration. VS Code asks for the key once and stores it securely:

```json
{
  "inputs": [
    { "type": "promptString", "id": "canaria-key", "description": "Canaria API key", "password": true }
  ],
  "servers": {
    "canaria": {
      "type": "http",
      "url": "https://api.decanaria.com/mcp",
      "headers": { "X-API-Key": "${input:canaria-key}" }
    }
  }
}
```

## Windsurf

Add this to `~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "canaria": {
      "serverUrl": "https://api.decanaria.com/mcp",
      "headers": { "X-API-Key": "cn_..." }
    }
  }
}
```

## Claude API (MCP connector)

Add this to a Messages API request and send the `anthropic-beta: mcp-client-2025-11-20` header. The API key goes in `authorization_token`, without the `Bearer` prefix:

```json
{
  "mcp_servers": [{
    "type": "url",
    "name": "canaria",
    "url": "https://api.decanaria.com/mcp",
    "authorization_token": "cn_..."
  }],
  "tools": [{ "type": "mcp_toolset", "mcp_server_name": "canaria" }]
}
```

See the [Claude API MCP connector reference](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector).

## Any other remote MCP client

- URL: `https://api.decanaria.com/mcp`
- Transport: Streamable HTTP
- Auth: `X-API-Key: cn_...` or `Authorization: Bearer cn_...`, or OAuth 2.1 with PKCE (the server publishes its OAuth metadata). OAuth sign-in from these clients offers your organisation's API keys only, not personal access ([why](#where-personal-access-is-offered)).

## Keep your key safe

- Keep keys in headers, never in URLs.
- Keep config files that hold a key out of version control. Use your client's secret prompt where it has one.
- A key used in a shared connector is shared by everyone who uses that connector. Use a key whose access suits the group.

## After you connect

Ask your assistant to call `usage` first. It shows your credits for the month. With organisation access it also lists your products and your key's data scope; personal access has the tools listed [above](#personal-email-accounts), up to seven. Then ask a question. Good first questions:

- "How has Home Depot's monthly hiring in the US changed over the past year?"
- "How many software developer job postings are there in each state?"
- "Compare monthly hiring for Walmart and Target over the last six months."

If a tool you expect is missing, your access may not include it, or the current data release may not carry its data. See [Troubleshooting](troubleshooting.md).

## How credits show up

- Every answer states its own cost: `creditsUsed` (0 when free) and, where known, `creditsRemaining`.
- `usage` shows your credits for the month. For organisations it splits plan credits and prepaid (wallet) credits. For personal access it shows the monthly allowance used and left.
- A call that may cost more than 2,000 credits is refused with `confirmation_required` until you confirm it. The refusal charges nothing.
- Free tools (`describe`, `resolve`, `estimate`, `usage`, `help` and most counts) never use credits. Personal access has two of them: `usage`, and `count` up to 200 times a day.

More in [Credits and limits](credits-and-limits.md).
