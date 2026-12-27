# 商品登録前のCSV照合 ｜ Pre-import review for agencies

Run a private catalog check before client sign-off. 商品登録前に重複SKU・価格差・数量差を端末内で確認できます。

**[Download the free offline CSV checker](https://github.com/luoshen7134/n8n-apify-workflows/raw/refs/heads/main/merchant-checks/catalog-check.html)** · [Inspect source](https://github.com/luoshen7134/n8n-apify-workflows/blob/main/merchant-checks/catalog-check.html)

Save as `catalog-check.html`, open it in your browser and select **Stock only** or **Price only**. Use the same field in both files. Only shared fields are compared. No Python, account or uploads. For your own files use SKU + Quantity, SKU + Price, or all three (including Shopify variant headers), one currency and up to 10,000 rows per CSV. Keep reports private.

[Report a result or ask about a US$19 review](mailto:business@victorluo.me?subject=Merchant%20check%20%7C%20agency%20%7C%20CSV%20pilot&body=Example%20or%20own%20files%3A%20%0APlatform%20and%20row%20counts%3A%20%0AFlagged%20keys%3A%20%0AQuestion%3A%20). No attachments. Paid review covers up to 500 rows per file.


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
