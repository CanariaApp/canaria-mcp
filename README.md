# Canaria MCP server

[![mcptry](https://mcptry.com/badge/com.decanaria/canaria)](https://mcptry.com/servers/com.decanaria/canaria)

Ask Claude, ChatGPT or any MCP client about hiring trends, job posting counts, company hiring and pay, answered from Canaria's job market data.

**Server URL**

```
https://api.decanaria.com/mcp
```

It is a remote MCP server (Streamable HTTP). You sign in with OAuth or send a Canaria API key. Nothing to install.

This repository holds the setup guide and user documentation. It contains no server code.

## Quick start (about 60 seconds)

### Claude (web, desktop and mobile)

1. In Claude, open **Customize**, then **Connectors**.
2. Search for **Canaria** and choose **Connect**.
   Or choose **Add custom connector**, name it Canaria and enter `https://api.decanaria.com/mcp`.
3. Sign in to Canaria with Google, GitHub or email. Accept the Data Licence if asked.
4. Choose **Personal aggregate access**, or one of your organisation's API keys. Then choose **Allow**.
5. Turn Canaria on in your conversation and ask a question.

### ChatGPT

1. Open [Plugins](https://chatgpt.com/plugins), select the plus button, then **Add custom MCP server** with the server URL `https://api.decanaria.com/mcp` and OAuth authentication.
2. Sign in to Canaria and choose **Personal aggregate access** or an organisation API key.

Menu names in ChatGPT change from time to time. See [Getting started](docs/getting-started.md#chatgpt).

### Cursor, VS Code, Claude Code and other MCP clients

Use the server URL and your Canaria API key in the `X-API-Key` header. Personal access is offered only in Claude and ChatGPT ([why](docs/getting-started.md#where-personal-access-is-offered)).

Claude Code:

```sh
claude mcp add --transport http canaria https://api.decanaria.com/mcp --header "X-API-Key: cn_..."
```

Cursor (`~/.cursor/mcp.json`):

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

VS Code (`.vscode/mcp.json`), which asks for the key once and stores it securely:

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

Any other remote MCP client: point it at `https://api.decanaria.com/mcp` over Streamable HTTP and send `X-API-Key: cn_...` (or `Authorization: Bearer cn_...`).

More clients and details: [Getting started](docs/getting-started.md).

## What you can ask

| Question | Tool the assistant uses |
|---|---|
| "How has Home Depot's monthly hiring in the US changed over the past year?" | `company_hiring_series` |
| "Compare monthly hiring for Walmart and Target over the last six months." | `compare_companies` |
| "How many software developer job postings are there in each state?" | `aggregate` |
| "How has monthly hiring in health care changed in Florida since last year?" | `sector_series` |
| "How many registered nurse postings were there in Ohio each month this year?" | `soc_state_series` |
| "Which occupations grew fastest year over year in California?" | `growth_ranking` |
| "What does a registered nurse earn in Ohio compared with the national benchmark?" | `peer_pay` |
| "Which skills come up most in Data Scientist job postings?" | `skills_by_title` |

The first five also work with free personal access (the sector and occupation series when the current data release carries their data). The rest need an organisation API key, and the pay question needs paid credits. Every answer names its source, Canaria (decanaria.com), with the data release and the date the data runs through.

## Plans

Free with a work email (1,000 credits a month), Lite $49, Starter $149, Team $249 and Growth $499 a month. REST API and MCP share one credit balance. See [decanaria.com/api/pricing](https://decanaria.com/api/pricing).

## Documentation

- [Getting started](docs/getting-started.md): step by step for each client, sign-in, personal and work email accounts
- [Auto-connect for Claude Team and Enterprise](docs/auto-connect.md): connect your Claude organisation's members without a sign-in screen (for administrators)
- [Tool reference](docs/tools.md): every tool, its arguments and its credit cost
- [Credits and limits](docs/credits-and-limits.md): credits, plans, rate limits and the free allowance
- [Troubleshooting](docs/troubleshooting.md): every error code and what to do about it
- [The data](docs/data.md): coverage and freshness

## Help

- Questions and bugs: open an issue in this repository, or email [support@decanaria.com](mailto:support@decanaria.com).
- Security reports: see [SECURITY.md](SECURITY.md).
- Contributing to these docs: see [CONTRIBUTING.md](CONTRIBUTING.md).

Licensed under the [MIT License](LICENSE).
