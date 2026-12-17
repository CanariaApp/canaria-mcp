# Troubleshooting

## How errors look

A tool that cannot answer returns a normal result marked as an error, with an `error` object:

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

A refusal charges nothing. Sign-in problems are answered before any tool runs, with the HTTP status shown below.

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
| `free_mail_aggregates_only` | 401, 403, 503 | Personal access cannot do this, or the personal email could not be verified. | Use one of the personal tools, reconnect with your verified personal email, or connect with an organisation API key. |
| `auth_unavailable` | 503 | Sign-in checks are briefly unavailable. | Try again shortly. |
| `method_not_allowed` | 405 | The client did not use POST. | Use a client that supports Streamable HTTP. |

If a tool you expect is missing, your access may not include it, or the current data release may not carry its data. Ask the assistant to call `usage` to see what your access includes. An "Unknown tool" protocol error means the client's tool list is stale: reconnect or refresh tools.

## Access and licence

| Code | HTTP | What it means | What to do |
|---|---|---|---|
| `product_not_enabled` | 403 | Your key does not include this product. | Use a key that does, or contact support about your plan. |
| `product_not_entitled` | 403 | Your licence excludes this dataset's product. | As above. |
| `field_not_entitled` | 403 | Your licence excludes a field you asked for, filtered or sorted on. | Leave that field out. `describe` lists the fields you can use. |
| `scope_unsupported` | 403 | The read cannot keep to your licence's country or source limits. | Narrow the read to your licensed scope. |
| `cutoff_refused` | 403 | The read cannot keep to your licence's data cutoff date. | Ask for dates inside your licence. |
| `scoped_key_unsupported_endpoint` | 403 | This tool cannot apply your key's limits. | Use another tool or a key without those limits. |
| `entitlement_invalid` | 403 | Your licence cannot be read safely. | Contact support. |
| `organisation_frozen` | 403 | Your organisation's data access is on hold. | Check the app or contact support. |
| `not_sold` | 403 | This dataset or tool is not sold through the API or MCP. | Ask about a data file instead. |
| `tool_unavailable` | 200 | A background run's tool is no longer offered to this key. | Run the call directly, or check your access. |
| `entitlement_changed` | 200 | Your licence changed after a background run was submitted. | Submit it again. |

## Credits and limits

| Code | HTTP | What it means | What to do |
|---|---|---|---|
| `confirmation_required` | 400 | The call may cost more than 2,000 credits. The refusal states the most it can cost. | Review the bound, then repeat with `confirm=true`. |
| `insufficient_credits` | 402 | Not enough usable credits. It may say how many are `needed`. | Add credits or a plan, or make the read smaller. |
| `free_allowance_none` | 402 | No free credits are available, often because a colleague's organisation already holds your email domain's allowance. | Ask to join that organisation, or choose a plan. |
| `free_allowance_paused` | 402 | The free allowance is paused. | Follow the hint. Top-ups and plans still work. |
| `spend_limit_reached` | 429 | A monthly spending limit on the key or organisation was reached. | Raise the limit in the app, or wait for next month. |
| `new_account_daily_limit` | 429 | A new account's daily spending limit was reached. | Wait for the reset in the hint, or ask support to lift it. |
| `rate_limit_exceeded` | 429 | The per-minute limit is used up. | Wait `retryAfterSeconds`. |
| `concurrency_limit_exceeded` | 429 | Too many heavy reads are running at once on this key. | Wait as directed, then retry. |
| `daily_cap_exceeded` | 429 | The daily query allowance is used up. | Wait for the reset at midnight UTC. |
| `busy` | 503 | The data service is busy. | Wait `retryAfterSeconds`. Nothing is charged. |

## Asking the question

