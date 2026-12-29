import re
from playwright.sync_api import expect
from conftest import add_product, fill_signup, parse_money


def test_01_valid_signup_greets_first_name(app):
    """R8: After sign-up the message says 'Welcome, <first name>.'"""
    fill_signup(app)
    app.get_by_role("button", name=re.compile(r"create account", re.I)).click()
    expect(app.locator("body")).to_contain_text("Welcome, Asha.")


def test_02_invalid_email_without_at_rejected(app):
    """R2 / TC-07: Email without @ is rejected."""
    fill_signup(app, email="https://example.com")
    app.get_by_role("button", name=re.compile(r"create account", re.I)).click()
    expect(app.locator("body")).not_to_contain_text("Welcome,")


def test_03_password_rules_reject_6_chars_no_number(app):
    """R3 / TC-11 (Bug B1): Password 'qwerty' (<8 chars, no number) is rejected."""
    fill_signup(app, password="qwerty", confirm_password="qwerty")
    app.get_by_role("button", name=re.compile(r"create account", re.I)).click()
    expect(app.locator("body")).not_to_contain_text("Welcome,")


def test_04_add_to_cart_raises_quantity_and_subtotal(app):
    """R10 & R13 / TC-05: Adding P1 (₹180) twice gives qty 2 and subtotal ₹360."""
    add_product(app, "P1", times=2)
    qty = app.locator('[data-testid="qty-input"], input[type="number"]').first
    assert int(qty.input_value()) == 2
    subtotal = parse_money(app.locator('[data-testid="subtotal"], .subtotal').first.inner_text())
    assert subtotal == 360.0


def test_05_blank_quantity_rejected_on_place_order(app):
    """R11 / TC-31 (Bug B5): Blank quantity must be rejected, never produce NaN."""
    add_product(app, "P1", times=1)
    qty = app.locator('[data-testid="qty-input"], input[type="number"]').first
    qty.fill("")
    app.get_by_role("button", name=re.compile(r"place order", re.I)).click()
    subtotal_text = app.locator('[data-testid="subtotal"], .subtotal').first.inner_text()
    assert "NaN" not in subtotal_text


def test_06_lowercase_student10_discount_applied(app):
    """R14 / TC-36 (Bug B8): STUDENT10 is case-insensitive and gives 10% off subtotal."""
    add_product(app, "P1", times=1)  # ₹180
    add_product(app, "P2", times=1)  # ₹1,299 -> subtotal ₹1,479
    app.get_by_placeholder(re.compile(r"discount|coupon|promo", re.I)).fill("student10")
    app.get_by_role("button", name=re.compile(r"apply", re.I)).click()
    discount = parse_money(app.locator('[data-testid="discount"], .discount').first.inner_text())
    assert abs(discount) == 147.9


def test_07_delivery_free_at_500_or_more_after_discount(app):
    """R15 / TC-39 (Bug B10): 3x P1 = ₹540; -10% (₹54) = ₹486 (< ₹500 -> ₹49 delivery).
    4x P1 = ₹720; -10% (₹72) = ₹648 (>= ₹500 -> ₹0 delivery)."""
    add_product(app, "P1", times=4)
    app.get_by_placeholder(re.compile(r"discount|coupon|promo", re.I)).fill("STUDENT10")
    app.get_by_role("button", name=re.compile(r"apply", re.I)).click()
    delivery = parse_money(app.locator('[data-testid="delivery"], .delivery').first.inner_text())
    assert delivery == 0.0


def test_08_final_total_matches_subtotal_discount_and_delivery(app):
    """R15 & R16: Net >= ₹500 gives free delivery and total = subtotal - discount + delivery."""
    add_product(app, "P1", times=1)  # ₹180
    add_product(app, "P2", times=1)  # ₹1,299 -> subtotal ₹1,479
    app.get_by_placeholder(re.compile(r"discount|coupon|promo", re.I)).fill("STUDENT10")
    app.get_by_role("button", name=re.compile(r"apply", re.I)).click()
    total = parse_money(app.locator('[data-testid="total"], .total').first.inner_text())
    assert total == 1331.1
