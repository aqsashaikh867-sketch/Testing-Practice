import os
import re
import pytest
from playwright.sync_api import Page

BASE_URL = os.getenv("BASE_URL", "http://localhost:3000").rstrip("/")

VALID_USER = {
    "name": "Asha Rao",
    "email": "asha.rao@example.com",
    "password": "Study2026",
    "confirm_password": "Study2026",
    "phone": "9876500001",
    "dob": "2004-05-17",
}

PRODUCTS = {
    "P1": ("Spiral notebooks", 180.0),
    "P2": ("Led desk Lamp", 1299.0),
    "P3": ("steel water bottle", 349.0),
    "P4": ("scientific calculator", 649.0),
}


def parse_money(text: str) -> float:
    cleaned = re.sub(r"[^0-9.\-]", "", text)
    return round(float(cleaned), 2)


def fill_signup(page: Page, **overrides):
    data = {**VALID_USER, "agree_terms": True, **overrides}
    page.get_by_label(re.compile(r"full name|name", re.I)).first.fill(data["name"])
    page.get_by_label(re.compile(r"email", re.I)).first.fill(data["email"])
    page.get_by_label(re.compile(r"^password", re.I)).first.fill(data["password"])

    confirm = page.get_by_label(re.compile(r"confirm password", re.I))
    if confirm.count() > 0:
        confirm.first.fill(data["confirm_password"])

    page.get_by_label(re.compile(r"mobile|phone", re.I)).first.fill(data["phone"])
    page.get_by_label(re.compile(r"date of birth|dob|birth", re.I)).first.fill(data["dob"])

    terms = page.get_by_role("checkbox", name=re.compile(r"terms|agree", re.I))
    if data["agree_terms"]:
        terms.check()
    else:
        terms.uncheck()


def add_product(page: Page, key: str, times: int = 1):
    name, _ = PRODUCTS[key]
    card = page.locator('[data-testid="product-card"], .product-card').filter(
        has_text=re.compile(name, re.I)
    ).first
    btn = card.get_by_role("button", name=re.compile(r"add to cart", re.I))
    for _ in range(times):
        btn.click()


@pytest.fixture
def app(page: Page):
    page.goto(BASE_URL, wait_until="domcontentloaded")
    return page
