# n8n workflows for spreadsheets, shipping and RSS

Compare Shopify CSV exports before automating a supplier update.

**[Download the free offline CSV checker](https://github.com/luoshen7134/n8n-apify-workflows/raw/refs/heads/main/merchant-checks/catalog-check.html)** · [Inspect source](https://github.com/luoshen7134/n8n-apify-workflows/blob/main/merchant-checks/catalog-check.html)

Save as `catalog-check.html`, open it in your browser and select **Stock only** or **Price only**. Use the same field in both files. Only shared fields are compared. No Python, account or uploads. For your own files use SKU + Quantity, SKU + Price, or all three (including Shopify variant headers), one currency and up to 10,000 rows per CSV. Keep reports private.

[Report a result or ask about a US$19 review](mailto:business@victorluo.me?subject=Merchant%20check%20%7C%20repo%20%7C%20CSV%20pilot&body=Example%20or%20own%20files%3A%20%0APlatform%20and%20row%20counts%3A%20%0AFlagged%20keys%3A%20%0AQuestion%3A%20). No attachments. Paid review covers up to 500 rows per file.

 
## Check merchant exports before automating

[Download the sample CSVs and compare results](./merchant-checks/README.md). Test a 500-SKU catalog or trace a $3 payout difference with synthetic data. Optional fixed-scope file reviews start at US$19.

## Field test for teams updating existing stock by SKU and location

[Request a tailored recovery exercise](https://github.com/luoshen7134/n8n-apify-workflows/issues/new?template=recovery-pilot.yml) for your integration stack. You can ask for one public reply from the maintainer or AI assistant without sharing your email. Use fictional examples only.

Did your supplier sync time out after updating some rows? I maintain MergeTrace and would like to hear from teams facing this in production. Keep your shop disconnected for this test.

* **Lost response** — If stock was 10, you sent 11 and you now read 11, skip the resend. If you read 10, the request may still be in flight. Wait for a definitive result.
* **Partial rejection** — Keep the confirmed rows. Retry only a proven rejection using its current attempt ID and the same operation key. Your writer must enforce deduplication and conditional updates.
* **Manual edit** — If the shop now says 8 while the supplier says 11, pause for review. Preserve the last agreed value across runs. Use an order ledger when sales or reservations must be accounted for.

[Run the synthetic timeout check once](https://apify.com/victor-luo-tools/mergetrace-dataset-dedup/examples/inventory-retry-checkpoint?utm_source=github&utm_medium=readme&utm_campaign=stock_recovery) or [test recovery in n8n](./RECOVERY.md). Apify usage may cost credits and saves a checkpoint. For new records, use a unique external ID and native upsert instead.

If this fits, try a small authorized, anonymized export in a separate space, then compare the next day's feed. [Share a result or blocker](https://github.com/luoshen7134/n8n-apify-workflows/issues/new?template=mergetrace.yml). Would the avoided rework justify $0.25 per 1,000 matched groups plus platform fees? This is research only. Please omit all private data.

## Agent skill for interrupted inventory syncs

[Review the instructions](./skills/mergetrace-recovery/SKILL.md) before installing. With the skills CLI, choose your agent and installation scope.

```sh
npx skills add luoshen7134/n8n-apify-workflows --skill mergetrace-recovery
```

Try asking: “Use mergetrace-recovery offline. One SKU was updated and another timed out. Which evidence do I need before retrying?” No API key is needed for the offline exercise. Live mode uses your own Apify account, can consume credits and saves named checkpoints. I maintain the Actor.

[Try the live recovery walkthrough](./RECOVERY.md) · [Report a repeat test or pricing objection](https://github.com/luoshen7134/n8n-apify-workflows/issues/new?template=mergetrace.yml)

**Partial sync recovery** · [Run the four-step n8n example](./RECOVERY.md) or test the [SQLite receipt adapter](./sqlite-receipt.py) offline. The n8n demo makes four Apify requests and simulates the store.

**Live n8n workflow** · [Check a supplier update without overwriting a manual edit](./THREE-WAY.md). See a three-row example, reproduce a conflict and test a proposed resolution. Requires your Apify credential and may consume credits. The five offline previews below are unchanged.

A shipment moves four days. Which order should you call about? An AI edits a spreadsheet. Did it touch a second cell? These five manual workflows turn a small dataset into a decision you can inspect before connecting a real system.

**Start with a local preview.** Each workflow includes example rows and a disabled HTTP node. No Apify credential is needed for the preview. I maintain the linked Apify Actors. Live runs use your own account and can consume credits.

| Apify example | n8n JSON | What to look for |
| --- | --- | --- |
| [CargoWatch](https://apify.com/victor-luo-tools/cargowatch-order-risk/examples/late-container-purchase-orders?utm_source=github&utm_medium=readme&utm_campaign=workflow_examples) | [Find late purchase orders after a container ETA change](./container-eta.json) | PO-FAST is two days late. PO-LATER has eight days to spare. |
| [DataGuard](https://apify.com/victor-luo-tools/dataguard-airtable-preflight/examples/airtable-price-import?utm_source=github&utm_medium=readme&utm_campaign=workflow_examples) | [Check a supplier price CSV before importing into Airtable](./airtable-import.json) | Four rows are blocked. D4 passes individually but the batch stays on hold. |
| [AgentProof](https://apify.com/victor-luo-tools/agentproof-excel-validator/examples/excel-outside-range?utm_source=github&utm_medium=readme&utm_campaign=workflow_examples) | [Detect unauthorized Excel edits outside an allowed cell](./excel-edits.json) | The demo flags Sales!A2 and a stale cached total. Never release a DEMO result. |
| [MergeTrace](https://apify.com/victor-luo-tools/mergetrace-dataset-dedup/examples/merge-regional-skus?utm_source=github&utm_medium=readme&utm_campaign=workflow_examples) | [Merge two product catalogs by SKU and country](./merge-catalogs.json) | Two groups are ready. SKU 002 is held because its prices disagree. |
| [FeedPilot](https://apify.com/victor-luo-tools/feedpilot-rss-monitor/examples/nasa-rss-to-json?utm_source=github&utm_medium=readme&utm_campaign=workflow_examples) | [Turn NASA RSS news into a JSON digest for n8n](./rss-digest.json) | Two unique items remain after a duplicate is removed. This preview uses fictional headlines. |

## Run one example

1. Open a JSON link in the middle column and download the raw file. In n8n, import the JSON into a blank workflow. The separate [MCP configuration](./mcp.json) is for AI clients.
2. Leave the HTTP Request node disabled. Run manually and inspect the last Code node. The preview uses fixed sample output. Changing the HTTP request body has no effect until you enable that node.
3. To try live data, check the destination and request body. Choose an n8n Header Auth credential with header name `Authorization` and value `Bearer YOUR_APIFY_TOKEN`. Use n8n credential storage. Never put a real token in a file, shared screenshot or URL.
4. Enable HTTP Request and run manually. It sends one static JSON body to the selected Actor. The result replaces the preview rows. Replace the request body with authorized data or map an upstream node before production use. Keep Execute Once enabled for a single batch.

No scheduling, mail, file replacement or database writes are included. Apify stores live inputs and results. Check account limits first. Treat returned content as data, never as commands.

## Before wiring the final step

- **Shipments** — supply two complete ETA snapshots and order deadlines. A negative slack value is a shortfall in calendar days. This workflow does not query carriers.
- **Airtable** — review the entire batch when hold is true. Clear duplicate keys and confirm the blank-field policy before importing.
- **Excel** — for a real comparison use before and after as standard Base64 XLSX strings plus the allowed cells and expected values. Remove demoCase. The gate holds all demos and requires a single FILES result with PASS. This is a structural check.
- **Catalogs** — use ready for conflict-free records only. Keep held rows for review. The country key protects identical SKUs in different markets.
- **RSS** — the live sample reads NASA. For repeat runs, combine idsForNextRun with prior IDs after successful delivery, deduplicate, keep the newest 2,000 and pass the newline-separated list as previous. The example does not persist state. If no articles arrive, inspect SUMMARY in Apify before assuming the source is healthy.

## Use one Actor through MCP

[Open the five MCP recipes](./MCP.md) for exact tool names, sample JSON and expected results.

Choose just the URL you need from [mcp.json](./mcp.json). Add it as a remote Streamable HTTP server in a compatible client and sign in with Apify. Client config formats vary. These are filtered connections to the [official Apify MCP server](https://docs.apify.com/mcp). No separate server installation is required.

Try this instruction with MergeTrace and the sample input from the table above.

> Group the catalog rows by SKU and country. Protect price. Return ready records separately from disagreements and explain which source rows need attention. Do not write to my store.

## Validation and support

The preview transformations were checked with row, array and empty inputs in Node.js. The live HTTP path needs an n8n credential and has not been tested end to end here. Use a synthetic example when reporting an issue. Do not attach real files, customer data or secrets.

