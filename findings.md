# Findings and Recommendations

> The dataset is synthetic, so these recommendations are analytical interpretations of the practice data, not business decisions.

All spend-based KPIs (CPA, ROAS) use `daily_performance` only, because it does not reconcile with the `conversions` event table. ROAS and CPA use paid channels only. ROAS measures conversion value per dollar, not profit.

---

## Analysis 1: Conversion behavior

**Business question:** Why do conversions spike in November and December, and do campaign activity, spend, or efficiency explain it?

**Key findings**
- Conversions peak in November and December in both years. Most months have 1,400 to 1,700 conversions, and December reaches about 2,500 in 2024 and 2025.
- Active campaign counts and allocated budgets did not explain the peak. They were flat in late 2024 and falling in late 2025.
- Actual spend did rise. From October to November 2024, spend rose 59% and conversions rose 79%, so cost per conversion fell about 11% ($105.55 to $93.98).
- The 2024 jump came from higher spend per ad group, not more ad groups. About 300 ad groups reported per day in both months, but spend per ad group per day rose from $13.32 to $22.27.
- The median conversion has 3 touches (average 3.58). Two touches is the most common (26%), and 39% of conversions have four or more.
- First-touch and last-touch attribution give channels nearly the same totals (-2.1% to +2.5%), even though about 36% of individual conversions are credited to a different channel.

**What it might mean:** The seasonal peak looks like a pattern in this dataset, and in 2024 it coincided with higher spend per ad group and a modest efficiency gain (conversion rate about 1.10% to 1.20%). Individual disagreements between attribution models cancel out at the channel level, so the model choice barely changes which channels look strong.

**Limitations**
- Spend and conversions moved together, but the data cannot show that spend caused the increase.
- Late 2025 is partial coverage. Reporting ad groups fell from about 763 per day in October to about 212 in December, so Nov/Dec 2025 cannot be compared directly with 2024.
- About 37% of single-touch conversions have different first and last channels, so the attribution fields describe how the dataset assigns credit, not literal customer paths.
- `daily_performance` and `conversions` do not reconcile (34,392 vs. 40,000 conversions).

**Recommendation**
- Plan for higher volume in November and December, since the pattern appears in both years.
- Before relying on the 2024 spend pattern, investigate why spend per ad group rose (campaign changes, bids, promotions). The data cannot say.
- Verify the attribution result with path-level data, which this dataset does not provide.

---

## Analysis 2: Target audience effectiveness

**Business question:** Which audiences perform best, and does the ranking hold across campaign objectives?

**Key findings**
- Among paid channels, no audience-objective group returned more conversion value than it cost. ROAS across the 24 groups ranges from 0.43 to 0.61.
- Differences between audiences are modest, and rankings change by objective. Custom_list ranks first in conversions and traffic (narrowly), second in awareness, and fourth in retention. Lookalike swings from best in retention (0.61) to worst in awareness (0.43).
- Lookalike retention alone accounts for about 13% of all spend ($418K, ROAS 0.61).

**What it might mean:** Audience and objective differences in return are small, and no audience is reliably best.

**Limitations**
- An early version of this analysis divided all conversion value, including value from unpaid channels, by paid spend only. That inflated ROAS and made some awareness groups look profitable (above 1.0). After restricting to paid channels, every group fell below 1.0 and the conclusion changed.
- ROAS is not profit. Margin and other costs are not included.
- Some audience-objective groups are small, so narrow rank differences are not reliable.

**Recommendation**
- Do not reallocate budget on audience alone.
- If this were real, test custom_list against other audiences in a controlled comparison, since it ranked first or second in most objectives.

---

## Analysis 4: Channel and medium performance

**Business question:** Where does performance come from, and which channels earn their share of the budget?

**Key findings**
- Display receives the most spend (about 29%) and Retargeting the least (about 8%). Volume metrics differ about 4x across paid channels, which mostly reflects budget size.
- Efficiency is nearly flat. Among paid channels, ROAS is 0.51 to 0.56 and CPA is $127 to $141. Display is slightly ahead overall.
- The ranking changes by objective. Paid Search leads awareness (0.60), Affiliate leads retention (0.64), and Display ranges from tied first to last. No channel is reliably best.
- Email, Organic Search, and Direct have no ad spend but account for about 31% of conversion value. Their conversion rates (1.04% to 1.11%) are in line with paid channels.

**What it might mean:** Channels differ in scale because they receive different budgets, not because one converts reliably better.

**Limitations**
- Channel here is the campaign's channel, which is a different basis from the first-touch and last-touch channels in `conversions`.
- ROAS and CPA do not apply to unpaid channels, so they can only be compared on conversions and conversion rate.
- Some channel-objective cells are small.

**Recommendation**
- Judge channels within objectives, not on one overall ranking.
- Do not move budget based on the small overall ROAS gaps (0.51 to 0.56).
- Do not use ROAS to evaluate Email, Organic Search, or Direct. Track them on conversions and conversion rate.

---

## Summary

Across all three analyses, the main pattern is that conversions are seasonal, spend rose with them in 2024, and efficiency differences between audiences, channels, and attribution models are small. No paid group returned more conversion value than it cost. The strongest conclusions are about what the data cannot support: shifting budget on small gaps, treating attribution fields as customer paths, or comparing late 2025 with 2024.