# スプレッドシート用レポート作成（サンプル）

広告や売上などの日次CSVを集計し、Googleスプレッドシートへ貼り付けやすいCSVと確認用Excelを出力するサンプルです。

API認証を必要としない形にしているため、案件前のサンプル確認や、手作業のスプレッドシート更新を効率化する提案に使いやすい構成です。

## できること

- 日次CSVの読み込み
- CPC、CPA、ROASなどの指標計算
- 日別集計
- チャネル別集計
- スプレッドシートへ貼り付けやすいCSV出力
- 確認用Excelの複数シート出力
- 処理件数レポートの作成

## 実行結果

```
スプレッドシート用レポート作成結果
====================================
- 入力行数          : 12 行
- 日次集計行数      : 4 行
- チャネル集計行数  : 2 行
- 日次CSV           : spreadsheet_daily.csv
- チャネル別CSV     : spreadsheet_channel_summary.csv
- 確認用Excel       : spreadsheet_report.xlsx
```

## ファイル構成

```
spreadsheet-report-sample/
├─ raw/ad_daily_report.csv
├─ build_report.py
├─ output/
│  ├─ spreadsheet_daily.csv
│  ├─ spreadsheet_channel_summary.csv
│  ├─ spreadsheet_report.xlsx
│  └─ report_summary.txt
├─ requirements.txt
└─ README.md
```

## 使い方

```bash
pip install -r requirements.txt
python build_report.py
```

## 技術メモ

- Python / pandas / openpyxl
- 日次・チャネル別の `groupby` 集計
- CPC、CPA、ROASの算出
- UTF-8 BOM付きCSV出力
- Excel複数シート出力

---
*Google Sheets APIへ直接書き込む構成にも拡張できますが、実案件では認証方法と権限範囲の確認が必要です。*
