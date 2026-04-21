# Prompt 05
# "Show me a Playwright script that fills a login form and verifies success.
# Point out every locator choice and every assertion."

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # ---------------------------------------------------------------
    # NAVIGATION
    # goto() waits for the page to load before moving to the next line
    # ---------------------------------------------------------------
    page.goto("https://the-internet.herokuapp.com/login")

    # ---------------------------------------------------------------
    # ASSERTION 1 - verify we are on the right page before doing anything
    # to_have_title() checks the browser tab title - not a navigation
    # ---------------------------------------------------------------
    expect(page).to_have_title("The Internet")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_label() - Priority 2
    # Used because the input has a visible <label> "Username"
    # ACTION: fill() - best choice for plain input fields, instant and clean
    # ---------------------------------------------------------------
    page.get_by_label("Username").fill("tomsmith")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_label() - Priority 2
    # Used because the input has a visible <label> "Password"
    # ACTION: fill() - same reasoning as above
    # ---------------------------------------------------------------
    page.get_by_label("Password").fill("SuperSecretPassword!")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_role() - Priority 1 (best choice)
    # Targets the button by its accessibility role and visible name
    # ACTION: click() - correct action for a button element
    # ---------------------------------------------------------------
    page.get_by_role("button", name="Login").click()

    # ---------------------------------------------------------------
    # ASSERTION 2 - verify the URL changed after login
    # Proves the login actually navigated to the secure page
    # ---------------------------------------------------------------
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")

    # ---------------------------------------------------------------
    # ASSERTION 3 - verify the success message is visible
    # to_be_visible() has built-in auto-waiting - no sleep() needed
    # Proves the page content confirms login success
    # ---------------------------------------------------------------
    expect(page.get_by_text("You logged into a secure area!")).to_be_visible()

    # ---------------------------------------------------------------
    # SCREENSHOT - capture the success state as proof
    # ---------------------------------------------------------------
    page.screenshot(path="login_success.png")

    browser.close()
