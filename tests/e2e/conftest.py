import pytest
from playwright.sync_api import Page, expect

from tests.pages import LoginPage, CustomerPage, DepositPage


@pytest.fixture
def customer_logged_in(page: Page):
    """Logs in as Harry Potter — equivalent to beforeEach in deposit/transactions specs."""
    login_page = LoginPage(page)
    customer_page = CustomerPage(page)
    login_page.goto()
    login_page.login_as_customer()
    customer_page.select_customer("Harry Potter")
    customer_page.login()
    expect(customer_page.welcome_message).to_contain_text("Harry Potter")


@pytest.fixture
def bank_manager_logged_in(page: Page):
    """Logs in as bank manager — equivalent to beforeEach in bank-manager spec."""
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login_as_bank_manager()


@pytest.fixture
def customer_with_funds(page: Page, customer_logged_in):
    """Logs in as Harry Potter and deposits 1000 — equivalent to beforeEach in withdrawl spec."""
    customer_page = CustomerPage(page)
    deposit_page = DepositPage(page)
    customer_page.deposit_btn.click()
    deposit_page.deposit(1000)
    expect(deposit_page.success_message).to_have_text("Deposit Successful")
