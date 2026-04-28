"""
Prompt 02 — Strong rewrite of the weak login assertion.

The weak version only asserted:
    expect(page.locator("body")).to_be_visible()

That would "pass" for any page on the internet, because every HTML
document has a visible <body>. It proves nothing about login.

This file shows three strong, independent assertions that together
prove the login actually worked.
"""

from playwright.sync_api import Page, expect


def test_valid_credentials_redirect_to_secure_area(page: Page):
    # Arrange
    page.goto("https://the-internet.herokuapp.com/login")

    # Act
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    # Assert — three angles, each proves something different

    # Tier 5 (behavior): navigation actually happened to the secure area
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")

    # Tier 4 (content): the server confirmed success with a flash message
    expect(page.locator("#flash")).to_contain_text(
        "You logged into a secure area!"
    )

    # Tier 3 (presence): an authenticated-only element rendered
    expect(page.get_by_role("link", name="Logout")).to_be_visible()