| Code | HTTP | What it means | What to do |
|---|---|---|---|
| `invalid_arguments` | 200 | The arguments do not match the tool's input schema. | The message names the argument and the expected type. |
| `validation_error` | 422 | A value is the wrong type, for example text where a number is needed. | Fix the named field. |
| `invalid_request` | 400 | The fields, operators or measures cannot be used together. | Follow the message. |
| `invalid_parameter` | 400 | A parameter cannot be used for this read. | Follow the message. |
| `not_selective` | 400 | The read is too broad. Job posting reads need a company, ticker, posting ID or one occupation in one state. | Pick one of the narrowing choices in `howToFix`. For an occupation's postings by state and month, use `soc_state_series`. |
| `unknown_entity` | 404 | That dataset name is not served. | Call `describe` for the list. |
| `unknown_field` | 400 | That field name is unknown. | Call `describe` for the dataset's fields. |
| `unknown_value` | 400 | A filter value is not one of the field's allowed values. | Use `resolve` or `describe` to find the exact value. |
| `invalid_cursor` | 400 | The page cursor is invalid, expired or from another read. | Start the pages again. |
| `non_additive_field` | 400 | That field cannot be added up across rows. | Choose another measure. |
| `hiring_volume_from_panel` | 400 | Hiring volumes come from the hiring summaries. | Use the summary named in the hint, or a hiring series tool. |
| `ticker_volume_from_panel` | 400 | Ticker volumes come from the ticker summaries. | Use the summary named in the hint, or `ticker_hiring_series`. |
| `ticker_from_data_balance` | 400 | Counts or groups by a ticker field are ticker data. | Use `ticker_hiring_series` or the ticker datasets. Listing records by ticker still works. |
| `salary_from_data_balance` | 400 | Pay grouped by occupation is a salary benchmark. | Use `salary_benchmark` or the salary dataset. |
| `breakdown_dimension_required` | 400 | A breakdown dataset needs one dimension chosen. | Add an equality filter on one breakdown dimension. |
| `rollup_level_required` | 400 | The dataset holds several summary levels. | Filter or group by the level so totals are not counted twice. |
| `entity_required` | 200 | Field descriptions need a dataset. | Call `describe` with `entity`. |
| `search_too_short` | 200 | The field search text is too short. | Use at least 2 characters. |
| `unknown_topic` | 200 | The help topic is unknown. | Use a topic named in the hint. |
| `occupation_not_resolved` | 200 | No occupation matched the job title. | Try a shorter title or a 6-digit SOC code. |
| `soc_not_resolved` | 404 | No occupation code was found for the title. | As above. `resolve` with `kind=soc` is free. |
| `benchmark_not_found` | 404 | No salary benchmark exists for this occupation, nationally either. | Try a related occupation. |
| `no_vintage_before` | 400 | No recorded data version exists at or before the `as_of` date. | Use a later date. |
| `not_found` | 404 | No matching record, saved search, export or operation is visible to this key. | Check the ID and the key you are using. |

## Answers that are too big or slow

| Code | HTTP | What it means | What to do |
|---|---|---|---|
| `response_too_large` | 200 | Even the smallest answer is too big to return. | Ask for fewer fields or rows. Nothing is charged. |
| `result_too_large` | 200 | A background answer is too big to store. | Ask for less. Nothing is charged. |
| `query_timeout` | 504 | The read took too long. | Narrow it, or run it with `submit_analysis` where offered. |
| `query_error` | 504 | The read could not finish. | Narrow it or retry later. |
| `operation_in_progress` | 409 | The same call is already running. | Wait as directed, then retry. You get the first call's answer. |
| `operation_expired` | 409 | The call ran out of time. Nothing was charged. | Retry. |
| `idempotency_key_reused` | 422 | That `idempotency_key` was used with different arguments. | Use a new key. |
| `analysis_unavailable` | 200 | A background run could not be queued. | Retry later. |
| `release_unavailable` | 503 | No checked data release can be served right now. | Retry later. |
| `not_available` | 400, 503 | The current data release cannot supply this read. | Try another read, or retry later. |

## File exports

| Code | HTTP | What it means | What to do |
|---|---|---|---|
| `export_not_on_free` | 400 | Exports need a paid plan, whatever credits a Free organisation holds. | Use `query` pages, or choose a plan. |
| `export_not_on_data_balance` | 400 | These salary or ticker rows are available through search, not export. | Use `query`. |
| `export_too_large` | 400 | Too many rows for one export. | Narrow or split it. |
| `export_unavailable` | 503 | File export is briefly unavailable. | Retry later. |
| `data_changed` | 200 | The row count changed while the file was built. | Submit it again. The failed export is not charged. |
| `worker_lost` | 200 | The export stopped or timed out. Reserved credits are refunded. | Submit it again. |
| `export_failed` | 200 | The export failed. | Submit it again. Contact support if it keeps failing. |

`get_export` returns these inside a normal status answer, under `error`.

## Saved searches and webhooks

| Code | HTTP | What it means | What to do |
|---|---|---|---|
| `saved_search_limit_exceeded` | 409 | You have the most saved searches allowed. | Delete one first. |
| `saved_search_feed_running` | 409 | A delivery is running for this search. | Wait `retryAfterSeconds`, then retry. |
| `invalid_webhook_url` | 422 | The webhook address is not an accepted public HTTPS address. | Use a public `https://` URL. |

## Anything else

| Code | HTTP | What it means | What to do |
|---|---|---|---|
| `internal_error` | 500 | Something unexpected went wrong on our side. | Retry. If it keeps happening, email support with the `requestId`. |
| `bad_request`, `unauthorized`, `forbidden`, `conflict`, `service_unavailable` | 400, 401, 403, 409, 503 | A refusal without a more specific code. | Follow the message and hint. |

A write (an export, a saved search or a webhook) that was recorded before a later step failed comes back with `complete: false`, its ID and a `failure` object. Check it with the tool the hint names before sending it again, so you do not create it twice.

Still stuck? Email [support@decanaria.com](mailto:support@decanaria.com) with the `requestId`, or open an issue in this repository.
