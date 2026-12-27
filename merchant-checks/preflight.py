"""Local CSV preflight. Python 3.9+. Prints JSON only. No uploads or writes."""
import csv
import json
import re
import sys
from decimal import Decimal
from collections import defaultdict


def load(path):
    rows = defaultdict(list)
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = [h.strip().lower() for h in next(reader, [])]
        cols = []
        for names in (("sku", "variant sku"), ("price", "variant price", "价格", "售价"),
                      ("inventory quantity", "variant inventory qty", "quantity", "qty", "stock", "inventory", "stock quantity", "库存", "库存数量")):
            indexes = [i for i, h in enumerate(header) if h in names]
            if len(indexes) > 1 or (not cols and not indexes):
                raise ValueError("Expected exactly one column for " + "/".join(names))
            cols.append(indexes[0] if indexes else None)
        if cols[1:] == [None, None]:
            raise ValueError("Include Price or Quantity alongside SKU")
        for row in reader:
            if not row:
                continue
            if len(row) != len(header):
                raise ValueError(f"Wrong field count at line {reader.line_num}")
            sku, price, qty = [row[i].strip() if i is not None else None for i in cols]
            rows[sku].append((reader.line_num, price, qty))
    if not rows:
        raise ValueError("No records")
    return rows


def common(old, new):
    fields = [i for i in (1, 2) if all(next(iter(table.values()))[0][i] is not None for table in (old, new))]
    if not fields:
        raise ValueError("No common price or quantity field")
    return fields


def compare(old, new):
    fields = common(old, new)
    for sku in sorted(old.keys() | new.keys()):
        a, b = old.get(sku, []), new.get(sku, [])
        flags = []
        if not sku:
            flags.append("blank SKU")
        for name, group in (("reference", a), ("incoming", b)):
            if not group:
                flags.append("missing in " + name)
            if len(group) > 1:
                flags.append("duplicate in " + name)
            for line, price, qty in group:
                if 1 in fields and not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", price):
                    flags.append(f"{name} line {line}: check price")
                if 2 in fields and not re.fullmatch(r"[0-9]+", qty):
                    flags.append(f"{name} line {line}: check quantity")
        if not flags:
            for i, field in enumerate(("price", "quantity"), 1):
                if i in fields and Decimal(a[0][i]) != Decimal(b[0][i]):
                    flags.append(field + " changed")
        if flags:
            yield dict(sku=sku, flags=flags, reference=a, incoming=b)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python preflight.py reference.csv incoming.csv")
    try:
        old, new = map(load, sys.argv[1:])
        issues = list(compare(old, new))
    except (ValueError, csv.Error, OSError) as error:
        sys.exit(str(error))
    print(json.dumps(dict(compared=[("sku", "price", "quantity")[i] for i in common(old, new)], flagged_keys=len(issues), review=issues), indent=2))
