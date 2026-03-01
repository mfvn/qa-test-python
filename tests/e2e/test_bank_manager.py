import re

from playwright.sync_api import Page, expect

from tests.pages import LoginPage, BankManagerPage


class TestBankManagerFunctionality:
    def test_should_add_a_new_customer(self, page: Page, bank_manager_logged_in):
        bank_manager_page = BankManagerPage(page)

        captured = {}
        def handle_dialog(dialog):
            captured["message"] = dialog.message
            dialog.accept()

        page.on("dialog", handle_dialog)
        bank_manager_page.add_customer("John", "Doe", "E12345")
        page.remove_listener("dialog", handle_dialog)

        assert "Customer added successfully" in captured["message"]

        bank_manager_page.search_customer("John")
        rows = page.locator("tbody tr")
        expect(rows).to_have_count(1)
        expect(rows.first).to_contain_text("John")
        expect(rows.first).to_contain_text("Doe")
        expect(rows.first).to_contain_text("E12345")

    def test_should_open_account_for_existing_customer(self, page: Page, bank_manager_logged_in):
        bank_manager_page = BankManagerPage(page)

        account_number = ""
        def handle_dialog(dialog):
            nonlocal account_number
            message = dialog.message
            assert "Account created successfully" in message
            match = re.search(r"(\d+)", message)
            assert match is not None
            account_number = match.group(1)
            dialog.accept()

        page.on("dialog", handle_dialog)
        bank_manager_page.open_account("Harry Potter", "Dollar")
        page.remove_listener("dialog", handle_dialog)

        bank_manager_page.home_btn.click()
        page.get_by_role("button", name="Customer Login").click()
        page.locator("#userSelect").select_option(label="Harry Potter")
        page.get_by_role("button", name="Login").click()

        expect(page.locator(".fontBig")).to_be_visible()
        expect(page.locator("#accountSelect")).to_contain_text(account_number)

    def test_should_search_for_customers(self, page: Page, bank_manager_logged_in):
        bank_manager_page = BankManagerPage(page)

        bank_manager_page.search_customer("Harry")

        rows = page.locator("tbody tr")
        expect(rows).to_have_count(1)
        expect(rows.first).to_contain_text("Harry")

    def test_should_delete_a_customer(self, page: Page, bank_manager_logged_in):
        bank_manager_page = BankManagerPage(page)

        page.once("dialog", lambda dialog: dialog.accept())
        bank_manager_page.add_customer("Test", "User", "T12345")

        bank_manager_page.search_customer("Test")
        bank_manager_page.delete_customer("Test")

        bank_manager_page.search_customer("Test")
        rows = page.locator("tbody tr")
        expect(rows).to_have_count(0)

    def test_should_show_no_results_when_searching_for_nonexistent_customer(self, page: Page, bank_manager_logged_in):
        bank_manager_page = BankManagerPage(page)

        bank_manager_page.search_customer("NonExistentCustomer99999")

        rows = page.locator("tbody tr")
        count = rows.count()
        assert count == 0

    def test_deleted_customer_should_not_appear_in_customer_login_dropdown(self, page: Page, bank_manager_logged_in):
        login_page = LoginPage(page)
        bank_manager_page = BankManagerPage(page)

        captured = {}
        def handle_dialog(dialog):
            captured["message"] = dialog.message
            dialog.accept()

        page.on("dialog", handle_dialog)
        bank_manager_page.add_customer("Temp", "DeleteTest", "X99999")
        page.remove_listener("dialog", handle_dialog)

        assert "Customer added successfully" in captured["message"]

        bank_manager_page.home_btn.click()
        login_page.login_as_customer()
        customer_select = page.locator("#userSelect")
        expect(customer_select).to_contain_text("Temp DeleteTest")

        page.goto("#/login")
        login_page.login_as_bank_manager()
        bank_manager_page.search_customer("Temp")
        bank_manager_page.delete_customer("Temp")

        bank_manager_page.home_btn.click()
        login_page.login_as_customer()
        expect(customer_select).not_to_contain_text("Temp DeleteTest")
