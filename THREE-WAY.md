# Would the next supplier file erase a local edit?

For people maintaining an n8n import where staff and a supplier can both change the same SKU. I maintain MergeTrace on Apify. This is a read-only rehearsal. If one system owns all writes, use that system directly. If you have no last agreed snapshot, [review the two exports](./merge-catalogs.json) instead. Two files alone cannot tell you who changed a value.

## Try it with synthetic data

[Open the prefilled Apify example](https://apify.com/victor-luo-tools/mergetrace-dataset-dedup/examples/three-way-catalog-sync?utm_source=github&utm_medium=guide&utm_campaign=merge_sync) or [download the n8n workflow](./three-way-sync.json) using Download raw file, then import from file. Choose one route. Live execution sends inputs to Apify for processing and storage and may consume your credits. Use only authorized data. No account token goes in a workflow file, prompt or issue.

In n8n, create a Header Auth credential for the HTTP node. Use header name `Authorization` with value `Bearer YOUR_APIFY_TOKEN`. Run manually. This version makes one live request and does not update a store. On timeout check Apify history before retrying.

| SKU and region | Shared baseline | Store now | Incoming | Expected decision |
|---|---|---|---|---|
| 001 US, price / stock | 20 / 4 | 20 / 6 | 21 / 4 | Propose price 21, keep stock 6 |
| 001 CA, price / stock | 25 / 8 | 24 / 8 | 26 / 12 | Hold both fields because prices diverged |
| 002 US, price / stock | 15 / 9 | 15 / 9 | 15 / 9 | Skip |

The n8n dry run returns **HOLD** and zero eligible rows. Apify can still provide a partial PATCH. Do not send that patch downstream under an all-or-nothing policy.

**Second test.** In the incoming CSV (`second`) change the Canadian price from 26 to 25, retaining stock 12. The local price 24 should survive. Expect READY with two proposals. Repeating the demo is a test, not evidence of real use.

## Next scheduled import

Use `baseline` for the last shared version, `first` for the current local export, `second` for incoming rows. Keep the same field types and unique match columns including currency and location. Replace only the authorized fields listed in `syncFields`. Files must be flat, at most 2 MB and 10,000 rows combined. Do not zero a missing SKU.

Before a real write, require exactly one matching record and atomically compare expected values. After a successful write, verify it and persist only agreed values. Never advance an unresolved row or silently accept a local override as a new shared baseline. By default the workflow is stateless. [Enable persistent checkpoints and recover failed attempts](./RECOVERY.md) when you have a reliable target adapter. This does not resolve concurrent sales. Use an inventory ledger for stock movements. An UNDO instruction is conditional, not an automatic rollback.

## Is this worth paying for?

[Report a test or a blocker](https://github.com/luoshen7134/n8n-apify-workflows/issues/new?template=mergetrace.yml). Would USD 0.25 per 1,000 matched groups plus platform costs justify a pilot? This is research only. No new fee, checkout or commitment. Negative answers help. Issues are public. Do not share customer data or credentials.

Tested with n8n 2.50.20 and MergeTrace 0.3.2. The HOLD path ran live. READY, empty and malformed responses were checked locally.
