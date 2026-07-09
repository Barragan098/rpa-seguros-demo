from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class DemoConfig:
    input_csv: Path
    output_csv: Path
    quotes_portal: Path
    cancellations_portal: Path
    headless: bool = True
    slow_mo_ms: int = 0

    @classmethod
    def default(cls) -> "DemoConfig":
        return cls(
            input_csv=PROJECT_ROOT / "data" / "policies_demo.csv",
            output_csv=PROJECT_ROOT / "data" / "results_demo.csv",
            quotes_portal=PROJECT_ROOT / "demo_portal" / "quotes.html",
            cancellations_portal=PROJECT_ROOT / "demo_portal" / "cancellations.html",
        )
