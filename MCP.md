# Apify MCP recipes for data checks and RSS

I maintain these five Actors. Each link uses the [Apify MCP server](https://docs.apify.com/mcp). Choose one URL below, add it to a Streamable HTTP client and sign in with your own Apify account. No key belongs in a prompt. The endpoint also exposes run and storage helpers. Review client permissions and decline unrelated calls.

**Try discovery first.** List tools and match the exact name below. For an optional live test, paste the quoted request and JSON together. Check pricing before approving. Execution sends data to Apify and can consume credits. Use the synthetic inputs or public feed below.

On 2026-12-27 all five names appeared in authenticated MCP tool lists. The example outcomes were checked via n8n and the Apify API. MCP discovery alone does not run an Actor.

## CargoWatch — Which PO needs expediting?

Server URL `https://mcp.apify.com?tools=victor-luo-tools/cargowatch-order-risk`

> After my approval, use `victor-luo-tools--cargowatch-order-risk` once with the input below. Compare these snapshots without looking up carriers. Show why PO-FAST is short two days while PO-LATER has eight days left.

```json
{
  "previous": "shipment,container,port,eta,ata\nDEMO1,BOX1,USLAX,2027-03-10,",
  "current": "shipment,container,port,eta,ata\nDEMO1,BOX1,USLAX,2027-03-14,",
  "orders": "shipment,container,order,due,buffer_days\nDEMO1,BOX1,PO-FAST,2027-03-15,3\nDEMO1,BOX1,PO-LATER,2027-03-25,3",
  "watchDays": 2
}
```

[Inspect the example and pricing on Apify](https://apify.com/victor-luo-tools/cargowatch-order-risk/examples/late-container-purchase-orders?utm_source=github&utm_medium=mcp_recipe&utm_campaign=cargowatch)

## DataGuard — Will an Airtable CSV import clear a field?

Server URL `https://mcp.apify.com?tools=victor-luo-tools/dataguard-airtable-preflight`

> After my approval, use `victor-luo-tools--dataguard-airtable-preflight` once with the input below. Check for blank overwrites, duplicate keys and invalid prices. Explain why four rows block this batch even though D4 is valid. Do not write to Airtable.

```json
{
  "existing": "SKU,Name,Price\nA1,Lamp,20\nB2,Desk,50",
  "incoming": "SKU,Name,Price\nA1,,21\nB2,Desk,52\nB2,Desk,53\nC3,Rug,unknown\nD4,Chair,30",
  "keyField": "SKU",
  "fieldTypes": "{\"Price\":\"number\"}",
  "skipBlanks": false
}
```

[Inspect the example and pricing on Apify](https://apify.com/victor-luo-tools/dataguard-airtable-preflight/examples/airtable-price-import?utm_source=github&utm_medium=mcp_recipe&utm_campaign=dataguard)

## AgentProof — Did an Excel agent edit outside its allowed range?

Server URL `https://mcp.apify.com?tools=victor-luo-tools/agentproof-excel-validator`

> After my approval, use `victor-luo-tools--agentproof-excel-validator` once with the input below. Run the synthetic fixture only. Flag the extra change at Sales!A2 and the stale total at Sales!B1. Never treat a demo as approval for a real workbook.

```json
{
  "demoCase": "outside",
  "allow": "[\"Sales!A1\"]",
  "expected": "{\"Sales!A1\":11}"
}
```

[Inspect the example and pricing on Apify](https://apify.com/victor-luo-tools/agentproof-excel-validator/examples/excel-outside-range?utm_source=github&utm_medium=mcp_recipe&utm_campaign=agentproof)

**Need to protect local edits?** [Use the three-way example](./THREE-WAY.md) with the same MergeTrace tool below. Supply baseline and syncFields in addition to first, second and keys. Ask for unresolved rows and the batch decision before considering any write.

**Persistent mode** · [Checkpoint guide](./RECOVERY.md). Set syncSpace and sourceVersion to opt in. Never populate failedAttempts from a timeout. Require fresh target data and proof of non-delivery. Use an authorized account and inspect storage costs first.

## MergeTrace — Can I merge catalogs without losing regional prices?

Server URL `https://mcp.apify.com?tools=victor-luo-tools/mergetrace-dataset-dedup`

> After my approval, use `victor-luo-tools--mergetrace-dataset-dedup` once with the input below. Keep leading zeros and separate countries. Identify two ready groups and explain why SKU 002 must be reviewed. Do not publish prices.

```json
{
  "first": "sku,country,price,color\n001,US,20,\n001,CA,28,blue\n002,US,17,red",
  "second": "sku,country,price,color\n001,US,20,green\n002,US,19,red",
  "keys": "sku,country",
  "protectedFields": "price",
  "fold": false
}
```

[Inspect the example and pricing on Apify](https://apify.com/victor-luo-tools/mergetrace-dataset-dedup/examples/merge-regional-skus?utm_source=github&utm_medium=mcp_recipe&utm_campaign=mergetrace)

## FeedPilot — Which RSS items are new?

Server URL `https://mcp.apify.com?tools=victor-luo-tools/feedpilot-rss-monitor`

> After my approval, use `victor-luo-tools--feedpilot-rss-monitor` once with the input below. Read the public NASA feed. Return at most five items with links and identifiers to retain for a second run. Report stale or failed feeds explicitly. Results vary.

```json
{
  "feeds": "https://www.nasa.gov/feed/",
  "staleHours": 168,
  "maxItems": 5
}
```

[Inspect the example and pricing on Apify](https://apify.com/victor-luo-tools/feedpilot-rss-monitor/examples/nasa-rss-to-json?utm_source=github&utm_medium=mcp_recipe&utm_campaign=feedpilot)
