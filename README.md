# pytest-playwright-saucedemo

Automated end-to-end (E2E) UI tests for the [SauceDemo](https://www.saucedemo.com/) e-commerce demo application using **Python**, **Pytest**, and **Playwright**.

---

## Progress

### ✅ Exercise 1: Authentication (Login — Data-Driven & POM)

- **Scope:** Tested login scenarios (successful login and expected error states) using `LoginPage` and external test data with `pytest.mark.parametrize`.
- **Deliverables:** `LoginPage` class, external test data file, and assertions verifying either home page navigation or expected error messages.

### ✅ Exercise 2: Inventory, Cart & Sorting

- **Scope:** Refactored `InventoryPage` to use dynamic item indexing (`nth(index)`), scoped button locators inside each item card, and per-instance `cart_item_count` tracking across add/remove actions (including verifying the cart badge hides when the count returns to `0`). Added separate sorting flows for product names (Z to A) and prices (low to high) with assertions placed in the test functions.
- **Deliverables:** Refactored `InventoryPage` class and test suite covering cart actions (`test_add_remove_items`), name sorting (`test_sort_name_z_to_a`), and price sorting (`test_sort_price_low_to_high`).
