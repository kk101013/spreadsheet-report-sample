# -*- coding: utf-8 -*-
"""
スプレッドシート貼り付け用レポート作成サンプル。

広告などの日次CSVを集計し、Googleスプレッドシートへ貼り付けやすい
CSVと、確認用Excelを出力します。
"""

import sys
from pathlib import Path

import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(__file__).resolve().parent
RAW = BASE / "raw" / "ad_daily_report.csv"
OUT_DIR = BASE / "output"
OUT_DAILY = OUT_DIR / "spreadsheet_daily.csv"
OUT_CHANNEL = OUT_DIR / "spreadsheet_channel_summary.csv"
OUT_XLSX = OUT_DIR / "spreadsheet_report.xlsx"
OUT_REPORT = OUT_DIR / "report_summary.txt"


def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    data["cpc"] = (data["cost"] / data["clicks"]).round(1)
    data["cpa"] = (data["cost"] / data["conversions"]).round(1)
    data["roas"] = (data["revenue"] / data["cost"]).round(2)
    return data


def main():
    if not RAW.exists():
        raise SystemExit(f"入力ファイルが見つかりません: {RAW}")

    data = pd.read_csv(RAW)
    data["date"] = pd.to_datetime(data["date"])
    data = add_metrics(data)

    daily = (
        data.groupby("date")
        .agg(cost=("cost", "sum"), clicks=("clicks", "sum"), conversions=("conversions", "sum"), revenue=("revenue", "sum"))
        .reset_index()
    )
    daily = add_metrics(daily)
    daily["date"] = daily["date"].dt.strftime("%Y-%m-%d")

    channel = (
        data.groupby("channel")
        .agg(cost=("cost", "sum"), clicks=("clicks", "sum"), conversions=("conversions", "sum"), revenue=("revenue", "sum"))
        .reset_index()
        .sort_values("revenue", ascending=False)
    )
    channel = add_metrics(channel)

    OUT_DIR.mkdir(exist_ok=True)
    daily.to_csv(OUT_DAILY, index=False, encoding="utf-8-sig")
    channel.to_csv(OUT_CHANNEL, index=False, encoding="utf-8-sig")

    with pd.ExcelWriter(OUT_XLSX, engine="openpyxl") as writer:
        daily.to_excel(writer, sheet_name="daily", index=False)
        channel.to_excel(writer, sheet_name="channel", index=False)
        data.to_excel(writer, sheet_name="raw_with_metrics", index=False)

    report = f"""スプレッドシート用レポート作成結果
====================================
- 入力行数          : {len(data)} 行
- 日次集計行数      : {len(daily)} 行
- チャネル集計行数  : {len(channel)} 行
- 日次CSV           : {OUT_DAILY.name}
- チャネル別CSV     : {OUT_CHANNEL.name}
- 確認用Excel       : {OUT_XLSX.name}
"""
    OUT_REPORT.write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
