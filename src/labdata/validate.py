"""Local validation for the retail lab data. No Spark or Azure required."""
from __future__ import annotations
import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED = ("order_id", "customer_id", "order_ts", "amount", "status")
ALLOWED_STATUS = {"PLACED", "SHIPPED", "CANCELLED"}

def load_orders(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames or ()) != REQUIRED:
            raise ValueError(f"Wrong columns: {reader.fieldnames!r}")
        return list(reader)

def validate_orders(orders: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    for line, row in enumerate(orders, start=2):
        if not row["order_id"] or not row["customer_id"]:
            errors.append(f"line {line}: missing order/customer id")
        if row["status"] not in ALLOWED_STATUS:
            errors.append(f"line {line}: invalid status")
        try:
            if Decimal(row["amount"]) < 0:
                errors.append(f"line {line}: negative amount")
        except InvalidOperation:
            errors.append(f"line {line}: invalid amount")
        try:
            datetime.fromisoformat(row["order_ts"])
        except ValueError:
            errors.append(f"line {line}: invalid date")
    return errors

def deduplicate_for_merge(orders: list[dict[str,str]]) -> list[dict[str,str]]:
    """Keep the last occurrence for each business key (order_id).

    This demonstrates input deduplication only, NOT an event-sourcing / CDC policy.
    With real CDC, I would require source commit sequence or update timestamp.
    """
    by_id = {row["order_id"]: row for row in orders}
    return list(by_id.values())

def apply_upserts(existing: list[dict[str,str]], incoming: list[dict[str,str]]) -> list[dict[str,str]]:
    """Pure-Python analogue of the MERGE used in the Databricks lab."""
    target = {row["order_id"]: row for row in existing}
    for row in deduplicate_for_merge(incoming):
        target[row["order_id"]] = row
    return sorted(target.values(), key=lambda r: r["order_id"])
