import pytest
from playwright.sync_api import Page, expect


def pytest_configure(config):
    expect.set_options(timeout=5_000)


@pytest.fixture(autouse=True)
def configure_page(page: Page):
    page.set_default_timeout(30_000)
    page.set_default_navigation_timeout(30_000)


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
    }
