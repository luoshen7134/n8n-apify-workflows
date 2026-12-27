# Product CSV cleanup and payout reconciliation examples

Check price changes, duplicate SKUs and missing rows before importing a supplier file.

**[Download the free offline CSV checker](https://github.com/luoshen7134/n8n-apify-workflows/raw/refs/heads/main/merchant-checks/catalog-check.html)** · [Inspect source](https://github.com/luoshen7134/n8n-apify-workflows/blob/main/merchant-checks/catalog-check.html)

Save as `catalog-check.html`, open it in your browser and select **Stock only** or **Price only**. Use the same field in both files. Only shared fields are compared. No Python, account or uploads. For your own files use SKU + Quantity, SKU + Price, or all three (including Shopify variant headers), one currency and up to 10,000 rows per CSV. Keep reports private.

[Report a result or ask about a US$19 review](mailto:business@victorluo.me?subject=Merchant%20check%20%7C%20merchant%20%7C%20CSV%20pilot&body=Example%20or%20own%20files%3A%20%0APlatform%20and%20row%20counts%3A%20%0AFlagged%20keys%3A%20%0AQuestion%3A%20). No attachments. Paid review covers up to 500 rows per file.


## Python alternative

Download [preflight.py](preflight.py), [reference.csv](catalog/reference.csv) and [incoming.csv](catalog/incoming.csv) into the same folder. With Python 3.9+ installed, run the following from that folder.

```sh
python preflight.py reference.csv incoming.csv
```

The sample flags six SKU keys. Each row in the JSON report shows the source line, price and quantity. For example, SKU 000006 appears twice in the incoming file. Resolve that duplicate before choosing a price. A missing SKU alone does not authorize deletion.

Try your own UTF-8 comma-separated files with SKU plus Price or Inventory quantity or both. Matching trims whitespace, keeps leading zeros and respects case. Use one currency, decimal points and whole nonnegative quantities. The script runs offline, prints results and leaves both files unchanged.

**Need a reviewed CSV and change log?** [Ask about the $19 pilot](mailto:business@victorluo.me?subject=Merchant%20check%20-%20offline%20preflight). Include only platform, row counts and number of flagged keys. Keep files and report private.

| Your task | See the result first | Request a pilot |
|---|---|---|
| Check a supplier update before import | [Six flagged SKUs](catalog/review.csv) | [Merchant review · US$19](mailto:business@victorluo.me?subject=Merchant%20check%20-%20supplier%20CSV&body=Platform%20and%20row%20counts%20only%3A%20) |
| Hand a migration exception list to your client | [日英 / Agency approval example](agency.md) · [Matched rows](catalog/matches.csv) and [change log](catalog/change-log.csv) | [Agency review · US$19](mailto:business@victorluo.me?subject=Merchant%20check%20-%20agency%20QA&body=Platform%20and%20row%20counts%20only%3A%20) |
| Investigate an unmatched payout before month-end | [Five settlement outcomes](payout/review.csv) | [Payout review · US$49](mailto:business@victorluo.me?subject=Merchant%20check%20-%20payout%20review&body=Platform%20and%20row%20counts%20only%3A%20) |

Email only your platform and approximate row counts. No attachments or sensitive data. These links open a draft and do not place an order. See scope below.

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
