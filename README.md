# Travel Agency Margin Analysis by Product

**Net margin % by travel product with rent/overhead ratio — where profit actually comes from.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Industry Finance · Tools: Python, pandas

> The friendly version first — full detail underneath.

![Travel Agency Margin Analysis by Product — dashboard summary from sample data](outputs/dashboard.png)
*A visual summary computed from synthetic sample data.*

![Travel Agency Margin Analysis by Product — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Headline results (sample data)

| Metric | Sample value |
|---|---:|
| Segments compared | 6 |
| Weighted-average Net margin % | 16.74% |
| Best segment | Travel insurance |
| Highest Net margin % | 20.21% |
| Weakest segment | Air tickets |
| Lowest Net margin % | 13.60% |

> **Insight:** Travel insurance leads at 20.21 vs a weighted average of 16.74; Air tickets trails at 13.60.

## The business problem
Travel businesses chase gross bookings while thin-margin products quietly consume working capital.

## How it works
1. Compute the headline ratio from two auditable totals — numerator and denominator are both in `outputs/summary.csv`.
2. Rank segments and compare with the weighted average.
3. Quantify the highest-to-lowest gap for follow-up.

## What this shows — hire me for
This project demonstrates margin analysis by product, store or property — and unit economics that show where profit is really made. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Want this built on your data? See my services and contact options: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python travel_agency_margin_analysis.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (6 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `travel_agency_margin_analysis.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Industry KPIs, Margin analysis, Commercial finance · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented in the code and must be replaced with live policy/ERP data before any real decision. Tax projects are estimators, not tax advice.

---
Related projects: [airline-ticket-refund-liability-tracker](https://github.com/kabilanramachandran/airline-ticket-refund-liability-tracker) · [retail-store-profitability-analysis](https://github.com/kabilanramachandran/retail-store-profitability-analysis)
