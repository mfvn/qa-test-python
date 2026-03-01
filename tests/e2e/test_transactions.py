from playwright.sync_api import Page, expect

from tests.pages import CustomerPage, DepositPage, WithdrawlPage, TransactionsPage


class TestTransactions:
    def test_should_show_empty_transaction_list_on_a_fresh_session(self, page: Page, customer_logged_in):
        customer_page = CustomerPage(page)
        transactions_page = TransactionsPage(page)

        customer_page.transactions_btn.click()

        rows = transactions_page.rows()
        count = rows.count()
        assert count == 0

    def test_should_record_a_credit_entry_after_deposit(self, page: Page, customer_logged_in):
        customer_page = CustomerPage(page)
        deposit_page = DepositPage(page)
        transactions_page = TransactionsPage(page)

        customer_page.deposit_btn.click()
        deposit_page.deposit(250)
        expect(deposit_page.success_message).to_have_text("Deposit Successful")

        customer_page.transactions_btn.click()

        # Wait for AngularJS to render the transaction row
        rows = transactions_page.rows()
        expect(rows.last).to_contain_text("250")

        count = rows.count()
        assert count > 0
        expect(rows.last).to_contain_text("Credit")

    def test_should_record_a_debit_entry_after_withdrawal(self, page: Page, customer_logged_in):
        customer_page = CustomerPage(page)
        deposit_page = DepositPage(page)
        withdrawl_page = WithdrawlPage(page)
        transactions_page = TransactionsPage(page)

        customer_page.deposit_btn.click()
        deposit_page.deposit(500)
        expect(deposit_page.success_message).to_have_text("Deposit Successful")

        customer_page.withdrawl_btn.click()
        withdrawl_page.withdraw(150)
        expect(withdrawl_page.message).to_have_text("Transaction successful")

        customer_page.transactions_btn.click()

        rows = transactions_page.rows()
        expect(rows.last).to_contain_text("150")

        count = rows.count()
        assert count > 0
        expect(rows.last).to_contain_text("Debit")

    def test_should_return_to_account_view_when_back_is_clicked(self, page: Page, customer_logged_in):
        customer_page = CustomerPage(page)
        transactions_page = TransactionsPage(page)

        customer_page.transactions_btn.click()
        transactions_page.back_btn.click()

        expect(customer_page.deposit_btn).to_be_visible()
        expect(customer_page.withdrawl_btn).to_be_visible()

    def test_reset_button_should_keep_all_transactions_visible(self, page: Page, customer_logged_in):
        customer_page = CustomerPage(page)
        deposit_page = DepositPage(page)
        transactions_page = TransactionsPage(page)

        # Make a deposit so there is at least one transaction to show
        customer_page.deposit_btn.click()
        deposit_page.deposit(100)
        expect(deposit_page.success_message).to_have_text("Deposit Successful")

        customer_page.transactions_btn.click()

        # Wait for the row to appear
        rows = transactions_page.rows()
        expect(rows.first).to_be_visible()
        count_before = rows.count()
        assert count_before > 0

        # Reset should not remove entries — it clears the date filter only
        transactions_page.reset_btn.click()
        count_after = rows.count()
        assert count_after > 0
