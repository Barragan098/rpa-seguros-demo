from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PolicyRecord:
    policy_number: str
    customer_alias: str
    product: str
    renewal_due: str


@dataclass(frozen=True)
class QuoteLookup:
    found: bool
    status: str
    new_policy_number: str
    negotiation: str
    note: str


@dataclass(frozen=True)
class CancellationLookup:
    is_cancelled: bool
    status: str


@dataclass(frozen=True)
class ProcessedPolicy:
    policy_number: str
    customer_alias: str
    product: str
    status: str
    source: str
    new_policy_number: str
    notes: str
