from playwright.sync_api import Page, Locator


class DepositPage:
    def __init__(self, page: Page):
        self.page = page
        self.amount_input: Locator = page.locator('input[ng-model="amount"]')
        self.deposit_btn: Locator = page.get_by_role("button", name="Deposit", exact=True).nth(1)
        self.success_message: Locator = page.locator(".error")

    def deposit(self, amount: int):
        self.amount_input.fill(str(amount))
        self.deposit_btn.click()

    def get_success_message(self) -> str:
        return self.success_message.inner_text()
