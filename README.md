English | [한국어](README.ko.md)

# Marketing Campaign Analysis

An end-to-end analysis of marketing campaign performance using Python, SQL, DuckDB, pandas, and Parquet. I used it to practice profiling a relational dataset, answering business questions with SQL, and presenting the results in charts.

The question guiding the project: **where is the marketing money going, what is it producing, and where could it be used better?**

> The dataset is synthetic, so the findings describe this practice data. They are not claims about real marketing performance.

## Project Goals

- Check that the data is trustworthy before analyzing it.
- Why do conversions spike in November and December?
- Which audiences and channels perform best, and is the difference meaningful?
- Does the choice of attribution model (first-touch vs. last-touch) change the picture?

## Dataset

[Marketing Campaigns Practice Dataset](https://sqlshed.com/practice-datasets/marketing-campaigns/) from SQLShed, released under CC0 (public domain). Five Parquet tables, about 303,600 rows.

| Table | Rows | Primary key | Foreign key | Description |
|---|---:|---|---|---|
| `channels` | 9 | `channel_id` | | Marketing channels and attributes |
| `campaigns` | 600 | `campaign_id` | `channel_id` | Budgets, dates, objectives |
| `ad_groups` | 3,000 | `ad_group_id` | `campaign_id` | Target-audience ad groups |
| `daily_performance` | 260,000 | `performance_id` | `ad_group_id` | Daily impressions, clicks, spend, conversions, conversion value |
| `conversions` | 40,000 | `conversion_id` | `ad_group_id`, first/last-touch channel IDs | Individual conversion events |

## Repository Structure

```text
.
├── data/
│   ├── raw/                 # Source Parquet files & six charts (PNG)
│   └── processed/           # Query results saved as CSV for the charts
├── notebooks/
│   ├── 01_data_profiling.ipynb
│   ├── 02_analysis.ipynb
│   └── 03_visualization.ipynb
├── src/
│   └── setup.py             # DuckDB connection and table registration
├── requirements.txt
└── README.md
```

## Setup

1. Download the five Parquet files from SQLShed and place them in `data/raw/`.
2. From the project root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

3. Run the notebooks in order:
   1. `notebooks/01_data_profiling.ipynb`
   2. `notebooks/02_analysis.ipynb`
   3. `notebooks/03_visualization.ipynb`

The notebooks load the Parquet files through `src/setup.py`, which creates DuckDB views for all five tables. The tool versions are listed in `requirements.txt` (tested with Python 3.14.2).

## Data Quality Notes

- All primary and foreign keys are valid and there are no duplicates. The only NULLs are in `campaigns.ended_on`, which mark ongoing campaigns.
- `daily_performance` and `conversions` do not reconcile: 34,392 vs. 40,000 conversions, and $2.52M vs. $3.28M in value. The 8-day difference in start dates explains only a small part. I documented the gap instead of forcing the numbers to match, and I used `daily_performance` for all spend-based KPIs.
- About 37% of conversions with `touch_count = 1` have different first and last touch channels, which a single touch can't produce. I treat the channel fields as the dataset's attribution output, not as literal customer paths.
- Late 2025 is partial coverage. The number of ad groups reporting per day fell from about 763 in October 2025 to about 212 in December, so I did not compare Nov/Dec 2025 directly with 2024.

## Key Findings

**1. Conversions peak in November and December, and in 2024 the jump came from higher spend per ad group.**
Most months have 1,400 to 1,700 conversions, then December reaches about 2,500 in both 2024 and 2025. Active campaign counts and allocated budgets did not explain it. From October to November 2024, spend rose 59% and conversions rose 79%, so cost per conversion fell about 11%. The number of ad groups reporting stayed flat (about 300 per day), but spend per ad group per day went from $13.32 to $22.27. The data can't show why spend rose, only that it moved with conversions.

![Monthly spend and conversions](data/processed/02_spend_vs_conversions.png)

**2. The attribution model barely changes channel totals.**
About 36% of individual conversions are credited to a different channel under first-touch vs. last-touch, but each channel's total moves only between -2.1% and +2.5%. Most journeys are multi-touch (median 3 touches, and 39% have four or more), so the two models see different channels often, yet the totals come out nearly the same.

![Attribution comparison](data/processed/04_attribution_comparison.png)

**3. No paid audience, objective, or channel returned more conversion value than it cost.**
Among paid channels, ROAS across the 24 audience-objective groups is 0.43 to 0.61, and channel ROAS is 0.51 to 0.56. Display gets the most spend (about 29%), and channel totals differ about 4x, but efficiency is nearly flat. Rankings change by objective, so no audience or channel is reliably best. Email, Organic Search, and Direct have no ad spend but account for about 31% of conversion value, so they can't be judged with ROAS.

![Paid ROAS by audience and objective](data/processed/05_audience_objective_roas.png)

## What I Would Do Next

- Investigate why spend per ad group rose in Nov/Dec 2024 (campaign changes, bids, promotions) before relying on the pattern.
- Don't reallocate budget on audience or channel alone, since paid ROAS differences are small. Test custom_list against other audiences in a controlled comparison.
- Check path-level data to confirm that attribution model choice doesn't matter outside this dataset.

Full write-up: [findings](findings.md)