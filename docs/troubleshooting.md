# Troubleshooting

## How errors look

A tool that cannot answer returns a tool result marked as an error, inside a normal MCP response (HTTP 200), with an `error` object:

```json
{
  "error": {
    "code": "confirmation_required",
    "message": "What happened, in plain words.",
    "hint": "What to do next.",
    "requestId": "..."
  }
}
```

- `code` and `message` are always there. `hint` appears where it helps.
- `retryAfterSeconds` appears when waiting will fix it.
- `operationId` appears when a paid call failed unexpectedly.
- Quote `requestId` (and `operationId`) when you contact [support@decanaria.com](mailto:support@decanaria.com).

A refusal charges nothing. Because tool refusals arrive inside an HTTP 200 response, act on `code` and `retryAfterSeconds`, not on an HTTP status. Only the sign-in problems in the first table are real HTTP errors: they are answered before any tool runs, with the HTTP status shown there. One code, `free_mail_aggregates_only`, comes both ways, as its row says.

## Connecting and signing in

| Code | HTTP | What it means | What to do |
|---|---|---|---|
| `missing_api_key` | 401 | No API key or sign-in token was sent. | Add the `X-API-Key` header, or connect with OAuth sign-in. |
| `invalid_api_key` | 401 | The key is not recognised. | Check the key for typos, or create a new one in the app. |
| `ambiguous_credentials` | 401 | Both an API key and a sign-in token were sent. | Send only one. |
| `api_key_disabled` | 401 | The key was disabled or replaced. | Use the current key. |
| `api_key_expired` | 401 | The key has expired. | Create a new key. |
| `ip_not_allowed` | 401 | The key only works from certain IP addresses. | Hosted connectors connect from their own network. Check the key's allowed addresses. |
| `invalid_token` | 401 | The sign-in token is invalid, expired or meant for another server. | Disconnect and reconnect Canaria in your assistant. |
| `free_mail_aggregates_only` | 401, 403 or 503 when connecting; 200 (a tool result) on a tool call | When connecting: the personal email could not be verified, or the personal connection is no longer valid. On a tool call: personal access cannot do this (a tool, argument, filter or grouping outside the personal tools), or the day's 200 free exact counts are used up. | When connecting: reconnect with your verified personal email, or try again shortly after a 503. On a tool call: follow the message. Use one of the personal tools with the arguments its description lists, or wait for midnight UTC for more counts. For anything else, connect with an organisation API key (on the Free plan this needs a verified work email; see [Getting started](getting-started.md#where-personal-access-is-offered)). |
| `auth_unavailable` | 503 | Sign-in checks are briefly unavailable. | Try again shortly. |
| `method_not_allowed` | 405 | The client did not use POST. | Use a client that supports Streamable HTTP. |

If a tool you expect is missing, your access may not include it, or the current data release may not carry its data. With organisation access, ask the assistant to call `usage`: it lists your products and your key's data scope. Personal access has up to seven tools: `sector_series` and `soc_state_series` are listed only when the current data release carries their data, and the other five always are. See [Personal email accounts](getting-started.md#personal-email-accounts). With organisation access, an "Unknown tool" protocol error means the client's tool list is stale: reconnect or refresh tools. With personal access, a call to a tool that is not in the personal list (a series tool included, when the current release does not carry its data) returns `free_mail_aggregates_only` as a tool result instead: refresh tools and use one that is listed.

## Auto-connect errors

Claude Team and Enterprise administrators who set up auto-connect may see `invalid_grant`, `access_denied`, `invalid_target`, `temporarily_unavailable`, `issuer_in_use` or `invalid_request` in Claude's **Test connection** or during setup. Each cause and its fix is in [Auto-connect: Troubleshooting](auto-connect.md#troubleshooting).

## Access and licence

