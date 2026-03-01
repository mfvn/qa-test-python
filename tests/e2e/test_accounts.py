from playwright.sync_api import Page, expect

from tests.pages import LoginPage, CustomerPage, DepositPage, WithdrawlPage, BankManagerPage


class TestAccountManagement:
    def test_customer_can_view_their_account_information(self, page: Page):
        login_page = LoginPage(page)
        customer_page = CustomerPage(page)

        login_page.goto()
        login_page.login_as_customer()
        customer_page.select_customer("Harry Potter")
        customer_page.login()

        expect(customer_page.welcome_message).to_contain_text("Harry Potter")
        expect(customer_page.account_select).to_be_visible()

        options = customer_page.account_select.locator("option")
        count = options.count()
        assert count > 0

    def test_customer_with_multiple_accounts_can_switch_between_them(self, page: Page):
        login_page = LoginPage(page)
        bank_manager_page = BankManagerPage(page)
        customer_page = CustomerPage(page)

        login_page.goto()
        login_page.login_as_bank_manager()
        page.once("dialog", lambda dialog: dialog.accept())
        bank_manager_page.open_account("Harry Potter", "Pound")

        bank_manager_page.home_btn.click()
        login_page.login_as_customer()
        customer_page.select_customer("Harry Potter")
        customer_page.login()
        expect(customer_page.welcome_message).to_contain_text("Harry Potter")
        expect(customer_page.account_select).to_be_visible()

        options = customer_page.account_select.locator("option")
        count = options.count()
        assert count > 1

        customer_page.account_select.select_option(index=0)
        balance1 = customer_page.get_balance()
        assert balance1 != ""

        customer_page.account_select.select_option(index=1)
        balance2 = customer_page.get_balance()
        assert balance2 != ""

    def test_deposit_to_one_account_does_not_affect_another_account_balance(self, page: Page):
        login_page = LoginPage(page)
        bank_manager_page = BankManagerPage(page)
        customer_page = CustomerPage(page)
        deposit_page = DepositPage(page)

        login_page.goto()
        login_page.login_as_bank_manager()
        page.once("dialog", lambda dialog: dialog.accept())
        bank_manager_page.open_account("Harry Potter", "Pound")

        bank_manager_page.home_btn.click()
        login_page.login_as_customer()
        customer_page.select_customer("Harry Potter")
        customer_page.login()
        expect(customer_page.welcome_message).to_contain_text("Harry Potter")
        expect(customer_page.account_select).to_be_visible()

        options = customer_page.account_select.locator("option")
        count = options.count()
        assert count > 1

        customer_page.account_select.select_option(index=1)
        account2_balance_before = customer_page.get_balance()

        customer_page.account_select.select_option(index=0)
        customer_page.deposit_btn.click()
        deposit_page.deposit(300)
        expect(deposit_page.success_message).to_have_text("Deposit Successful")

        customer_page.account_select.select_option(index=1)
        account2_balance_after = customer_page.get_balance()
        assert account2_balance_after == account2_balance_before

    def test_full_deposit_and_withdrawal_cycle_reflects_correct_final_balance(self, page: Page):
        login_page = LoginPage(page)
        customer_page = CustomerPage(page)
        deposit_page = DepositPage(page)
        withdrawl_page = WithdrawlPage(page)

        login_page.goto()
        login_page.login_as_customer()
        customer_page.select_customer("Harry Potter")
        customer_page.login()
        expect(customer_page.welcome_message).to_contain_text("Harry Potter")

        initial_balance = int(customer_page.get_balance())

        customer_page.deposit_btn.click()
        deposit_page.deposit(400)
        expect(deposit_page.success_message).to_have_text("Deposit Successful")
        expect(customer_page.balance_label).to_have_text(str(initial_balance + 400))

        customer_page.withdrawl_btn.click()
        withdrawl_page.withdraw(150)
        expect(withdrawl_page.message).to_have_text("Transaction successful")

        expect(customer_page.balance_label).to_have_text(str(initial_balance + 250))
