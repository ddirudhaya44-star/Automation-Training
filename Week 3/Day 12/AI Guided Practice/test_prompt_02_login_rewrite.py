"""
Prompt 02 — Rewriting a sleepy test using Playwright's built-in waiting.

The "before" version (kept here in a comment for reference) used
page.wait_for_timeout(5000) before every action — five fixed sleeps
totaling ~25 seconds of dead waiting, plus a one-shot string assertion
on page.content() that has zero retry.

The "after" version below is the rewrite:
  - No fixed sleeps anywhere — every wait is tied to a real condition
  - goto/fill/click rely on Playwright's auto-wait
  - expect(...) replaces the brittle final assertions and polls until true
  - Locators upgraded to semantic role/label queries

Result: ~25 seconds of dead sleep gone, runtime drops to ~1-2 seconds,
and the test is *more* robust because every wait is condition-based.

----------------------------------------------------------------------
The original sleepy version (do NOT do this):

    def test_login_flow_sleepy(page: Page):
        page.goto("https://the-internet.herokuapp.com/login")
        page.wait_for_timeout(5000)                       # "wait for page"

        page.locator("#username").fill("tomsmith")
        page.wait_for_timeout(5000)                       # "wait for field"

        page.locator("#password").fill("SuperSecretPassword!")
        page.wait_for_timeout(5000)                       # "wait for field"

        page.locator("button[type=submit]").click()
        page.wait_for_timeout(5000)                       # "wait for redirect"

        assert "secure" in page.url                       # one-shot, no retry
        assert "You logged into a secure area!" in page.content()
----------------------------------------------------------------------
"""

from playwright.sync_api import Page, expect


def test_login_flow_clean(page: Page):
    # Arrange
    page.goto("https://the-internet.herokuapp.com/login")

    # Act — fill() and click() auto-wait for the element to be ready
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    # Assert — expect() polls until each condition is true or timeout

    # Behavior: the redirect actually happened
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")

    # Content: the server confirmed success
    expect(page.locator("#flash")).to_contain_text(
        "You logged into a secure area!"
    )

    # Presence: an authenticated-only element rendered
    expect(page.get_by_role("link", name="Logout")).to_be_visible()
