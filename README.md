# PulseFit: BI Solution for a Fitness Chain

End-to-end Business Intelligence project for **PulseFit**, a fictional chain of gyms with five
branches in Tunisia (Tunis Lake, Sousse Corniche, Sfax Center, Bizerte Port, Nabeul Plage).
Database Management course project at Tunis Business School (Dec 2025), team of 3.

> **The data is synthetic.** It was generated with a Python script that deliberately adds dirty values
> (duplicates, misspelled branch names, malformed phones and emails, negative or 10× amounts,
> bookings dated before the member joined), so the ETL has real problems to solve.

## Problem
PulseFit tracks members, payments, visits, trainers, classes and bookings in separate files and
has no single view of revenue, activity or retention per branch. The goal: clean the data, model
it as a star schema and give management a Power BI dashboard.

## Pipeline

```mermaid
flowchart LR
    A[generate_raw_data.py<br/>6 dirty CSVs] --> B[PulseFit_ETL.ipynb<br/>pandas cleaning]
    B --> C[clean_all_fact_data.py<br/>remove orphan rows]
    C --> D[Star schema<br/>3 facts, 4 dims]
    D --> E[Power BI dashboard<br/>DAX measures]
```

| Table | Raw rows | Clean rows |
|---|---|---|
| members | 500 | 352 |
| payments | 1,500 | 1,033 |
| visits | 1,998 | 1,415 |
| bookings | 1,200 | 837 |
| trainers / classes | 30 / 60 | 30 / 60 |

Cleaning includes: normalizing branch names, gender and membership types, phone and email formats,
removing duplicates, fixing negative and outlier amounts, imputing missing check-out times, and
dropping fact rows whose member no longer exists.

**Star schema** (details in [`week 2/data_model_diagram.md`](week%202/data_model_diagram.md)):
facts `FactPayments`, `FactVisits`, `FactBookings`; dimensions `DimMembers`, `DimClasses`,
`DimTrainers`, `DimDate`. Measures are listed in [`week 2/measure_definitions.md`](week%202/measure_definitions.md).

## Dashboard

The dashboard is a Power BI project (`dashboard/PulseFit.pbip`, PBIR + TMDL, so it diffs in git).
The original course version is kept as `week 4/Final_Dashboard.pbix`.

![Executive page](screenshots/01_executive.jpg)
![Members & Activity page](screenshots/02_members_activity.jpg)
![Operational page](screenshots/03_operational.jpg)

**Dec 2026 update** (rebuilt with Claude Code and Microsoft's Power BI authoring tools):
- Fixed a model bug: visits were related to the date table through a date-time column, so no visit
  matched a date and the year slicer did not filter visits. Visits now join on a `visit_date` column.
- Data source is now a `DataFolder` parameter instead of a hard-coded path. By default it reads the
  clean CSVs from this GitHub repo, so the report refreshes on any machine.
- Membership types are normalized in Power Query (e.g. "ANNUAL" -> "Annual").
- New measures (Active Members, Visits per Member, Revenue per Member, No-show Rate, Attendance Rate)
  and a new **Members & Activity** page with a branch scorecard.
- Executive page: revenue by membership type, Total Members card (replaces a MOM growth card that showed 0
  without a month selected).
- New dark theme (`PulseFitSlate`) applied across all pages.

## Key insights (from the clean data)
- Total revenue: **302,550 TND** over 2022 – mid-2025, rising from 44,940 TND (2022) to 114,930 TND (2024).
- **Sousse Corniche** brings the most revenue (74,930 TND); Nabeul Plage the least (49,380 TND).
- **Annual** memberships bring **50.5%** of revenue from 18.5% of payments; Annual + 6-Month bring about **81%**.
- About **60%** of members are active (212 of 352); 73 cancelled, 67 expired.
- Visits are spread evenly between 06:00 and 21:00 (about 4.1 visits per member): no clear peak hour.
- About **11%** of class bookings are no-shows (95 of 837).
- **Nabeul Plage** has the weakest engagement (51% active, 726 TND per member vs 890 overall);
  **Sfax Center** has the most no-shows (16.1% vs 8.8% at Sousse Corniche and Tunis Lake).

Full write-up: [`week 4/insights_storytelling.md`](week%204/insights_storytelling.md).

## Repository
```
data/raw/            generated dirty CSVs
data/processed/      clean CSVs loaded by Power BI
week 1/              use case, data dictionary, generator, ETL notebook
week 2/              data modelling plan, star schema, measure definitions
week 3/              Power BI build guide
week 4/              original dashboard (.pbix), insights, presentation
dashboard/           current dashboard as a Power BI project (.pbip)
screenshots/         dashboard pages
clean_*.py           post-ETL integrity checks (orphan rows)
```

## How to run
```bash
python -m venv venv && venv\Scripts\activate
pip install -r "week 1/requirements.txt"
python "week 1/generate_raw_data.py"     # optional: regenerates data/raw (random, so numbers change)
jupyter notebook "week 1/PulseFit_ETL.ipynb"   # run all cells -> data/processed
python clean_all_fact_data.py
```
Then open `dashboard/PulseFit.pbip` in Power BI Desktop and click Refresh (choose *Anonymous* if
asked how to connect). The data loads from this repo's `data/processed` folder on GitHub. To use
your own copy instead (for example after re-running the scripts), set the `DataFolder` parameter
(Transform data > Edit parameters) to the full path of your local `data\processed\` folder.

## Tools
Python (pandas, numpy), Jupyter, Power BI Desktop, DAX.
