from __future__ import annotations

from rpa_seguros_demo.automation import DemoPortalAutomation
from rpa_seguros_demo.config import DemoConfig
from rpa_seguros_demo.data_store import read_policies, write_results
from rpa_seguros_demo.models import ProcessedPolicy
from rpa_seguros_demo.rules import build_decision


class DemoRpaRunner:
    def __init__(self, config: DemoConfig, dry_run: bool = False, limit: int | None = None) -> None:
        self.config = config
        self.dry_run = dry_run
        self.limit = limit

    def run(self) -> list[ProcessedPolicy]:
        policies = read_policies(self.config.input_csv)
        if self.limit is not None:
            policies = policies[: self.limit]

        results: list[ProcessedPolicy] = []
        with DemoPortalAutomation(self.config) as portal:
            for policy in policies:
                cancellation = portal.check_cancellation(policy.policy_number)
                quote = portal.search_quote(policy.policy_number)
                result = build_decision(policy, quote, cancellation)
                results.append(result)
                print(
                    f"{policy.policy_number}: {result.status}"
                    f" | fonte={result.source}"
                    f" | nova={result.new_policy_number or '-'}"
                )

        if not self.dry_run:
            write_results(self.config.output_csv, results)
            print(f"\nResultado salvo em: {self.config.output_csv}")
        else:
            print("\nDry-run ativo: nenhum arquivo de resultado foi gravado.")

        return results
