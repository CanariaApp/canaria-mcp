# Auto-connect for Claude Team and Enterprise

Auto-connect lets the members of your Claude organisation use Canaria in Claude without each of them signing in to Canaria. This page is for the administrators who set it up.

## What it does

- Members of your Claude organisation who also belong to your Canaria organisation are connected to Canaria without a sign-in or consent screen.
- Each connection acts as the one organisation API key that a Canaria owner chose for auto-connect. It has exactly that key's access and data scope.
- Every member connected this way shares that key: its credits, its spending limits and its rate limits. We recommend a dedicated key for auto-connect, so that rotating or deactivating someone's personal key never cuts everyone off.
- A connection lasts one hour at a time. Claude then renews it in the background, and Canaria checks the member again each time.

### When access ends

These changes end a member's connection on their next request to Canaria:

- removing the member from your Canaria organisation;
- Canaria support restricting the member's account (a restricted account cannot connect an API key);
- turning auto-connect off;
- choosing a different auto-connect API key;
- removing or replacing a trusted Claude issuer (this ends the connections made through that issuer);
- the auto-connect API key being deactivated, rotated, expiring or deleted.

Removing someone from your **Claude** organisation works differently. Claude stops renewing their connection, but the connection they already have lasts until it expires, which is at most one hour. To end their access at once, also remove them from your Canaria organisation.

Other changes to the member, such as a change to their Canaria email address, take effect at the next renewal, also within one hour.

## Who can set it up

You need both:

- an **owner** of the Canaria organisation, and
- an **Owner** or **Primary Owner** of the Claude organisation.

One person can be both (Option A or Option B). If two people share the work, use Option B: the Claude Owner and the Canaria owner each do their own steps, in order.

## Requirements

- A Claude **Team** or **Enterprise** plan.
- The Canaria connector added for your Claude organisation, at `https://api.decanaria.com/mcp`.
- An API key in your Canaria organisation for auto-connect to act as. A dedicated key is best (see above).
- For each member who should connect: a Canaria account that is a member of your Canaria organisation, with the **same email address** as their Claude account (letter case is ignored), and that address **verified** with Canaria. To verify it, the member confirms the address from the Canaria sign-up email, or signs in to Canaria with Google or GitHub using that same address. Auto-connect never creates Canaria accounts.
- **Test connection** in Claude checks the account of the person who clicks it. Whoever runs the test must meet the member requirements above too.

## Option A: one click from Claude

Use Option A when your Canaria organisation serves **one** Claude organisation and one person is both a Claude Owner and a Canaria owner.

Option A **replaces all** of the Canaria organisation's trusted issuers with your Claude organisation's issuer. If your Canaria organisation already trusts issuers for other Claude organisations, their members lose their connections. In that case use Option B.

1. In Claude, open the Canaria connector.
2. Click **Set up** on the **Auto-connect** row. If the connector has tabs, the row is on the **Configuration** tab.
3. Under **Identity source**, choose **Claude-issued**.
4. Click **Connect**.
5. Sign in to Canaria as an owner of the organisation.
6. Choose the organisation and the API key that auto-connect connections act as, and approve. Approval turns auto-connect on and replaces the organisation's current trusted issuers with your Claude organisation's issuer. The approval page lists the issuers it replaces.
7. Back in Claude, click **Test connection** under **Connection status**.

## Option B: in the Canaria app

Use Option B when two people share the work, or when one Canaria organisation serves several Claude organisations. An organisation can trust up to five issuers.

### 1. Claude Owner: start the setup in Claude

1. In Claude, open the Canaria connector.
2. Click **Set up** on the **Auto-connect** row. If the connector has tabs, the row is on the **Configuration** tab.
3. Under **Identity source**, choose **Claude-issued**.
4. Copy the **Issuer URL** Claude shows, exactly as shown. It looks like `https://identity.anthropic.com/issuers/<id>`.
5. Leave **Tenant ID** empty. Canaria does not use one.
6. Send the Issuer URL to the Canaria owner. Do not run **Test connection** yet: it can only pass once Canaria trusts the issuer (step 2).

### 2. Canaria owner: trust the issuer in Canaria

1. In the Canaria app, open your organisation settings and find the **Auto-connect** card (owners only).
2. Add the Issuer URL.
3. Choose the API key auto-connect connections act as.
4. Turn auto-connect on.
5. Tell the Claude Owner it is done.

### 3. Claude Owner: test the connection

1. In Claude, open the Canaria connector's **Auto-connect** setup again.
2. Click **Test connection** under **Connection status**.

The test checks your own account, so you must be a member of the Canaria organisation with a verified, matching email address (see Requirements).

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

Claude's **Test connection** shows the step that failed and the reason Canaria gave. The error code tells you what to do. The test runs as the person who clicks it, so "you or the member" below means whoever's account is being checked.

### Connection test

| Error | Cause | What to do |
|---|---|---|
| `invalid_grant` | The issuer is not trusted by a Canaria organisation, or auto-connect is off for it. | A Canaria owner checks, in organisation settings on the Auto-connect card, that the Issuer URL matches the one Claude shows exactly and that auto-connect is on. If your Canaria organisation serves only this Claude organisation, you can run Option A again instead. Option A replaces all trusted issuers, so do not use it when the organisation trusts issuers for other Claude organisations. |
| `access_denied` | No member of the Canaria organisation has this email address. | Invite the person being checked (you, if you ran the test) to the Canaria organisation with the same email address as their Claude account. |
| `access_denied` | The email address of the person being checked is not verified with Canaria. | Confirm the address from the Canaria sign-up email, or sign in to Canaria with Google or GitHub using that same address. Then test again. |
| `access_denied` | The Canaria account of you or the member is restricted by Canaria support. | Contact [support@decanaria.com](mailto:support@decanaria.com). |
| `access_denied` | The organisation has no auto-connect API key, or the key cannot be used (for example it was deactivated or rotated). | A Canaria owner chooses a working key in organisation settings on the Auto-connect card. |
| `invalid_target` | The resource Claude asked for is not Canaria's MCP server. | Check that the connector's URL is `https://api.decanaria.com/mcp`. |
| `temporarily_unavailable` | A check could not run just now. | Wait a moment and test again. |

### One-click setup (Option A)

| Error | Cause | What to do |
|---|---|---|
| `access_denied` | The person who approved is not an owner of the Canaria organisation. | Ask a Canaria owner to make you an owner, or use Option B together with a Canaria owner. |
| `issuer_in_use` | Another Canaria organisation has already registered this Claude issuer. | If you own the other Canaria organisation, remove the issuer from its Auto-connect card in organisation settings first (this releases it at once and ends that organisation's auto-connect connections for it), then run the setup again. Otherwise contact [support@decanaria.com](mailto:support@decanaria.com). Support confirms the Claude organisation is yours and releases the issuer. |
| `invalid_request` | The issuer is not a Claude issuer URL. | Choose **Claude-issued** as the identity source and run the setup again. |

Adding an issuer in the Canaria app (Option B) can also be refused because another Canaria organisation holds it (`issuer_in_use`, handled as above) or because the organisation already trusts five issuers (remove one from the Auto-connect card first).

More help: [Troubleshooting](troubleshooting.md), or email [support@decanaria.com](mailto:support@decanaria.com).
