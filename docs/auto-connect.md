# Auto-connect for Claude Team and Enterprise

Auto-connect lets the members of your Claude organisation use Canaria in Claude without each of them signing in to Canaria. This page is for the administrators who set it up.

## What it does

- Members of your Claude organisation are connected to Canaria without a sign-in or consent screen.
- Each connection acts as the one organisation API key that a Canaria owner chose for auto-connect. It has exactly that key's access and uses that key's credits.
- A connection lasts one hour at a time. Claude then renews it in the background, and Canaria checks the member again each time.
- These changes end a member's connection at once:
  - removing the member from your Canaria organisation;
  - Canaria marking the member's account read-only;
  - turning auto-connect off;
  - choosing a different auto-connect API key;
  - removing or replacing the trusted Claude issuer.

## Who can set it up

You need both:

- an **owner** of the Canaria organisation, and
- an **Owner** or **Primary Owner** of the Claude organisation.

One person can be both. If two people share the work, the Claude Owner copies a value from Claude and the Canaria owner enters it in Canaria (Option B below).

## Requirements

- A Claude **Team** or **Enterprise** plan.
- The Canaria connector added for your Claude organisation, at `https://api.decanaria.com/mcp`.
- An API key in your Canaria organisation for auto-connect to act as.
- For each member who should connect: a Canaria account that is a member of your Canaria organisation, with the **same email address** as their Claude account (letter case is ignored), and that address **verified** with Canaria. An address counts as verified after a confirmed email sign-up or a sign-in with Google or GitHub. Auto-connect never creates Canaria accounts.

## Option A: one click from Claude (recommended)

1. In Claude, open the Canaria connector.
2. Click **Set up** on the **Auto-connect** row. If the connector has tabs, the row is on the **Configuration** tab.
3. Under **Identity source**, choose **Claude-issued**.
4. Click **Connect**.
5. Sign in to Canaria as an owner of the organisation.
6. Choose the organisation and the API key that auto-connect connections act as, and approve. Approval turns auto-connect on and **replaces** the organisation's current trusted issuers with your Claude organisation's issuer. The approval page lists the issuers it replaces.
7. Back in Claude, click **Test connection** under **Connection status**.

## Option B: in the Canaria app

1. In Claude, open the Canaria connector, click **Set up** on the **Auto-connect** row and choose **Claude-issued** under **Identity source**.
2. Copy the **Issuer URL** Claude shows. It looks like `https://identity.anthropic.com/issuers/<id>`. Copy it exactly as shown.
3. In the Canaria app, open your organisation's **Auto-connect** card (owners only).
4. Add the issuer URL. An organisation can trust up to five issuers, so one Canaria organisation can serve several Claude organisations.
5. Choose the API key auto-connect connections act as.
6. Turn auto-connect on.
7. In Claude, leave **Tenant ID** empty. Canaria does not use one.
8. Click **Test connection** under **Connection status**.

## Values to enter if asked

| Field | Value |
|---|---|
| Resource (MCP server URL) | `https://api.decanaria.com/mcp` |
| Client ID | `https://claude.ai/oauth/mcp-oauth-client-metadata` |
| Tenant ID | Leave empty |

## What is not supported

- Assertions issued by an identity provider (Okta, under **IdP-managed** in Claude). Canaria accepts only **Claude-issued** assertions. Choose **Claude-issued** as the identity source.
- Issuer URLs other than Claude's own (`https://identity.anthropic.com/issuers/<id>`).

## Troubleshooting

Claude's **Test connection** shows the step that failed and the reason Canaria gave. The error code tells you what to do.

### Connection test

| Error | Cause | What to do |
|---|---|---|
| `invalid_grant` | The issuer is not trusted by a Canaria organisation, or auto-connect is off for it. | Check that the issuer URL on the organisation's Auto-connect card matches the one Claude shows exactly, and that auto-connect is on. Or run Option A again. |
| `access_denied` | No member of the Canaria organisation has this email address. | Invite the person to the Canaria organisation with the same email as their Claude account. |
| `access_denied` | The member's email address is not verified with Canaria. | The member signs in to Canaria once to verify the address, then tests again. |
| `access_denied` | The member's Canaria account is read-only. | Contact [support@decanaria.com](mailto:support@decanaria.com). |
| `access_denied` | The organisation has no auto-connect API key, or the key cannot be used (for example it was deactivated). | An owner chooses a working key on the Auto-connect card. |
| `invalid_target` | The resource Claude asked for is not Canaria's MCP server. | Check that the connector's URL is `https://api.decanaria.com/mcp`. |
| `temporarily_unavailable` | A check could not run just now. | Wait a moment and test again. |

### One-click setup (Option A)

| Error | Cause | What to do |
|---|---|---|
| `access_denied` | The person who approved is not an owner of the Canaria organisation. | Ask a Canaria owner to run the setup, or to make you an owner. |
| `issuer_in_use` | Another Canaria organisation has already registered this Claude issuer. | Contact [support@decanaria.com](mailto:support@decanaria.com). Support confirms the Claude organisation is yours and releases the issuer. |
| `invalid_request` | The issuer is not a Claude issuer URL. | Choose **Claude-issued** as the identity source and run the setup again. |

Adding an issuer in the Canaria app (Option B) can also be refused because another Canaria organisation holds it (`issuer_in_use`, contact support as above) or because the organisation already trusts five issuers (remove one first).

More help: [Troubleshooting](troubleshooting.md), or email [support@decanaria.com](mailto:support@decanaria.com).
