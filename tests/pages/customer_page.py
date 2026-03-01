from playwright.sync_api import Page, Locator


class CustomerPage:
    def __init__(self, page: Page):
        self.page = page
        self.customer_select: Locator = page.locator("#userSelect")
        self.login_btn: Locator = page.get_by_role("button", name="Login")
        self.logout_btn: Locator = page.get_by_role("button", name="Logout")
        self.welcome_message: Locator = page.locator(".fontBig")

        self.transactions_btn: Locator = page.get_by_role("button", name="Transactions")
        self.deposit_btn: Locator = page.get_by_role("button", name="Deposit")
        self.withdrawl_btn: Locator = page.get_by_role("button", name="Withdrawl")
        self.balance_label: Locator = page.locator(".center strong:nth-child(2)")
        self.account_select: Locator = page.locator("#accountSelect")

    def select_customer(self, name: str):
        self.customer_select.select_option(label=name)

    def login(self):
        self.login_btn.click()

    def logout(self):
        self.logout_btn.click()

    def get_balance(self) -> str:
        return self.balance_label.inner_text()
