"""
Sales Report Automator
------------------------
Portfolio sample script.

What it does:
Takes a raw sales CSV (date, product, category, quantity, unit_price) and
automatically generates a clean summary report — total revenue, top products,
category breakdown, and daily trend — as both a console report and a CSV
you can drop straight into a client's weekly workflow.

This is the kind of script that's genuinely useful to pitch to small
business clients: "send me your sales export, I'll automate your weekly
summary" is a real, sellable freelance service.

Usage:
    python sales_report_automator.py sample_sales.csv
    python sales_report_automator.py sample_sales.csv --output summary.csv

Requirements:
    pip install pandas --break-system-packages
"""

import argparse
import sys
from pathlib import Path

import pandas as pd


def load_sales_data(filepath: str) -> pd.DataFrame:
    """Load and validate the sales CSV."""
    path = Path(filepath)
    if not path.exists():
        print(f"Error: file not found — {filepath}")
        sys.exit(1)

    df = pd.read_csv(path)

    required_cols = {"date", "product", "category", "quantity", "unit_price"}
    missing = required_cols - set(df.columns)
    if missing:
        print(f"Error: CSV is missing required columns: {missing}")
        sys.exit(1)

    df["date"] = pd.to_datetime(df["date"])
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df


def build_summary(df: pd.DataFrame) -> dict:
    """Compute the key figures a small business owner actually wants to see."""
    total_revenue = df["revenue"].sum()
    total_units = df["quantity"].sum()

    by_category = (
        df.groupby("category")["revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    top_products = (
        df.groupby("product")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    daily_trend = df.groupby(df["date"].dt.date)["revenue"].sum()

    best_day = daily_trend.idxmax()
    best_day_revenue = daily_trend.max()

    return {
        "total_revenue": total_revenue,
        "total_units": total_units,
        "by_category": by_category,
        "top_products": top_products,
        "daily_trend": daily_trend,
        "best_day": best_day,
        "best_day_revenue": best_day_revenue,
    }


def print_report(summary: dict) -> None:
    """Print a clean, client-friendly console report."""
    print("\n" + "=" * 50)
    print("SALES SUMMARY REPORT")
    print("=" * 50)

    print(f"\nTotal Revenue:  ₹{summary['total_revenue']:,.2f}")
    print(f"Total Units Sold: {summary['total_units']:,}")
    print(f"Best Day: {summary['best_day']} (₹{summary['best_day_revenue']:,.2f})")

    print("\n--- Revenue by Category ---")
    for category, revenue in summary["by_category"].items():
        print(f"  {category:<20} ₹{revenue:,.2f}")

    print("\n--- Top 5 Products ---")
    for product, revenue in summary["top_products"].items():
        print(f"  {product:<25} ₹{revenue:,.2f}")

    print("\n" + "=" * 50 + "\n")


def export_summary(summary: dict, output_path: str) -> None:
    """Export the category + product breakdown as a CSV for the client."""
    rows = []
    for category, revenue in summary["by_category"].items():
        rows.append({"type": "category", "name": category, "revenue": round(revenue, 2)})
    for product, revenue in summary["top_products"].items():
        rows.append({"type": "top_product", "name": product, "revenue": round(revenue, 2)})

    out_df = pd.DataFrame(rows)
    out_df.to_csv(output_path, index=False)
    print(f"Summary exported to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Generate an automated sales summary report.")
    parser.add_argument("input_csv", help="Path to the raw sales CSV file")
    parser.add_argument("--output", default=None, help="Optional path to export summary CSV")
    args = parser.parse_args()

    df = load_sales_data(args.input_csv)
    summary = build_summary(df)
    print_report(summary)

    if args.output:
        export_summary(summary, args.output)


if __name__ == "__main__":
    main()
