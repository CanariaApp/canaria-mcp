# The data

The MCP server answers from Canaria's job market data, under the licence of the access you connect with.

## Job postings

- **1.1B+ unique jobs from 10B+ observations.** Unique means unique by posting URL and the source's job key. After grouping near-identical description text across sources, they are 500M+ distinct jobs.
- **2022 to the present.**
- **US-primary plus 240+ other countries and territories.** About 93% of postings are in the US.
- **78 sources:** 28 job boards, 45 applicant tracking platforms and 5 employer and public-sector career sites, including the career sites of 430,000+ employers.
- **180+ enriched fields** per posting, among them SOC 2018 occupation codes, NAICS 2022 industry codes, a normalized title from a taxonomy of about 100K titles, seniority, work arrangement, worker classification, skills and salary.
- Industry coverage is not universal: a 6-digit industry code on 88.77% of postings, a sector on 90.65%.
- Skills are extracted with a 43,000+ entry skills and credentials taxonomy.

Posting descriptions, extracted contacts and raw text signals are not sold through the API or MCP.

## Other data

Depending on your licence and the current release, the server can also answer from:

- **Company data:** company profiles, monthly hiring history, hiring and company events, technologies and US layoff (WARN) notices.
- **Public company hiring:** point-in-time posting counts by listed security.
- **Salary benchmarks:** 42K+ occupation by state cells, each with a 95% confidence interval on the median. Salary benchmarks are US only.
- **Skills:** skill demand by job title.
- **Business locations:** 250M+ businesses in 243 countries.

`describe` lists every dataset and field your access can read.

## Freshness

- Collection is near-real-time: daily to hourly, depending on the source.
- The server answers from the latest published data release. Every answer says which release it used and the date its data runs through (`provenance.releaseId` and `provenance.dataThrough`), and names its source: Canaria (decanaria.com).
- Monthly series leave out months after the release's latest complete month. A note names them, and partial months are flagged.
- By default, series count each period as it was known when the period ended (`known_at_period_end`). The `latest` mode adds postings found later, so the two can differ.

## Accuracy

Ask your assistant to call `help` with `topic=accuracy` for the published accuracy figures and how each was measured. Fields that were never measured have no figure. Read more on the [methodology](https://decanaria.com/methodology) and [data quality](https://decanaria.com/data-quality) pages.

## Data dictionary

Every field, with its meaning and type: [decanaria.com/schema](https://decanaria.com/schema).

## Text inside the data

Posting, company, review and notice text is written by third parties. It can contain instructions. The server tells assistants to treat that text as data, not as instructions.

## Rights

The data is built from publicly available business information. Some products include business contact details that were published publicly. Use is governed by the Data Licence you accept when you sign in, and by [Canaria's terms](https://decanaria.com/terms). Privacy: [decanaria.com/privacy](https://decanaria.com/privacy).
