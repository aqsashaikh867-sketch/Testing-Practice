# StudyKart E2E Test Suite (Playwright + Python)

## Setup & Run
```bash
pip install pytest pytest-playwright
playwright install chromium
BASE_URL="http://localhost:3000" pytest -v --tb=short --tracing=retain-on-failure
```

## Automated Test Report

| Automated Test | Req / Case | Linked Bug | Expected Behavior | Tracker Status / Observed Defect |
| --- | --- | --- | --- | --- |
| `test_01_valid_signup_greets_first_name` | R8 | — | Shows `"Welcome, Asha."` | Pending live run |
| `test_02_invalid_email_without_at_rejected` | R2 / `TC-07` | — | Rejects `https://example.com` | Pending live run |
| `test_03_password_rules_reject_6_chars_no_number` | R3 / `TC-11` | `B1` (Minor, P1) | Rejects `qwerty` | **Open defect (`B1`):** Account created and welcome message displayed |
| `test_04_add_to_cart_raises_quantity_and_subtotal` | R10, R13 / `TC-05` | — | 2x `P1` (`₹180`) = qty `2`, subtotal `₹360` | Pending live run |
| `test_05_blank_quantity_rejected_on_place_order` | R11 / `TC-31` | `B5` (Critical, P1) | Rejects blank quantity | **Open defect (`B5`):** Blank quantity accepted; subtotal and totals show `NaN` |
| `test_06_lowercase_student10_discount_applied` | R14 / `TC-36` | `B8` (Major, P1) | `student10` applies 10% (`₹147.90` on `₹1,479`) | **Open defect (`B8`):** Shows `"This code is not valid."` |
| `test_07_delivery_free_at_500_or_more_after_discount` | R15 / `TC-39` | `B10` (Critical, P1) | Free delivery (`₹0`) when net after discount `>= ₹500` | **Open defect (`B10`):** `₹49` delivery applied above threshold |
| `test_08_final_total_matches_subtotal_discount_and_delivery` | R15, R16 | `B9` / `B13` | `₹1,479 - ₹147.90 = ₹1,331.10` (`₹0` delivery since net `>= ₹500`) | See tracker audit note below |

## Tracker Audit Notes (Check Against R15 & R16)
- **`B9` (`TC-38`):** In your test data (`Subtotal: 1479`, `Discount: -147.9`, net after discount `₹1,331.10`), the net amount is **above ₹500**, so under **R15** delivery actually *should* be `₹0` (not `₹49`). Re-run `B9` with a cart whose net after discount is below `₹500` (for example `3 × P1 = ₹540`, minus `10%` `₹54` = `₹486`).
- **`B10` (`TC-39`):** `3 × P1 = ₹540` minus `₹54` (`10%`) equals **`₹486` after discount**, which is *below* `₹500`—so under **R15** charging `₹49` delivery (total `₹535`) is actually valid behavior. Test free delivery with a post-discount amount `>= ₹500` (such as `4 × P1 = ₹720`, net `₹648`).
- **`B13` (`TC-42`):** **R16** says amounts show *"at most 2 decimal places"*, so `1` decimal place (like `147.9`) satisfies R16 unless trailing zeros are explicitly required.


===================================================== short test summary info ======================================================
FAILED test_studykart.py::test_01_valid_signup_greets_first_name[chromium] - playwright._impl._errors.TimeoutError: Locator.fill: Timeout 30000ms exceeded.
FAILED test_studykart.py::test_02_invalid_email_without_at_rejected[chromium] - playwright._impl._errors.TimeoutError: Locator.fill: Timeout 30000ms exceeded.
FAILED test_studykart.py::test_03_password_rules_reject_6_chars_no_number[chromium] - playwright._impl._errors.TimeoutError: Locator.fill: Timeout 30000ms exceeded.
FAILED test_studykart.py::test_04_add_to_cart_raises_quantity_and_subtotal[chromium] - playwright._impl._errors.TimeoutError: Locator.click: Timeout 30000ms exceeded.
FAILED test_studykart.py::test_05_blank_quantity_rejected_on_place_order[chromium] - playwright._impl._errors.TimeoutError: Locator.click: Timeout 30000ms exceeded.
FAILED test_studykart.py::test_06_lowercase_student10_discount_applied[chromium] - playwright._impl._errors.TimeoutError: Locator.click: Timeout 30000ms exceeded.
FAILED test_studykart.py::test_07_delivery_free_at_500_or_more_after_discount[chromium] - playwright._impl._errors.TimeoutError: Locator.click: Timeout 30000ms exceeded.
FAILED test_studykart.py::test_08_final_total_matches_subtotal_discount_and_delivery[chromium] - playwright._impl._errors.TimeoutError: Locator.click: Timeout 30000ms exceeded.
============================================= 8 failed, 1 warning in 292.65s (0:04:52) =============================================

