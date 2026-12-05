# pytest-playwright-saucedemo

Automated end-to-end (E2E) UI tests for the [SauceDemo](https://www.saucedemo.com/) e-commerce demo application using **Python**, **Pytest**, and **Playwright**.

---

## Progress

### Exercise 1: Authentication (Login — Data-Driven & POM)

- **Scope:** Tested login scenarios (successful login and expected error states) using `LoginPage` and external test data with `pytest.mark.parametrize`.
- **Deliverables:** `LoginPage` class, external test data file, and assertions verifying either home page navigation or expected error messages.

### Exercise 2: Inventory, Cart & Sorting

- **Scope:** Refactored `InventoryPage` to use dynamic item indexing (`nth(index)`), scoped button locators inside each item card, and per-instance `cart_item_count` tracking across add/remove actions (including verifying the cart badge hides when the count returns to `0`). Added sorting flows for product names (Z to A) and prices (low to high) with assertions placed in the test functions.
- **Deliverables:** Refactored `InventoryPage` class and test suite covering cart actions (`test_add_remove_items`), name sorting (`test_sort_name_z_to_a`), and price sorting (`test_sort_price_low_to_high`).

### Exercise 3: Cart Data Consistency & Checkout Transition (Sprint 3)

- **Inventory & Cart Data Extraction**: Updated `InventoryPage.add_item(index)` and `CartPage.item_data(index)` to return `{"name": ..., "price": ...}` normalized with `.strip()`.
- **Cross-Page Verification in Tests**: Verified exact item data consistency between `InventoryPage` and `CartPage` inside `test_cart_page` (`assert added_item == cart_item`).
- **Cart Actions & Checkout Flow**: Validated `Checkout` and `Continue Shopping` buttons, removed a cart item by index (`remove_item(1)`), and triggered navigation via `go_to_checkout()`.

## Exercise 4: End-to-End Checkout Flow & Order Confirmation

This exercise completes the purchase journey from checkout information entry through order summary verification, order completion, and invoice PDF download verification using the Page Object Model (POM) and Playwright.

### Page Objects & Test Files

- **`CheckoutInfoPage`** (`pages/CheckoutInfoPage.py`): Handles customer information inputs (`First Name`, `Last Name`, `Postal Code`), error validation messages, and navigation via `Continue` or `Cancel`.
- **`CheckoutOverviewPage`** (`pages/CheckoutOverviewPage.py`): Validates overview item details against the cart, extracts and verifies financial totals (`Item total`, `Tax`, and `Total`), and handles `Finish` or `Cancel`.
- **`CheckoutCompletePage`** (`pages/CheckoutCompletePage.py`): Verifies order confirmation elements, triggers and validates the generated order PDF download using `page.expect_download()`, and navigates back to the inventory page.
- **`test_checkout_page.py`** (`tests/test_checkout_page.py`): Contains parameterized checkout info tests (`test_checkout_info`), overview financial/item checks (`test_overview`), and the full end-to-end purchase flow (`test_complete`).

### Key Engineering Highlights

- **Data-Driven Validation (`test_checkout_info`)**: Uses `@pytest.mark.parametrize` with `./test_data/checkoutInfo.csv` to verify valid submissions and required-field error states.
- **End-to-End Data Integrity (`test_overview` & `test_complete`)**: Verifies item names and prices across Inventory, Cart, and Overview stages, along with subtotal, tax, and total calculations.
- **Real Download Verification**: Captures browser download events via `page.expect_download()`, saves the generated PDF to disk, and asserts file existence and non-zero file size.
- **Circular Import Prevention**: Uses `TYPE_CHECKING` for static return-type annotations alongside deferred local imports inside navigation methods where needed.

### Multi-User End-to-End Checkout Validation (`test_complete_across_users.py`)

To validate the robustness and data integrity of the complete purchase journey across different user personas, a dedicated parameterized test suite (`tests/test_complete_across_users.py`) executes the full E2E checkout flow (`Inventory` → `Cart` → `Checkout Info` → `Overview` → `Complete` → `PDF Download`) for each SauceDemo user account:

| Username                      | Outcome    | Observed Defect / Behavior                                                                                                                                                        |
| :---------------------------- | :--------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`standard_user`**           | **Passed** | Completes the entire checkout journey smoothly with full item, price, tax, total, and PDF download verification.                                                                  |
| **`performance_glitch_user`** | **Passed** | Completes the full flow despite intentional UI/network delays, confirming resilient auto-waiting locators.                                                                        |
| **`problem_user`**            | **Failed** | Breaks during checkout flow due to broken UI interactions (e.g., last name input overwriting first name / missing required field validation and broken item/button behaviors).    |
| **`error_user`**              | **Failed** | Encounters application errors during item addition, form submission, or order completion (`Finish` button failing to complete the order).                                         |
| **`visual_user`**             | **Failed** | Fails cross-stage data integrity assertion (`added_item1 == cart_item1`): displays a mismatched item price on the Inventory page (`$19.64`) compared to the Cart page (`$29.99`). |

### Exercise 5: Logout & Session Termination

- **Scope:** Added `InventoryPage.logout()` and `test_logout_restricts_direct_inventory_access` (`standard_user`) to verify logging out returns to `LoginPage`, navigating directly to `/inventory.html` afterward is blocked, and `login_page.error_message` is visible, in addition to ending `test_complete` with `InventoryPage.logout()` and the post-logout `/inventory.html` access check.
- **Deliverables:** `InventoryPage.logout()` method, `test_logout_restricts_direct_inventory_access` test case, and post-logout route access verification in `test_complete`.