| Code | What it means | What to do |
|---|---|---|
| `product_not_enabled` | Your key does not include this product. | Use a key that does, or contact support about your plan. |
| `product_not_entitled` | Your licence excludes this dataset's product. | As above. |
| `field_not_entitled` | Your licence excludes a field you asked for, filtered or sorted on. | Leave that field out. `describe` lists the fields you can use. |
| `scope_unsupported` | The read cannot keep to your licence's country or source limits. | Narrow the read to your licensed scope. |
| `cutoff_refused` | The read cannot keep to your licence's data cutoff date. | Ask for dates inside your licence. |
| `scoped_key_unsupported_endpoint` | This tool cannot apply your key's limits. | Use another tool or a key without those limits. |
| `entitlement_invalid` | Your licence cannot be read safely. | Contact support. |
| `organisation_frozen` | Your organisation's data access is on hold. | Check the app or contact support. |
| `not_sold` | This dataset or tool is not sold through the API or MCP. | Ask about a data file instead. |
| `tool_unavailable` | A background run's tool is no longer offered to this key. | Run the call directly, or check your access. |
| `entitlement_changed` | Your licence changed after a background run was submitted. | Submit it again. |

## Credits and limits

| Code | What it means | What to do |
|---|---|---|
| `confirmation_required` | The call may cost more than 2,000 credits. The refusal states the most it can cost. | Review the bound, then repeat with `confirm=true`. |
| `insufficient_credits` | Not enough usable credits. It may say how many are `needed`. | Add credits or a plan, or make the read smaller. |
| `free_allowance_none` | This organisation gets no free credits. Up to 20 organisations per company email domain get them; yours is the 21st or later, or it was signed up with a personal email address, which never gets organisation free credits. | Ask to join your domain's first organisation, or choose a plan. |
| `free_allowance_paused` | The free allowance is paused. | Follow the hint. Top-ups and plans still work. |
| `spend_limit_reached` | A monthly spending limit on the key or organisation was reached. | Raise the limit in the app, or wait for next month. |
| `new_account_daily_limit` | A new account's daily spending limit was reached. | Wait for the reset in the hint, or ask support to lift it. |
| `rate_limit_exceeded` | The per-minute limit is used up. | Wait `retryAfterSeconds`. |
| `concurrency_limit_exceeded` | Too many heavy reads are running at once on this key. | Wait as directed, then retry. |
| `daily_cap_exceeded` | The daily query allowance is used up. | Wait for the reset at midnight UTC. |
| `busy` | The data service is busy. | Wait `retryAfterSeconds`. Nothing is charged. |

## Asking the question

| Code | What it means | What to do |
|---|---|---|
| `invalid_arguments` | The arguments do not match the tool's input schema. | The message names the argument and the expected type. |
| `validation_error` | A value is the wrong type, for example text where a number is needed. | Fix the named field. |
| `invalid_request` | The fields, operators or measures cannot be used together. | Follow the message. |
| `invalid_parameter` | A parameter cannot be used for this read. | Follow the message. |
| `not_selective` | The read is too broad. Each tool's rule is in its description in the [tool reference](tools.md): job posting `count` and `aggregate` need a company (`normalizedCompanyName`) or posting ID (`jobID`) in every OR branch, or one occupation (`socCode` eq), alone or with one state (`finalState` eq). `query` needs a company, ticker (`tickerSymbol`) or posting ID in every OR branch, or one occupation together with one state. Counts and groups filtered by a ticker field are refused on posting, company and hiring tables (`ticker_from_data_balance`). | Pick one of the narrowing choices in `howToFix`. For an occupation's postings by state and month, use `soc_state_series`. |
| `unknown_entity` | That dataset name is not served. | Call `describe` for the list. |
| `unknown_field` | That field name is unknown. | Call `describe` for the dataset's fields. |
| `unknown_value` | A filter value is not one of the field's allowed values. | Use `resolve` or `describe` to find the exact value. |
| `invalid_cursor` | The page cursor is invalid, expired or from another read. | Start the pages again. |
| `non_additive_field` | That field cannot be added up across rows. | Choose another measure. |
| `hiring_volume_from_panel` | Hiring volumes come from the hiring summaries. | Use the summary named in the hint, or a hiring series tool. |
| `ticker_volume_from_panel` | Ticker volumes come from the ticker summaries. | Use the summary named in the hint, or `ticker_hiring_series`. |
| `ticker_from_data_balance` | Counts or groups by a ticker field are ticker data. | Use `ticker_hiring_series` or the ticker datasets. Listing records by ticker still works. |
| `salary_from_data_balance` | Pay grouped by occupation is a salary benchmark. | Use `salary_benchmark` or the salary dataset. |
| `breakdown_dimension_required` | A breakdown dataset needs one dimension chosen. | Add an equality filter on one breakdown dimension. |
| `rollup_level_required` | The dataset holds several summary levels. | Filter or group by the level so totals are not counted twice. |
| `entity_required` | Field descriptions need a dataset. | Call `describe` with `entity`. |
| `search_too_short` | The field search text is too short. | Use at least 2 characters. |
| `unknown_topic` | The help topic is unknown. | Use a topic named in the hint. |
| `occupation_not_resolved` | No occupation matched the job title. | Try a shorter title or a 6-digit SOC code. |
| `soc_not_resolved` | No occupation code was found for the title. | As above. `resolve` with `kind=soc` is free. |
| `benchmark_not_found` | No salary benchmark exists for this occupation, nationally either. | Try a related occupation. |
| `no_vintage_before` | No recorded data version exists at or before the `as_of` date. | Use a later date. |
| `not_found` | No matching record, saved search, export or operation is visible to this key. | Check the ID and the key you are using. |

