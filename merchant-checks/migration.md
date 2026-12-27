# Migration rehearsal · variant SKU identity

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
