# Playwright SauceDemo Automation Framework

A UI test automation framework for the SauceDemo e-commerce application, built with **Python, Playwright, and pytest**, following the **Page Object Model (POM)** design pattern.

## Project Overview

The framework covers the following end-to-end scenarios:

- Valid and invalid login
- Product selection
- Adding products to the cart
- Cart validation
- Checkout information
- Checkout navigation
- Order confirmation

## Tech Stack

| Technology | Version |
|---|---|
| Python | 3.12.10 |
| Playwright | 1.60.0 |
| pytest | 9.0.3 |
| pytest-playwright | 0.8.0 |
| Allure Report | 3.34.1 |
| allure-pytest | 2.16.2 |

## Project Structure

```text
playwright-saucedemo-tests/
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_login_negative.py
│   ├── test_add_to_cart.py
│   ├── test_checkout_information.py
│   ├── test_checkout_navigation.py
│   └── test_order_confirmation.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Allure Report CLI 3.34.1

### 1. Clone the repository

```bash
git clone <repository-url>
cd playwright-saucedemo-tests
```

### 2. Create and activate a virtual environment

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Install Playwright Chromium

```bash
python -m playwright install chromium
```

### 5. Install Allure Report CLI

```bash
npm install -g allure
```

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

## Allure Reporting

The project uses the Allure pytest adapter to generate test results and Allure Report CLI to create an interactive HTML report.

### 1. Run tests and generate Allure results

```bash
python -m pytest -v --alluredir=allure-results
```

### 2. Generate the HTML report

```bash
allure generate ./allure-results
```

### 3. Open the report

```bash
allure open ./allure-report
```

The generated report provides an overview of test execution, including passed and failed tests.

## Test Results

The current test suite contains **6 automated UI tests** covering the main SauceDemo user flows