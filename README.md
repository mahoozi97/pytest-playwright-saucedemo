# pytest-playwright-saucedemo

Automated end-to-end (E2E) UI tests for the [SauceDemo](https://www.saucedemo.com/) e-commerce demo application using **Python**, **Pytest**, and **Playwright**.

---

## Progress

### ✅ Exercise 1: Authentication (Login — Data-Driven & POM)

- **Scope:** Tested login scenarios (successful login and expected error states) using `LoginPage` and external test data with `pytest.mark.parametrize`.
- **Deliverables:** `LoginPage` class, external test data file, and assertions verifying either home page navigation or expected error messages.

### ✅ Exercise 2: Inventory, Sorting & Cart

- **Scope:** Tested adding and removing items from the cart (verifying button state transitions and cart badge counter updates) and exercising product sorting options (`Name Z-A`, `Price low to high`) via `InventoryPage`.
- **Deliverables:** `InventoryPage` class and end-to-end inventory interaction tests.
