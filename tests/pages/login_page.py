from playwright.sync_api import Page, Locator


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.customer_login_btn: Locator = page.get_by_role("button", name="Customer Login")
        self.bank_manager_login_btn: Locator = page.get_by_role("button", name="Bank Manager Login")

    def goto(self):
        self.page.goto("#/login")
        # Handle cookie consent if present
        consent_btn = self.page.get_by_role("button", name="Consent")
        if consent_btn.count() > 0:
            consent_btn.click()

    def login_as_customer(self):
        self.customer_login_btn.click()

    def login_as_bank_manager(self):
        self.bank_manager_login_btn.click()
