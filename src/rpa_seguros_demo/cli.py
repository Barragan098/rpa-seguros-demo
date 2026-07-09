from __future__ import annotations

import argparse
from pathlib import Path

from rpa_seguros_demo.config import DemoConfig
from rpa_seguros_demo.runner import DemoRpaRunner


def main() -> int:
    defaults = DemoConfig.default()
    parser = argparse.ArgumentParser(description="RPA demo seguro para portfolio.")
    parser.add_argument("--input", default=str(defaults.input_csv), help="CSV sintetico de entrada.")
    parser.add_argument("--output", default=str(defaults.output_csv), help="CSV de resultado.")
    parser.add_argument("--limit", type=int, help="Quantidade maxima de linhas para processar.")
    parser.add_argument("--dry-run", action="store_true", help="Executa sem gravar arquivo de resultado.")
    parser.add_argument("--show-browser", action="store_true", help="Mostra o Chromium durante a automacao.")
    parser.add_argument("--slow-mo", type=int, default=0, help="Atraso em ms entre acoes do Playwright.")
    args = parser.parse_args()

    config = DemoConfig(
        input_csv=Path(args.input),
        output_csv=Path(args.output),
        quotes_portal=defaults.quotes_portal,
        cancellations_portal=defaults.cancellations_portal,
        headless=not args.show_browser,
        slow_mo_ms=args.slow_mo,
    )
    DemoRpaRunner(config, dry_run=args.dry_run, limit=args.limit).run()
    return 0
