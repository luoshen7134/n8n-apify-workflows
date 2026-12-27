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
        for names in (("sku", "variant sku"), ("price", "variant price"),
                      ("inventory quantity", "variant inventory qty", "quantity")):
            indexes = [i for i, h in enumerate(header) if h in names]
            if len(indexes) != 1:
                raise ValueError("Expected exactly one column for " + "/".join(names))
            cols.append(indexes[0])
        for row in reader:
            if not row:
                continue
            if len(row) != len(header):
                raise ValueError(f"Wrong field count at line {reader.line_num}")
            sku, price, qty = [row[i].strip() for i in cols]
            rows[sku].append((reader.line_num, price, qty))
    return rows


def compare(old, new):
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
                if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", price):
                    flags.append(f"{name} line {line}: check price")
                if not re.fullmatch(r"[0-9]+", qty):
                    flags.append(f"{name} line {line}: check quantity")
        if not flags:
            for i, field in enumerate(("price", "quantity"), 1):
                if Decimal(a[0][i]) != Decimal(b[0][i]):
                    flags.append(field + " changed")
        if flags:
            yield dict(sku=sku, flags=flags, reference=a, incoming=b)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python preflight.py reference.csv incoming.csv")
    try:
        issues = list(compare(load(sys.argv[1]), load(sys.argv[2])))
    except (ValueError, csv.Error, OSError) as error:
        sys.exit(str(error))
    print(json.dumps(dict(flagged_keys=len(issues), review=issues), indent=2))
