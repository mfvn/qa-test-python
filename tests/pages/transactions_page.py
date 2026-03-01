from playwright.sync_api import Page, Locator


class TransactionsPage:
    def __init__(self, page: Page):
        self.page = page
        self.reset_btn: Locator = page.get_by_role("button", name="Reset")
        self.back_btn: Locator = page.get_by_role("button", name="Back")

    def rows(self) -> Locator:
        return self.page.locator("tbody tr")
