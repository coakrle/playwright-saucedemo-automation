# Playwright SauceDemo Automation Framework

This is a UI test automation framework built with **Python, Playwright and pytest** using the **Page Object Model (POM)** design pattern.

---

## 🧪 Project Overview

This project automates end-to-end testing of the SauceDemo e-commerce application.

It covers:

- Login (valid & invalid)
- Product selection
- Add to cart functionality
- Cart validation
- Checkout process
- Order completion verification

---

## 🛠️ Tech Stack

- Python 3.12
- Playwright
- pytest
- Page Object Model (POM)

---

## 📁 Project Structure

```text
pages/
    login_page.py
    inventory_page.py
    cart_page.py
    checkout_page.py

tests/
    test_login.py
    test_login_negative.py
    test_add_to_cart.py
    test_checkout_information.py
    test_complete_checkout.py
    test_order_confirmation.py
```


---

## 🚀 How to Run Tests

### 1. Activate virtual environment
```bash
.\venv\Scripts\Activate.ps1
```