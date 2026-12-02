# SauceDemo UI Automation Framework

## Project Overview

This project automates the SauceDemo web application using Python, Behave (BDD), and Playwright.

The framework follows the Page Object Model (POM) design pattern and covers login, product selection, shopping cart validation, checkout, product sorting, and logout scenarios.

## Technologies Used

- Python
- Behave (BDD)
- Playwright
- Page Object Model (POM)
- HTML Test Reporting

## Test Scenarios Covered

1. Login with valid credentials.
2. Login with invalid password.
3. Login with a locked-out user.
4. Add a single product to the cart.
5. Add multiple products and verify cart details.
6. Complete checkout with multiple products.
7. Sort products by price from low to high.
8. Logout from the application.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/SusmitaRauta/saucedemo-automation.git
   cd saucedemo-automation
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install behave playwright behave-html-formatter
   ```

4. Install the Playwright browser:

   ```bash
   playwright install chromium
   ```

## Running Tests

Run all scenarios:

```bash
behave
```

Run only smoke tests:

```bash
behave --tags=@smoke
```

## HTML Test Report

Generate the HTML report:

```bash
behave -f behave_html_formatter:HTMLFormatter -o reports/report.html
```

Open the report on Linux:

```bash
xdg-open reports/report.html
```

The report is generated at `reports/report.html`.

Failure screenshots are saved in `reports/screenshots/` when a scenario fails.

## Design Decisions

- **BDD:** Behave feature files describe test scenarios in a readable Given-When-Then format.
- **Page Object Model:** Page locators and actions are maintained separately from step definitions, making the code easier to maintain.
- **Playwright:** Used for browser automation, element interaction, and UI validation.
- **Tags:** Scenarios are grouped using `@smoke`, `@regression`, `@login`, and `@checkout` tags to support selective test execution.
- **Failure screenshots:** Screenshots are captured when a scenario fails to help with debugging.

## Why Behave and Playwright?

Behave was selected to write test scenarios in a readable BDD format using Given-When-Then steps.

Playwright was selected for browser automation because it provides reliable browser interaction, locator handling, and automatic waiting for elements.

Combining both tools provides readable test scenarios and maintainable browser automation.
