#!/usr/bin/env python3
"""Audit the released CSV and correction arithmetic without training any model."""

import argparse
from collections import Counter
import csv
from datetime import date
from decimal import Decimal
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIELDS = [
    "transaction_id", "sender", "receiver", "amount", "commodity",
    "invoice_match", "shipment_match", "tbml_flag", "sanctions_flag",
    "flow_consistency", "chain_stress", "timestamp",
]
BINARY = ["invoice_match", "shipment_match", "tbml_flag", "sanctions_flag"]


def percentage(part, whole):
    return str((Decimal(part) * 100 / Decimal(whole)).quantize(Decimal("0.000001")))


def audit(path):
    payload = path.read_bytes()
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"Unexpected CSV columns: {reader.fieldnames!r}")
        rows = list(reader)
    if not rows:
        raise ValueError("The dataset is empty")
    for line, row in enumerate(rows, start=2):
        if any(value is None or value == "" for value in row.values()):
            raise ValueError(f"Missing value on CSV line {line}")
        if any(row[name] not in {"0", "1"} for name in BINARY):
            raise ValueError(f"Non-binary flag on CSV line {line}")
        amount = Decimal(row["amount"])
        if not amount.is_finite() or amount <= 0:
            raise ValueError(f"Invalid amount on CSV line {line}")
        for name in ("flow_consistency", "chain_stress"):
            value = Decimal(row[name])
            if not value.is_finite() or not Decimal(0) <= value <= Decimal(1):
                raise ValueError(f"Invalid {name} on CSV line {line}")
        date.fromisoformat(row["timestamp"])
    ids = {row["transaction_id"] for row in rows}
    if len(ids) != len(rows):
        raise ValueError("Duplicate transaction IDs")
    entities = {row[name] for row in rows for name in ("sender", "receiver")}
    commodities = Counter(row["commodity"] for row in rows)
    positive_flags = {name: sum(row[name] == "1" for row in rows) for name in BINARY}
    return {
        "dataset": path.name,
        "sha256": hashlib.sha256(payload).hexdigest(),
        "columns": FIELDS,
        "transaction_rows": len(rows),
        "unique_transaction_ids": len(ids),
        "distinct_entities": len(entities),
        "commodity_counts": dict(sorted(commodities.items())),
        "commodity_categories": len(commodities),
        "date_min_inclusive": min(row["timestamp"] for row in rows),
        "date_max_inclusive": max(row["timestamp"] for row in rows),
        "positive_flags": positive_flags,
        "tbml_row_prevalence_percent": percentage(positive_flags["tbml_flag"], len(rows)),
        "sanctions_row_prevalence_percent": percentage(positive_flags["sanctions_flag"], len(rows)),
        "both_risk_flags": sum(row["tbml_flag"] == row["sanctions_flag"] == "1" for row in rows),
        "self_loop_rows": sum(row["sender"] == row["receiver"] for row in rows),
        "integrity_checks": "schema, nonempty values, unique IDs, ISO dates, binary flags, positive finite amounts, scores within [0, 1]",
        "scope": "Describes the released file; does not validate its generation, labels or any predictive model.",
        "historical_pr_auc_arithmetic_only": {
            "status": "Inputs are unverified values from the withdrawn table; arithmetic is not a performance result.",
            "difference": str(Decimal("0.88") - Decimal("0.75")),
            "percentage_points": str((Decimal("0.88") - Decimal("0.75")) * 100),
            "relative_percent_vs_0_75": str(((Decimal("0.88") / Decimal("0.75") - 1) * 100).quantize(Decimal("0.000001"))),
            "relative_percent_vs_0_69": str(((Decimal("0.88") / Decimal("0.69") - 1) * 100).quantize(Decimal("0.000001"))),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=ROOT / "execution_chain_dataset.csv")
    parser.add_argument("--check-report", type=Path, help="Fail if the supplied JSON report differs from a fresh audit")
    parser.add_argument("--output", type=Path, help="Write the audit JSON to this path instead of stdout")
    args = parser.parse_args()
    report = audit(args.dataset)
    if args.check_report:
        recorded = json.loads(args.check_report.read_text(encoding="utf-8"))
        if report != recorded:
            raise SystemExit("Audit differs from the recorded report; inspect the data or report before publication.")
        print("PASS: the dataset and correction arithmetic match the recorded audit.")
    serialized = json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
    elif not args.check_report:
        print(serialized, end="")


if __name__ == "__main__":
    main()
