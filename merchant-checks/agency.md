# 商品登録前のCSV照合 ｜ Pre-import review for agencies

**お試し 1回 US$19** ・商品マスターと更新用CSV各500行まで。SKUを文字列として照合し、価格と在庫の差異、重複、欠落を報告します。店舗へのログインや登録作業は含みません。AIを補助的に使用します。

## 500 rows in both files. Can this update go live?

**Hold six SKUs.** In this synthetic batch, the second copy of 000006 masks the absence of 000007. The price changes offset one another, as do the stock changes. Comparing counts and totals alone misses these exceptions.

| SKU | 更新CSV行 / Line | 確認事項 / Check | 担当者への確認 / Decision requested |
|---|---:|---|---|
| 000006 | 7, 8 | 重複 / duplicate | 正しい行を確認 / Ask supplier which row to retain |
| 000007 | — | 欠落 / absent | 再送を依頼 / Request missing record. Do not infer deletion |
| 000001 | 2 | 9.00 → 8.99 | 価格承認 / Confirm markdown |
| 000002 | 3 | 9.00 → 9.01 | 価格承認 / Confirm increase |
| 000499 | 500 | 10 → 12 | 在庫確認 / Verify additional units |
| 000500 | 501 | 10 → 8 | 在庫確認 / Verify reduction |

[マスター / Reference](catalog/reference.csv) · [更新 / Incoming](catalog/incoming.csv) · [要確認 / Review CSV](catalog/review.csv) · [一致 / 494 matches](catalog/matches.csv) · [空白除去 / One trim](catalog/change-log.csv)

**US$19 pilot** for one pair of flat CSVs, up to 500 rows each, one expected row per SKU. AI-assisted review only. No store changes, listing creation or account access. Scope and timing require confirmation.

[試行のご相談 / Request a pilot](mailto:business@victorluo.me?subject=Merchant%20check%20-%20agency%20QA) — ECサイト名ではなく、利用プラットフォームと概算行数のみお知らせください。Platform and approximate row counts only. No attachments, credentials or customer data.
