# Resume a partial inventory sync

I maintain [MergeTrace](https://apify.com/victor-luo-tools/mergetrace-dataset-dedup). The optional persistent mode records a baseline and outstanding operations in the caller's Apify account. It does not connect to your storefront. Your adapter performs conditional writes and obtains fresh target snapshots.

## Did the write land before the timeout?

[Check two synthetic SKUs in one Apify run](https://apify.com/victor-luo-tools/mergetrace-dataset-dedup/examples/inventory-retry-checkpoint?utm_source=github&utm_medium=guide&utm_campaign=readback). Both quantities already match. Expect zero proposed deliveries. This saves sync-demo-readback-v03 in your mergetrace-checkpoints-v1 store until deleted. Reserve that space for the sample. Apify credits may apply. No shop access needed.

[Report the outcome or a blocker](https://github.com/luoshen7134/n8n-apify-workflows/issues/new?template=mergetrace.yml) without sharing private data. For partial failures and rejected writes, use the longer test below.

## Try recovery in n8n

Download [sync-recovery.json](./sync-recovery.json) as a raw file. Import into n8n, then attach the same Header Auth credential to all four HTTP Request nodes. Use header name `Authorization` and value `Bearer YOUR_APIFY_TOKEN`. Keep secrets in credentials. Run manually. This makes **four live Apify calls per test** using synthetic rows. The storefront is simulated. Apify usage and persistent storage may consume credits.

| Step | Expected result |
|---|---|
| Reserve | Two SEND operations, neither committed yet |
| Read fresh stock | SKU 001 confirmed, SKU 002 still PENDING, no duplicate writes |
| Report known failure | Only SKU 002 receives RETRY with its original operation ID and a new attempt ID |
| Recover lost response | Readback confirms SKU 002. READY, zero writes remaining |

Each test generates a new space so independent demos cannot collide. Remove only the finished demo's `sync-<space>` record in your named Apify key-value store `mergetrace-checkpoints-v1` when done. Do not use a new space per run in production.

## Integrate a real target

Start from [three-way-sync.json](./three-way-sync.json) and replace the example in Edit Fields with [checkpoint-example.json](./checkpoint-example.json). Set a private, stable space name per target and field policy. Keep one serial worker per space. Supply a fresh target in first and a supplier export in second. Initialize with the last shared baseline. Omit baseline after that, or pass the identical seed. Keep sourceVersion fixed for identical incoming data. Increment it on every changed supplier export. Use exact field names and consistent types.

1. Only consume delivery.write on SEND or RETRY. The review workflow suppresses the whole eligible list on HOLD. A deliberately withheld write remains pending. Do not report it as failed unless you know it was never dispatched. For per-row processing, use the Actor dataset directly and choose an explicit partial-write policy.
2. Match one target row, atomically check expect, apply set and store a receipt keyed by operationId. See [a runnable SQLite example](./sqlite-receipt.py). Run it offline with Python 3.10+ to test duplicate and stale deliveries. Replace this example with a transactional adapter for your target.
3. Refresh first after every attempt. A matching readback advances agreed fields. Timeout alone is not a failure receipt. PENDING means wait or investigate. Only after definitive failure send the current attemptId in failedAttempts. Use comma-separated IDs. A consumed attempt cannot reissue a second time. Reuse the same operationId when retrying the same update.
4. Stop on RECONCILE. Inspect conflicts, missing records and changes made since the attempt. If a run stops before returning results, replay fresh snapshots to inspect outstanding IDs. Check RECOVERY in the run outputs. A crashed worker can leave an outstanding lock in the same-named request queue. Stop workers and verify there is no live writer before investigating that lock. Never reset an active space to force a retry.

The Actor stores selected key and field values plus outstanding proposals until removed. Apify also retains run inputs and outputs under its normal policies. Use authorized data only. Three snapshots together must fit 10,000 rows and 2 MB including the normalized baseline. Unique keys and populated baseline fields are required. No decision engine can tell whether two equal inventory values represent the same sale. This is not a transaction ledger or an exactly-once guarantee across external systems.

Tested on n8n 2.50.20 with MergeTrace 0.3.2. The two-table and stateless three-table workflows remain available.
