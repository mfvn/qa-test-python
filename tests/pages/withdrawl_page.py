from playwright.sync_api import Page, Locator, expect


class WithdrawlPage:
    def __init__(self, page: Page):
        self.page = page
        self.amount_input: Locator = page.locator('input[ng-model="amount"]')
        self.withdraw_btn: Locator = page.get_by_role("button", name="Withdraw", exact=True).nth(0)
        self.message: Locator = page.locator(".error")

    def withdraw(self, amount: int):
        # Wait for the withdrawal form to be fully rendered before filling —
        # without this, the amount input resolves to the deposit input (still in the DOM
        # during AngularJS's digest cycle) and the withdrawal input stays empty
        expect(self.withdraw_btn).to_be_visible()
        self.amount_input.fill(str(amount))
        self.withdraw_btn.click()

    def get_message(self) -> str:
        return self.message.inner_text()
