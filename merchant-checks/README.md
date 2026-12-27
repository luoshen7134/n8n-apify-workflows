# Product CSV cleanup and payout reconciliation examples

Two synthetic fixtures for testing an ecommerce workflow before giving it any live data. Open a CSV below and choose **Download raw file**. Keep identifiers as text. No account connection or installation needed.

[Merchant CSV Review](../skills/merchant-csv-review/SKILL.md) gives compatible AI assistants a free checklist to reproduce these checks. Start with the synthetic examples. No store or bank credentials required. The agent provider may charge for usage.

## Catalog Ready · compare a supplier file with a reference

[Reference](catalog/reference.csv) · [Incoming](catalog/incoming.csv) · [Matched rows](catalog/matches.csv) · [Exceptions](catalog/review.csv) · [Change log](catalog/change-log.csv)

1. Trim exterior SKU whitespace, logging the old value. Do not cast a SKU to a number.
2. Group incoming rows before joining. A dictionary that silently keeps the last duplicate will miss one of the failures here.
3. Expect 494 matches and six flagged reference SKUs out of 500. Incoming lines 7 and 8 repeat 000006. SKU 000007 is missing. Two prices and two quantities differ. The total counts alone conceal all six issues.

Do not upload the matched subset. Omitting variants can change an import. Review the [Shopify CSV documentation](https://help.shopify.com/en/manual/products/import-export/using-csv) first.

## Export Match · compare payout activity with reported deposits

[Activity](payout/activity.csv) · [Deposit totals](payout/deposit-summary.csv) · [Expected result](payout/review.csv)

Group signed events by payout ID and subtract positive fees. Reject duplicate transaction IDs. Use a full outer join to retain missing records. These simplified examples use USD and unique payout IDs.

| ID | Expected | Reported | Investigation |
|---|---:|---:|---|
| A | 174.00 | 174.00 | Matched after refund |
| B | 281.00 | 278.00 | Check timing, adjustments and reserves for the $3 gap |
| C | 58.20 | 58.20 | Matched |
| D | 38.80 | — | Find the corresponding deposit |
| E | — | 15.00 | Check for a missing activity export |

Missing does not mean zero. The report cannot establish that a processor owes money. See [Shopify payout exports](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details).

## Optional file review by Victor Luo Tools

| Pilot | Scope | Price in USD |
|---|---|---:|
| Catalog Ready | Two flat CSVs, up to 500 rows each. SKU, price and stock checks, normalized matches, exception report and change log | $19 |
| Export Match | One currency and month, up to 1,000 activity rows and 100 payout summaries with a shared payout ID. Read-only report and review notes | $49 |

**Request a quote** at **business@victorluo.me** with subject **Merchant check**. Include the service, platform and row count only. No attachments, customer data, logins or banking details. Never post client files in issues. AI may assist with inquiries. Scope, delivery date, data handling and payment method must be confirmed before work. No store writes, accounting entries or tax advice.

[Service overview and ZIP samples](https://victor-luo-merchant-checks.justcord4.chatgpt.site). All files are also available directly above.
