# Aftercase AI incident case files

**100 documented AI incidents from 2013 to 2026**, each with its status, 285 linked sources in all, and, where a source publishes one, the documented cost. Open data under CC BY 4.0.

This repository mirrors the open data published at **[aftercase.io/data](https://aftercase.io/data/)**, where every case also has its own page with the full write-up. It is refreshed daily and checked file by file against the site's SHA-256 checksums.

Version: `2026-12-25`.

## Files (in `data/`)

| File | What it is |
|---|---|
| `aftercase-cases.csv` | One row per case (the fields below). |
| `aftercase-cases.json` | The same cases as JSON, with license and attribution. |
| `aftercase-cases.xlsx` | The same, as an Excel workbook. |
| `aftercase-sources.csv` | One row per source link, so every claim can be checked. |
| `cases/<id>.json` | One file per case. |
| `aftercase.bib`, `aftercase.ris` | Citations for reference managers. |
| `datapackage.json` | Frictionless Data descriptor with the full schema. |
| `changelog.json` | Every version, each entry sealing the one before it (SHA-256 chain). |
| `withdrawn.json` | Hashes of cases removed after review (see Corrections). |
| `SHA256SUMS` | Checksums for every file. Check with `sha256sum -c SHA256SUMS` inside `data/`. |

## What's in it

| Category | Cases |
|---|---|
| Wrong answers | 24 |
| Deepfakes & voice clones | 21 |
| Data leaks | 11 |
| Automated decisions | 10 |
| Bias & discrimination | 9 |
| Supply chain & vendors | 6 |
| Fines & lawsuits | 6 |
| AI-powered attacks | 5 |
| Prompt injection & agents | 4 |
| Self-driving & autonomy | 4 |

| Status | Cases |
|---|---|
| On the record | 46 |
| Decided or settled | 25 |
| Reported | 22 |
| Still open | 7 |

22 cases carry a documented cost in US dollars. Costs appear only where a source publishes a figure, and the original amount and currency are kept in `cost_as_reported`.

## How cases are written

- Every case links its sources. Claims that are not proven are attributed ("reported", "alleged"), and disputes and denials are noted.
- Private victims and non-public suspects are not named. The exception is a party named in a published court or tribunal decision.
- `rulebook_verdict` grades the rule that applied (for example the EU AI Act), never the organisation involved.

## Fields (`aftercase-cases.csv`)

| Field | Meaning |
|---|---|
| `id` | Aftercase case ID. Also the case page address: aftercase.io/case/<id>/ |
| `url` | The case page on aftercase.io, with the full write-up |
| `title` | Case title |
| `headline` | Short label for the case, often its headline figure |
| `date` | When the incident happened: year and month (YYYY-MM), or year only |
| `year` | Year of the incident |
| `category` | One of the ten Aftercase categories, such as Deepfakes & voice clones |
| `kind` | Type of incident |
| `sector` | Sector of the organisation involved |
| `region` | Where it happened, as shown on the case page |
| `country` | Main country. Empty when the case is global |
| `africa_lens` | Part of the Africa lens |
| `status_code` | decided, record, reported or pending |
| `status` | Decided or settled; On the record; Reported; Still open |
| `status_basis` | What the status rests on, for example a court ruling or the organisation's own statement |
| `rulebook_verdict` | Aftercase's rulebook grade: Already covered (a rule already applied at the time), Covered since (an AI-specific rule covers it now), Weak spot, or Not covered yet. It grades the rules, not the organisation |
| `rulebook_note` | One line on why the case got that grade |
| `industry` | Industry, as grouped on the rulebook scorecard |
| `eu_ai_act_areas` | EU AI Act areas involved: ban (Article 5), transparency (Article 50), general-purpose models, high-risk (Annex III). Several are separated by " / " |
| `cost_usd_millions` | Documented cost in US$ millions, only where a source publishes a figure. Converted at approximate rates (see aftercase.io/method/) |
| `cost_type` | What the cost is: money stolen, fine, settlement, compensation or write-down |
| `cost_as_reported` | The figure as the source reports it, in its original currency |
| `proceedings` | Court or regulator proceedings: name, stage and date. Several are separated by " / " |
| `source_count` | Number of linked sources |
| `sources` | Each source as "label <url>", separated by " / " |
| `published` | When the case was first published on Aftercase |
| `last_updated` | When the case was last updated |

## Use and credit

You may share and adapt the data for any purpose, including commercially (CC BY 4.0). Please credit:

> Source: Aftercase (https://aftercase.io/data/), licensed CC BY 4.0.

GitHub's "Cite this repository" button uses `CITATION.cff`.

## Corrections and removals

To correct a case or ask for a removal, write to hello@aftercase.io or see [aftercase.io/method](https://aftercase.io/method/#corrections).

This repository keeps **only the latest snapshot**: each sync replaces the previous one, so when a case is withdrawn on aftercase.io it leaves this repository too. `withdrawn.json` lists withdrawn cases by the SHA-256 of their ID, so copies elsewhere can be cleaned in the same way. Dated versions are kept at aftercase.io/data/.

## Related

- Case pages, a rulebook scorecard and a free phishing lab: https://aftercase.io
- Other AI incident trackers worth knowing: the [AI Incident Database](https://incidentdatabase.ai), the [OECD AI Incidents Monitor](https://oecd.ai/en/incidents), [AIAAIC](https://www.aiaaic.org) and the [MIT AI Risk Repository](https://airisk.mit.edu).
