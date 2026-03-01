from playwright.sync_api import Page, expect

from tests.pages import CustomerPage, DepositPage


class TestDeposit:
    def test_deposit_money_successfully(self, page: Page, customer_logged_in):
        customer_page = CustomerPage(page)
        deposit_page = DepositPage(page)

        initial_balance = int(customer_page.get_balance())

        customer_page.deposit_btn.click()
        deposit_page.deposit(500)

        expect(deposit_page.success_message).to_have_text("Deposit Successful")
        expect(customer_page.balance_label).to_have_text(str(initial_balance + 500))

    def test_should_not_deposit_with_zero_amount(self, page: Page, customer_logged_in):
        customer_page = CustomerPage(page)
        deposit_page = DepositPage(page)

        initial_balance = int(customer_page.get_balance())

        customer_page.deposit_btn.click()
        deposit_page.deposit(0)

        # Depositing 0 should not be treated as a successful transaction
        expect(deposit_page.success_message).not_to_have_text("Deposit Successful")
        # Balance should remain unchanged
        expect(customer_page.balance_label).to_have_text(str(initial_balance))

    def test_should_not_deposit_without_entering_an_amount(self, page: Page, customer_logged_in):
        customer_page = CustomerPage(page)
        deposit_page = DepositPage(page)

        initial_balance = int(customer_page.get_balance())

        customer_page.deposit_btn.click()
        # Submit without filling in any amount
        deposit_page.deposit_btn.click()

        # Should not show a success message
        expect(deposit_page.success_message).not_to_have_text("Deposit Successful")
        # Balance should remain unchanged
        expect(customer_page.balance_label).to_have_text(str(initial_balance))
