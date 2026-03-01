from typing import Literal
from playwright.sync_api import Page, Locator, expect


class BankManagerPage:
    def __init__(self, page: Page):
        self.page = page
        self.add_customer_btn: Locator = page.get_by_role("button", name="Add Customer")
        self.open_account_btn: Locator = page.get_by_role("button", name="Open Account")
        self.customers_btn: Locator = page.get_by_role("button", name="Customers")
        self.home_btn: Locator = page.get_by_role("button", name="Home")

        # Add Customer form
        self.first_name_input: Locator = page.locator('input[ng-model="fName"]')
        self.last_name_input: Locator = page.locator('input[ng-model="lName"]')
        self.post_code_input: Locator = page.locator('input[ng-model="postCd"]')
        self.add_customer_submit_btn: Locator = page.get_by_role("button", name="Add Customer").nth(1)

        # Open Account form
        self.customer_select: Locator = page.locator("#userSelect")
        self.currency_select: Locator = page.locator("#currency")
        self.process_btn: Locator = page.get_by_role("button", name="Process")

        # Customers table
        self.customers_table: Locator = page.locator("table")
        self.search_input: Locator = page.locator('input[ng-model="searchCustomer"]')

    def add_customer(self, first_name: str, last_name: str, post_code: str):
        self.add_customer_btn.click()
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.post_code_input.fill(post_code)
        self.add_customer_submit_btn.click()

    def open_account(self, customer_name: str, currency: Literal["Dollar", "Pound", "Rupee"]):
        self.open_account_btn.click()
        self.customer_select.select_option(label=customer_name)
        self.currency_select.select_option(label=currency)
        self.process_btn.click()

    def search_customer(self, search_text: str):
        self.customers_btn.click()
        self.search_input.fill(search_text)

    def delete_customer(self, name: str):
        row = self.page.locator("tr", has_text=name)
        row.get_by_role("button", name="Delete").click()

    def validate_customer(self, first_name: str, last_name: str, post_code: str):
        self.search_customer(first_name)
        rows = self.page.locator("tbody tr")
        expect(rows).to_have_count(1)
        expect(rows.first).to_contain_text(first_name)
        expect(rows.first).to_contain_text(last_name)
        expect(rows.first).to_contain_text(post_code)
