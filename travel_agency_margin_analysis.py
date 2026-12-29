#!/usr/bin/env python3
"""Travel Agency Margin Analysis by Product

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python travel_agency_margin_analysis.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Travel Agency Margin Analysis by Product", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_travel_agency_margin_analysis():
    df = load_data()

    df["net_margin_pct"] = df["gross_profit_aed"] / df["gross_bookings_aed"] * 100
    if "operating_cost_aed" in df.columns:
        df["operating_cost_ratio_pct"] = df["operating_cost_aed"] / df["gross_bookings_aed"] * 100
    df = df.sort_values("net_margin_pct", ascending=False)
    weighted = df["gross_profit_aed"].sum() / df["gross_bookings_aed"].sum() * 100
    best, worst = df.iloc[0], df.iloc[-1]
    metrics = {
        "Segments compared": int(len(df)),
        "Weighted-average Net margin %": round(float(weighted), 4),
        "Best segment": str(best["product"]),
        "Highest Net margin %": round(float(best["net_margin_pct"]), 4),
        "Weakest segment": str(worst["product"]),
        "Lowest Net margin %": round(float(worst["net_margin_pct"]), 4),
        "Net margin % range": round(float(best["net_margin_pct"] - worst["net_margin_pct"]), 4),
        "Segments above weighted average": int((df["net_margin_pct"] > weighted).sum()),
        "Total gross_profit_aed": round(float(df["gross_profit_aed"].sum()), 2),
        "Total gross_bookings_aed": round(float(df["gross_bookings_aed"].sum()), 2),
    }
    cols = ["product", "gross_profit_aed", "gross_bookings_aed", "net_margin_pct"] + (["operating_cost_ratio_pct"] if "operating_cost_ratio_pct" in df.columns else [])
    summary = df[cols].round(4)
    notes = [
        f"{best['product']} leads at {best['net_margin_pct']:.2f} vs a weighted average of {weighted:.2f}; {worst['product']} trails at {worst['net_margin_pct']:.2f}.",
        "Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.",
        "Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_travel_agency_margin_analysis()
    write_outputs(_metrics, _summary, _notes)
