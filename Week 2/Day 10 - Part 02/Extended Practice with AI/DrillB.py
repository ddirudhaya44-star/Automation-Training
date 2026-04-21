# Drill B - Add the Missing Assertions
# AI generated a Playwright script with no assertions.
# Add one meaningful assertion after each action.

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # ---------------------------------------------------------------
    # ACTION: navigate to the login page
    # ASSERTION: verify we are on the right page before doing anything
    # ---------------------------------------------------------------
    page.goto("https://the-internet.herokuapp.com/login")
    expect(page).to_have_title("The Internet")                              # added

    # ---------------------------------------------------------------
    # ACTION: fill username
    # ASSERTION: verify the field has the correct value after filling
    # ---------------------------------------------------------------
    page.get_by_label("Username").fill("tomsmith")
    expect(page.get_by_label("Username")).to_have_value("tomsmith")         # added

    # ---------------------------------------------------------------
    # ACTION: fill password
    # ASSERTION: verify the field has the correct value after filling
    # ---------------------------------------------------------------
    page.get_by_label("Password").fill("SuperSecretPassword!")
    expect(page.get_by_label("Password")).to_have_value("SuperSecretPassword!")  # added

    # ---------------------------------------------------------------
    # ACTION: click the login button
    # ASSERTION: verify the URL changed to the secure page after login
    # ---------------------------------------------------------------
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")   # added

    # ---------------------------------------------------------------
    # ASSERTION: verify the success message is visible
    # A test without assertions proves nothing - always check the outcome
    # ---------------------------------------------------------------
    expect(page.get_by_text("You logged into a secure area!")).to_be_visible()  # added

    page.screenshot(path="drillB_with_assertions.png")

    browser.close()
