from pathlib import Path

from playwright.sync_api import Page, expect

from typing import TYPE_CHECKING
# Imported only for static type checking to prevent circular import errors at runtime
if TYPE_CHECKING:
    from pages.InventoryPage import InventoryPage


class CheckoutCompletePage:
    def __init__(self, page: Page):
        self.page = page
        self.complete_icon = page.locator('[data-test="pony-express"]')
        self.complete_header = page.locator('[data-test="complete-header"]')
        self.complete_text = page.locator('[data-test="complete-text"]')
        self.generate_pdf_button = page.locator('[data-test="generate-pdf-order"]')
        self.back_to_home_button = page.locator('[data-test="back-to-products"]')

    def is_page_elements_visible(self):
        expect(self.complete_icon).to_be_visible()
        expect(self.complete_header).to_be_visible()
        expect(self.complete_text).to_be_visible()
        expect(self.generate_pdf_button).to_be_visible()
        expect(self.back_to_home_button).to_be_visible()

    def download_order_pdf(self, target_dir: str = "./test-results/downloads") -> Path:
        expect(self.generate_pdf_button).to_be_visible()
        Path(target_dir).mkdir(parents=True, exist_ok=True)

        with self.page.expect_download() as download_info:
            self.generate_pdf_button.click()

        download = download_info.value
        saved_path = Path(target_dir) / download.suggested_filename
        download.save_as(saved_path)
        return saved_path

    def click_back_to_home_button(self) -> "InventoryPage":
        from pages.InventoryPage import InventoryPage

        expect(self.back_to_home_button).to_be_visible()
        self.back_to_home_button.click()
        return InventoryPage(self.page)
