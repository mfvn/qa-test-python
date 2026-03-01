from playwright.sync_api import Page, expect

from tests.pages import CustomerPage, WithdrawlPage


class TestWithdrawl:
    def test_withdraw_money_successfully(self, page: Page, customer_with_funds):
        customer_page = CustomerPage(page)
        withdrawl_page = WithdrawlPage(page)

        initial_balance = int(customer_page.get_balance())

        customer_page.withdrawl_btn.click()
        withdrawl_page.withdraw(200)

        expect(withdrawl_page.message).to_have_text("Transaction successful")
        expect(customer_page.balance_label).to_have_text(str(initial_balance - 200))

    def test_should_fail_withdrawal_with_insufficient_funds(self, page: Page, customer_with_funds):
        customer_page = CustomerPage(page)
        withdrawl_page = WithdrawlPage(page)

        initial_balance = int(customer_page.get_balance())

        customer_page.withdrawl_btn.click()
        withdrawl_page.withdraw(999999)

        expect(withdrawl_page.message).to_have_text(
            "Transaction Failed. You can not withdraw amount more than the balance."
        )
        # Balance should remain unchanged after a failed withdrawal
        expect(customer_page.balance_label).to_have_text(str(initial_balance))

    def test_should_not_withdraw_zero_amount(self, page: Page, customer_with_funds):
        customer_page = CustomerPage(page)
        withdrawl_page = WithdrawlPage(page)

        initial_balance = int(customer_page.get_balance())

        customer_page.withdrawl_btn.click()
        withdrawl_page.withdraw(0)

        # Withdrawing 0 should not be treated as a successful transaction
        expect(withdrawl_page.message).not_to_have_text("Transaction successful")
        # Balance should remain unchanged
        expect(customer_page.balance_label).to_have_text(str(initial_balance))
