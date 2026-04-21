# Drill A - Rewrite the Locators
# AI generated a script using raw CSS locators.
# Rewrite every locator to use get_by_role, get_by_label, or get_by_text where possible.

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://the-internet.herokuapp.com/login")

    # ---------------------------------------------------------------
    # BAD - AI generated with raw CSS locators
    # ---------------------------------------------------------------
    # page.locator('input#username').fill("tomsmith")
    # page.locator('input#password').fill("SuperSecretPassword!")
    # page.locator('button.radius').click()
    # page.locator('div.flash.success').is_visible()

    # ---------------------------------------------------------------
    # GOOD - Rewritten with semantic locators
    # ---------------------------------------------------------------

    # BAD: page.locator('input#username')
    # GOOD: get_by_label() - Priority 2, targets by visible label
    page.get_by_label("Username").fill("tomsmith")

    # BAD: page.locator('input#password')
    # GOOD: get_by_label() - Priority 2, targets by visible label
    page.get_by_label("Password").fill("SuperSecretPassword!")

    # BAD: page.locator('button.radius')
    # GOOD: get_by_role() - Priority 1, targets by accessibility role and name
    page.get_by_role("button", name="Login").click()

    # BAD: page.locator('div.flash.success')
    # GOOD: get_by_text() - Priority 3, targets by visible text
    expect(page.get_by_text("You logged into a secure area!")).to_be_visible()

    # ---------------------------------------------------------------
    # Rule: if AI uses CSS class or ID selectors,
    # always ask if a semantic locator is available first
    # ---------------------------------------------------------------

    browser.close()
