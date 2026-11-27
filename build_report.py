#!/usr/bin/env python3
"""Merge every CSV in a folder into one Excel sales report with totals and a chart.
Usage: python build_report.py input/ sales_report.xlsx
"""
import sys, glob
import pandas as pd
from openpyxl.chart import BarChart, Reference

def main(folder, dst):
    files = sorted(glob.glob(f"{folder}/*.csv"))
    df = pd.concat((pd.read_csv(f).assign(source=f.split("/")[-1]) for f in files), ignore_index=True)
    df["revenue"] = df.qty * df.unit_price
    by_product = df.groupby("product", as_index=False).agg(units=("qty", "sum"), revenue=("revenue", "sum")).sort_values("revenue", ascending=False)
    by_region = df.groupby("region", as_index=False).agg(orders=("qty", "count"), revenue=("revenue", "sum"))
    by_week = df.groupby("source", as_index=False).agg(orders=("qty", "count"), revenue=("revenue", "sum"))
    with pd.ExcelWriter(dst, engine="openpyxl") as xw:
        by_week.to_excel(xw, sheet_name="summary", index=False)
        by_region.to_excel(xw, sheet_name="summary", index=False, startrow=len(by_week) + 3)
        by_product.to_excel(xw, sheet_name="products", index=False)
        df.to_excel(xw, sheet_name="all_rows", index=False)
        ws = xw.sheets["products"]
        ch = BarChart(); ch.title = "Revenue by product"; ch.y_axis.title = "Revenue"
        ch.add_data(Reference(ws, min_col=3, min_row=1, max_row=len(by_product) + 1), titles_from_data=True)
        ch.set_categories(Reference(ws, min_col=1, min_row=2, max_row=len(by_product) + 1))
        ws.add_chart(ch, "E2")
        for s in xw.sheets.values():
            for col in s.columns:
                s.column_dimensions[col[0].column_letter].width = max(len(str(c.value or "")) for c in col) + 3
    print(f"merged {len(files)} files, {len(df)} rows")
    print(by_week.to_string(index=False))
    print(f"total revenue: {df.revenue.sum():,.0f} | top product: {by_product.iloc[0]['product']}")
    print("saved", dst)

if __name__ == "__main__":
    main(*sys.argv[1:3])
