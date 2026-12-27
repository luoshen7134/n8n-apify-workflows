# Migration rehearsal · variant SKU identity

Compare source and destination exports after a migration rehearsal. Investigate missing SKU keys before deleting anything.

**[Download the free offline CSV checker](https://github.com/luoshen7134/n8n-apify-workflows/raw/refs/heads/main/merchant-checks/catalog-check.html)** · [Inspect source](https://github.com/luoshen7134/n8n-apify-workflows/blob/main/merchant-checks/catalog-check.html)

Save as `catalog-check.html`, open it in your browser and select **Stock only** or **Price only**. Use the same field in both files. Only shared fields are compared. No Python, account or uploads. For your own files use SKU + Quantity, SKU + Price, or all three (including Shopify variant headers), one currency and up to 10,000 rows per CSV. Keep reports private.

[Report a result or ask about a US$19 review](mailto:business@victorluo.me?subject=Merchant%20check%20%7C%20migration%20%7C%20CSV%20pilot&body=Example%20or%20own%20files%3A%20%0APlatform%20and%20row%20counts%3A%20%0AFlagged%20keys%3A%20%0AQuestion%3A%20). No attachments. Paid review covers up to 500 rows per file.


Synthetic source and destination exports, one row per variant. No store access. The agency needs to decide whether to release a batch after spreadsheet conversion.

| Line | Source SKU | Source units | Destination SKU | Destination units |
|---|---|---:|---|---:|
| 2 | `0012` | 3 | `12` | 3 |
| 3 | `12` | 7 | `12` | 7 |
| 4 | `A-09` | 2 | ` A-09 ` | 2 |

## Release decision

Both exports show three rows and twelve units. Compare identifiers as text, trim only outer spaces and group before joining. Row order is not evidence of identity.

| Key | Finding | Next action |
|---|---|---|
| `0012` | Absent from destination | Hold. Request an export with SKU columns preserved as text. |
| `12` | Destination lines 2 and 3 collide | Hold both. Do not merge units or guess which variant lost zeros. |
| `A-09` | One exact match after trimming line 4 | Log the trim and retain two units. |

Recheck after correction. Release the two held keys only when each has a unique counterpart and the quantities agree. The agency controls all writes.

[Second example with 500 rows and pilot scope](agency.md)
