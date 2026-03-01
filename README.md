# GlobalSQA Banking Project - Playwright Tests (Python)

E2E tests for the [GlobalSQA Angular Banking Project](https://www.globalsqa.com/angularJs-protractor/BankingProject/#/login).

## Prerequisites

- Python (version defined in `.python-version`)
- pip

## Installation

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Install Playwright browsers:

```bash
playwright install chromium --with-deps
```

## Running Tests

```bash
pytest                          # Run all tests
pytest --headed                 # Run tests with browser visible
pytest --ui                     # Run tests in interactive UI mode
pytest -s                       # Show print output
```

Run a specific test file:

```bash
pytest tests/e2e/test_customer_login.py
```

Run tests by name pattern:

```bash
pytest -k "deposit"
```

## Project Structure

```
├── .github/
│   └── workflows/
│       └── tests.yml               # CI pipeline (runs on push)
├── tests/
│   ├── pages/                      # Page Object Models
│   │   ├── login_page.py
│   │   ├── customer_page.py
│   │   ├── deposit_page.py
│   │   ├── withdrawl_page.py
│   │   ├── bank_manager_page.py
│   │   ├── transactions_page.py
│   │   └── __init__.py
│   └── e2e/                        # Test specs
│       ├── conftest.py             # Shared fixtures (beforeEach equivalent)
│       ├── test_customer_login.py
│       ├── test_deposit.py
│       ├── test_withdrawl.py
│       ├── test_bank_manager.py
│       ├── test_accounts.py
│       └── test_transactions.py
├── conftest.py                     # Playwright configuration (timeouts, viewport)
├── pyproject.toml                  # pytest configuration (base URL, reporters)
├── requirements.txt
└── .python-version
```

## Test Coverage

### How scenarios were chosen

The test scenarios were defined by exploring the app as a real user would. The app has two entry points visible on the login screen: **Customer Login** and **Bank Manager Login**, which guided the initial split of test concerns.

**Customer Login** — Clicking the button reveals a dropdown to select a customer. The Login button only appears after a selection is made (removed from the DOM entirely when nothing is selected, not just hidden). Once logged in, the account panel shows account information, a balance, and buttons for Transactions, Deposit, and Withdrawal. These UI elements — and the messages the app displays on success or failure — drove the scenarios:

- Attempting to log in without selecting a customer to confirm the button is absent
- Verifying a customer lands on their own account panel with the correct welcome message
- Verifying the Deposit, Withdrawal, and Transactions buttons are present after login
- Checking that a customer with no accounts sees the "Please open an account with us." prompt the app shows and that no account controls appear
- Confirming a customer cannot navigate to the Bank Manager panel, and vice versa

**Bank Manager** — The panel has three tabs: Add Customer, Open Account, and Customers. Each tab revealed a distinct workflow:

- Adding a customer via the form and verifying the app's "Customer added successfully" dialog message, then confirming the customer appears in the table
- Opening an account for an existing customer, capturing the account number from the app's "Account created successfully" dialog, and verifying it shows up in the customer's account selector
- Searching the customer list to verify filtering works correctly
- Deleting a customer and confirming they disappear from both the table and the Customer Login dropdown

**Accounts & Transactions** — The account panel tracks balance changes and maintains a transaction history. Scenarios cover depositing to and withdrawing from an account, verifying the balance updates match the amounts entered, confirming that depositing into one account does not affect another, and checking that the transaction table records each operation with the correct type and amount.

### Known failures

Several tests fail due to bugs in the application itself — these are not test issues:

| Test | Reason |
|---|---|
| `test_withdraw_money_successfully` | The withdrawal message element is never populated by the app |
| `test_should_fail_withdrawal_with_insufficient_funds` | Same — the error message element stays empty |
| `test_full_deposit_and_withdrawal_cycle_reflects_correct_final_balance` | Withdrawal step fails mid-cycle due to the same bug |
| `test_should_record_a_credit_entry_after_deposit` | Transaction history is not recorded by the app |
| `test_should_record_a_debit_entry_after_withdrawal` | Withdrawal broken; no transaction recorded |
| `test_reset_button_should_keep_all_transactions_visible` | No transactions exist to display |

## CI

Tests run automatically on every push using GitHub Actions. Reports and traces are uploaded as artifacts on every run.