## Answers that are too big or slow

| Code | What it means | What to do |
|---|---|---|
| `response_too_large` | Even the smallest answer is too big to return. | Ask for fewer fields or rows. |
| `result_too_large` | A background answer is too big to store. | Ask for less. Nothing is charged. |
| `query_timeout` | The read took too long. | Narrow it, or run it with `submit_analysis` where offered. |
| `query_error` | The read could not finish. | Narrow it or retry later. |
| `operation_in_progress` | The same call is already running. | Wait as directed, then retry. |
| `operation_expired` | The call ran out of time. Nothing was charged. | Retry. |
| `idempotency_key_reused` | That `idempotency_key` was used with different arguments. | Use a new key. |
| `analysis_unavailable` | A background run could not be queued. | Retry later. |
| `release_unavailable` | No checked data release can be served right now. | Retry later. |
| `not_available` | The current data release cannot supply this read. | Try another read, or retry later. |

## File exports

| Code | What it means | What to do |
|---|---|---|
| `export_not_on_free` | Exports need a paid plan, whatever credits a Free organisation holds. | Use `query` pages, or choose a plan. |
| `export_not_on_data_balance` | These salary or ticker rows are available through search, not export. | Use `query`. |
| `export_too_large` | Too many rows for one export. | Narrow or split it. |
| `export_unavailable` | File export is briefly unavailable. | Retry later. |
| `data_changed` | The row count changed while the file was built. | Submit it again. The failed export is not charged. |
| `worker_lost` | The export stopped or timed out. Reserved credits are refunded. | Submit it again. |
| `export_failed` | The export failed. | Submit it again. Contact support if it keeps failing. |

`get_export` returns these inside a normal status answer, under `error`.

## Saved searches and webhooks

| Code | What it means | What to do |
|---|---|---|
| `saved_search_limit_exceeded` | You have the most saved searches allowed. | Delete one first. |
| `saved_search_feed_running` | A delivery is running for this search. | Wait `retryAfterSeconds`, then retry. |
| `invalid_webhook_url` | The webhook address is not an accepted public HTTPS address. | Use a public `https://` URL. |

## Anything else

| Code | What it means | What to do |
|---|---|---|
| `internal_error` | Something unexpected went wrong on our side. | Retry. If it keeps happening, email support with the `requestId`. |
| `bad_request`, `unauthorized`, `forbidden`, `conflict`, `service_unavailable` | A refusal without a more specific code. | Follow the message and hint. |

A write (an export, a saved search or a webhook) that was recorded before a later step failed comes back with `complete: false`, its ID and a `failure` object. Check it with the tool the hint names before sending it again, so you do not create it twice.

Still stuck? Email [support@decanaria.com](mailto:support@decanaria.com) with the `requestId`, or open an issue in this repository.
