# Credits and limits

## Plans

| Plan | Price | Credits |
|---|---|---|
| Free | $0 (work email) | 1,000 every UTC month |
| Lite | $49 a month | 25,000 a month |
| Starter | $149 a month | 100,000 a month |
| Team | $249 a month | 175,000 a month |
| Growth | $499 a month | 375,000 a month |

Up to 20 organisations per company email domain each get the Free credits; later organisations on that domain, and organisations signed up with a personal email address, get none. See [Getting started](getting-started.md#work-email-accounts).

A full year paid up front gets 15% off. The REST API and MCP share one credit balance and the same prices. Current plans: [decanaria.com/api/pricing](https://decanaria.com/api/pricing).

Personal aggregate access (a verified personal email, through Claude or ChatGPT) has its own allowance: 1,000 credits a month, plus up to 200 free exact counts a day. See [Getting started](getting-started.md#personal-email-accounts).

## What costs credits

**Job postings.** 1 credit = 1 Core job posting first seen in the last 12 months.

| Posting | Credits |
|---|---|
| Core, first seen in the last 12 months | 1 |
| Enriched, first seen in the last 12 months | 1.5 |
| Core, older (history) | 0.5 |
| Enriched, older (history) | 0.75 |

- Core fields are the basic posting. Each enriched field group (occupation, salary, skills, work arrangement, company, ticker) adds 0.5, up to 1.5 in total.
- A posting returned again by `query` or `get` in the same UTC calendar month, to the same organisation, costs 0.
- A file export charges every row it delivers, at these prices. Exports are not reduced by postings you already paid for this month.
- There is no per-call search fee.

**Other tools and datasets.**

| What | Price |
|---|---|
| Company hiring series, company comparison | 22 credits per company-month row |
| Sector series, occupation-by-state series | 20 credits per monthly row |
| Growth ranking | 20 credits per ranked row (a quote with `estimate=true` is free) |
| Skills for a job title | 20 credits per skill returned |
| Grouped counts (`aggregate`) | 0.1 of one row's price per group returned |
| Salary benchmark | $5.20 per national cell, $0.36 per state cell |
| Pay comparison across states | $0.36 per returned cell |
| Layoff notices | $0.25 per row or group |
| Listed-company ranking | $0.1351 per company returned |
| Ticker monthly rows | $0.1351 per row |
| Ticker week and day rows | $0.16 once per ticker-month (free again for 30 days) |

Dollar prices are paid in credits, at the purchase value of your paid credits. Free credits cannot pay dollar prices. The [tool reference](tools.md) lists the price of every tool and dataset, as the server states it.

**Free.** `describe`, `resolve`, `estimate`, `usage`, `help`, `get_operation`, export status checks and saved-search management are free. Counts are free, except a count filtered on a salary, layoff or ticker measure, which costs one group's price. A refusal charges nothing, and a failed export or failed background run costs nothing.

**Retries.** The paid organisation tools and `create_export` take an optional `idempotency_key` (a retry key; the [tool reference](tools.md) shows which). The same key with the same arguments within 24 hours returns the stored result free. A new key reads the latest data release and is charged as a new call. The same key with different arguments is refused (`idempotency_key_reused`). `get_operation` also returns a call's stored result free for 24 hours after it completes. The personal tools take no `idempotency_key`.

## Big calls ask first

A call that may cost more than 2,000 credits is refused with `confirmation_required`. The refusal says how much the call costs up to, and that nothing was charged. Review that figure, then ask your assistant to repeat the call with `confirm=true` to allow it.

## Seeing your credits

- Every answer states `creditsUsed` (0 when free) and, where known, `creditsRemaining`.
- `usage` shows plan credits used and left, prepaid (wallet) credits, and any spending limits. For personal access it shows the monthly allowance used and left.
- `estimate` gives the approximate size and cost of a read before you run it (organisation access).
- `help` with `topic=pricing` explains prices before you pay (organisation access).

## Limits

### Daily queries

| Plan | Queries per UTC day |
|---|---|
| Free | 1,000 |
| Lite, Starter, Team, Growth | No daily limit |

The limit resets at midnight UTC.

### Per-minute load limits

Each key has a per-minute budget of cost units. Cost units measure database load and have nothing to do with credits.

- A read that scans job postings costs 20 units.
- A lookup, estimate or small-table read costs 1 unit.
- Each key has one budget for heavy reads, a separate one for light reads, and one for other tool calls. Every client using the key shares them.

| Plan | Units a minute, per budget |
|---|---|
| Free | 60 |
| Lite | 60 |
| Starter | 120 |
| Team | 120 |
| Growth | 400 |

Each key runs one heavy job-postings read at a time on these plans.

### Other limits

- **New accounts.** For 7 days after an organisation's first plan payment, it can spend at most one tenth of its plan's monthly credits per UTC day. Support can lift this.
- **Spending limits.** An organisation or a key can have a monthly spending limit. Reads stop when it is reached.
- **Page sizes.** `query` returns 10 rows by default and at most 50 per page. `aggregate` returns 200 groups by default and at most 1,000.
- **Exports** need a paid plan.

## How refusals read

A refusal arrives as a tool result marked as an error, inside a normal MCP response (HTTP 200), with an `error` object. Nothing is charged. It holds:

- `code`: a short name such as `rate_limit_exceeded` or `insufficient_credits`
- `message`: what happened, in plain words
- `hint`: what to do next, where it helps
- `retryAfterSeconds`: when to try again, for limits that reset
- `requestId`: quote it if you contact support

For example, a per-minute limit says how many units were used, the limit and when the minute resets. Being out of credits (`insufficient_credits`, `free_allowance_none`, `free_allowance_paused`) has no retry time: waiting does not help, adding credits does. Every code is listed in [Troubleshooting](troubleshooting.md).
