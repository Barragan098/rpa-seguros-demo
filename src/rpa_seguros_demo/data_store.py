from __future__ import annotations

import csv
from pathlib import Path

from rpa_seguros_demo.models import PolicyRecord, ProcessedPolicy


INPUT_COLUMNS = {"policy_number", "customer_alias", "product", "renewal_due"}
OUTPUT_COLUMNS = [
    "policy_number",
    "customer_alias",
    "product",
    "status",
    "source",
    "new_policy_number",
    "notes",
]


def read_policies(path: Path) -> list[PolicyRecord]:
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        missing = INPUT_COLUMNS.difference(reader.fieldnames or [])
        if missing:
            missing_text = ", ".join(sorted(missing))
            raise ValueError(f"CSV de entrada sem colunas obrigatorias: {missing_text}")

        policies = []
        for row in reader:
            policy_number = (row.get("policy_number") or "").strip().upper()
            if not policy_number:
                continue
            policies.append(
                PolicyRecord(
                    policy_number=policy_number,
                    customer_alias=(row.get("customer_alias") or "").strip(),
                    product=(row.get("product") or "").strip(),
                    renewal_due=(row.get("renewal_due") or "").strip(),
                )
            )
        return policies


def write_results(path: Path, rows: list[ProcessedPolicy]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "policy_number": row.policy_number,
                    "customer_alias": row.customer_alias,
                    "product": row.product,
                    "status": row.status,
                    "source": row.source,
                    "new_policy_number": row.new_policy_number,
                    "notes": row.notes,
                }
            )
