"""Reference target adapter for the sku/site/qty example. Offline self-test only."""
import json
import sqlite3


def write_once(db, operation):
    """Apply a conditional change and its receipt in one SQLite transaction.

    Use a dedicated connection (autocommit disabled). The caller must check
    delivery.action and any batch-wide HOLD before handing us a write.
    """
    match, before, after = (operation[k] for k in ("match", "expect", "set"))
    if set(match) != {"sku", "site"} or set(before) != {"qty"} or set(after) != {"qty"}:
        raise ValueError("Expected only sku/site and qty")
    oid = operation["operationId"]
    if not all(isinstance(x, str) and x.strip() for x in
               (oid, match["sku"], match["site"], before["qty"], after["qty"])):
        raise ValueError("Use nonempty CSV strings")
    payload = json.dumps([match, before, after], sort_keys=True)
    with db:
        inserted = db.execute("INSERT INTO receipts VALUES (?, ?) ON CONFLICT(op) DO NOTHING",
                              (oid, payload)).rowcount
        if not inserted:
            if db.execute("SELECT payload FROM receipts WHERE op=?", (oid,)).fetchone() != (payload,):
                raise ValueError("Operation ID reused with different data")
            return "already committed"
        updated = db.execute("UPDATE stock SET qty=? WHERE sku=? AND site=? AND qty=?",
                             (after["qty"], match["sku"], match["site"], before["qty"]))
        if updated.rowcount != 1:
            raise ValueError("Target missing or changed. Refresh before replanning.")
    return "committed"


if __name__ == "__main__":
    conn = sqlite3.connect(":memory:", isolation_level="IMMEDIATE")
    conn.executescript("""
        CREATE TABLE receipts (op TEXT PRIMARY KEY, payload TEXT NOT NULL);
        CREATE TABLE stock (sku TEXT, site TEXT, qty TEXT NOT NULL, PRIMARY KEY(sku,site));
        INSERT INTO stock VALUES ('001','US','10');
    """)
    change = {"operationId": "example-1", "match": {"sku": "001", "site": "US"},
              "expect": {"qty": "10"}, "set": {"qty": "11"}}
    assert write_once(conn, change) == "committed"
    assert write_once(conn, change) == "already committed"
    for invalid in [dict(change, operationId="stale"), dict(change, set={"qty": "8"})]:
        try:
            write_once(conn, invalid)
        except ValueError:
            continue
        raise AssertionError("Unsafe update accepted")
    assert conn.execute("SELECT qty FROM stock").fetchall() == [("11",)]
    assert conn.execute("SELECT count(*) FROM receipts").fetchone()[0] == 1
    print("PASS: one commit, duplicate suppressed, stale write and ID misuse rejected.")