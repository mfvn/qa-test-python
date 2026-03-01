from playwright.sync_api import Page, expect

from tests.pages import LoginPage, CustomerPage, BankManagerPage


class TestCustomerLogin:
    def test_should_not_login_without_selecting_a_customer(self, page: Page):
        login_page = LoginPage(page)

        login_page.goto()
        login_page.login_as_customer()

        expect(page.locator("#userSelect")).to_be_visible()
        # Login button is only added to the DOM after a customer is selected —
        # with no customer selected it should not be present in the page
        expect(page.get_by_role("button", name="Login", exact=True)).not_to_be_visible()

    def test_customer_should_not_be_able_to_access_bank_manager_panel(self, page: Page):
        login_page = LoginPage(page)
        customer_page = CustomerPage(page)

        login_page.goto()
        login_page.login_as_customer()
        customer_page.select_customer("Harry Potter")
        customer_page.login()
        expect(customer_page.welcome_message).to_contain_text("Harry Potter")

        page.goto("#/manager")

        expect(page.get_by_role("button", name="Add Customer")).not_to_be_visible()
        expect(page.get_by_role("button", name="Open Account")).not_to_be_visible()
        expect(page.get_by_role("button", name="Customers")).not_to_be_visible()

    def test_login_successfully(self, page: Page):
        login_page = LoginPage(page)
        customer_page = CustomerPage(page)

        login_page.goto()
        login_page.login_as_customer()
        customer_page.select_customer("Harry Potter")
        customer_page.login()

        expect(customer_page.welcome_message).to_contain_text("Harry Potter")

        customer_page.logout()
        expect(customer_page.customer_select).to_be_visible()

    def test_display_account_buttons_after_login(self, page: Page):
        login_page = LoginPage(page)
        customer_page = CustomerPage(page)

        login_page.goto()
        login_page.login_as_customer()
        customer_page.select_customer("Hermoine Granger")
        customer_page.login()

        expect(customer_page.transactions_btn).to_be_visible()
        expect(customer_page.deposit_btn).to_be_visible()
        expect(customer_page.withdrawl_btn).to_be_visible()

    def test_customer_with_no_accounts_sees_a_prompt(self, page: Page):
        login_page = LoginPage(page)
        bank_manager_page = BankManagerPage(page)
        customer_page = CustomerPage(page)

        login_page.goto()
        login_page.login_as_bank_manager()

        captured = {}
        def handle_dialog(dialog):
            captured["message"] = dialog.message
            dialog.accept()

        page.on("dialog", handle_dialog)
        bank_manager_page.add_customer("NoAccount", "User", "N00000")
        page.remove_listener("dialog", handle_dialog)

        assert "Customer added successfully" in captured["message"]

        bank_manager_page.home_btn.click()
        login_page.login_as_customer()
        customer_page.select_customer("NoAccount User")
        customer_page.login()

        expect(customer_page.welcome_message).to_contain_text("NoAccount")
        expect(page.get_by_text("Please open an account with us.")).to_be_visible()
        expect(customer_page.account_select).not_to_be_visible()
        expect(customer_page.transactions_btn).not_to_be_visible()
        expect(customer_page.deposit_btn).not_to_be_visible()
        expect(customer_page.withdrawl_btn).not_to_be_visible()

    def test_bank_manager_should_not_be_able_to_access_customer_account_page(self, page: Page):
        login_page = LoginPage(page)

        login_page.goto()
        login_page.login_as_bank_manager()

        page.goto("#/account")

        expect(page.locator(".fontBig")).not_to_be_visible()
        expect(page.get_by_role("button", name="Transactions")).not_to_be_visible()
        expect(page.get_by_role("button", name="Deposit")).not_to_be_visible()
