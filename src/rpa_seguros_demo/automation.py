from __future__ import annotations

from pathlib import Path

from rpa_seguros_demo.config import DemoConfig
from rpa_seguros_demo.models import CancellationLookup, QuoteLookup


class DemoPortalAutomation:
    def __init__(self, config: DemoConfig) -> None:
        self.config = config
        self._playwright = None
        self.browser = None
        self.page = None

    def __enter__(self) -> "DemoPortalAutomation":
        try:
            from playwright.sync_api import sync_playwright
        except ModuleNotFoundError as error:
            raise RuntimeError(
                "Playwright nao esta instalado. Rode: pip install -r requirements.txt"
            ) from error

        self._playwright = sync_playwright().start()
        self.browser = self._playwright.chromium.launch(
            headless=self.config.headless,
            slow_mo=self.config.slow_mo_ms,
        )
        self.page = self.browser.new_page(viewport={"width": 1280, "height": 720})
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        if self.page:
            self.page.close()
        if self.browser:
            self.browser.close()
        if self._playwright:
            self._playwright.stop()

    def search_quote(self, policy_number: str) -> QuoteLookup:
        page = self._require_page()
        page.goto(_file_url(self.config.quotes_portal))
        page.locator("#policy-input").fill(policy_number)
        page.locator("#search-button").click()

        if page.locator("#not-found").is_visible():
            return QuoteLookup(
                found=False,
                status="NAO LOCALIZADA",
                new_policy_number="",
                negotiation="",
                note="Nenhum registro localizado no portal demo",
            )

        page.locator("#result").wait_for(state="visible")
        return QuoteLookup(
            found=True,
            status=_clean(page.locator("#quote-status").inner_text()),
            new_policy_number=_empty_dash(page.locator("#new-policy").inner_text()),
            negotiation=_clean(page.locator("#negotiation").inner_text()),
            note=_clean(page.locator("#quote-note").inner_text()),
        )

    def check_cancellation(self, policy_number: str) -> CancellationLookup:
        page = self._require_page()
        page.goto(_file_url(self.config.cancellations_portal))
        page.locator("#policy-input").fill(policy_number)
        page.locator("#search-button").click()
        page.locator("#status-box").wait_for(state="visible")

        status = _clean(page.locator("#cancellation-status").inner_text())
        return CancellationLookup(is_cancelled=status == "CANCELADA", status=status)

    def _require_page(self):
        if self.page is None:
            raise RuntimeError("Automacao nao inicializada.")
        return self.page


def _file_url(path: Path) -> str:
    return path.resolve().as_uri()


def _clean(value: str) -> str:
    return " ".join(value.strip().split())


def _empty_dash(value: str) -> str:
    cleaned = _clean(value)
    return "" if cleaned == "-" else cleaned
