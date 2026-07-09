from __future__ import annotations

from rpa_seguros_demo.models import CancellationLookup, PolicyRecord, ProcessedPolicy, QuoteLookup


def normalize_status(value: str) -> str:
    return " ".join(value.strip().lower().split())


def build_decision(
    policy: PolicyRecord,
    quote: QuoteLookup,
    cancellation: CancellationLookup,
) -> ProcessedPolicy:
    if cancellation.is_cancelled:
        return ProcessedPolicy(
            policy_number=policy.policy_number,
            customer_alias=policy.customer_alias,
            product=policy.product,
            status="cancelled",
            source="cancellations_demo",
            new_policy_number="",
            notes="Cancelamento confirmado no portal demo",
        )

    normalized_quote_status = normalize_status(quote.status)
    if quote.found and normalized_quote_status == "renovada" and quote.new_policy_number:
        return ProcessedPolicy(
            policy_number=policy.policy_number,
            customer_alias=policy.customer_alias,
            product=policy.product,
            status="renewed",
            source="quotes_demo",
            new_policy_number=quote.new_policy_number,
            notes=quote.note,
        )

    if quote.found:
        return ProcessedPolicy(
            policy_number=policy.policy_number,
            customer_alias=policy.customer_alias,
            product=policy.product,
            status="manual_review",
            source="quotes_demo",
            new_policy_number=quote.new_policy_number,
            notes=quote.note or "Registro localizado, mas exige conferencia manual",
        )

    return ProcessedPolicy(
        policy_number=policy.policy_number,
        customer_alias=policy.customer_alias,
        product=policy.product,
        status="not_found",
        source="quotes_demo",
        new_policy_number="",
        notes="Nenhum registro localizado nos portais demo",
    )
