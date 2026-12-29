# Results — Travel Agency Margin Analysis by Product

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Segments compared:** 6
- **Weighted-average Net margin %:** 16.7446
- **Best segment:** Travel insurance
- **Highest Net margin %:** 20.2064
- **Weakest segment:** Air tickets
- **Lowest Net margin %:** 13.598
- **Net margin % range:** 6.6084
- **Segments above weighted average:** 3
- **Total gross_profit_aed:** 1157605.08
- **Total gross_bookings_aed:** 6913312.18

## Interpretation

- Travel insurance leads at 20.21 vs a weighted average of 16.74; Air tickets trails at 13.60.
- Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.
- Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.

Full detail: `outputs/summary.csv`.
