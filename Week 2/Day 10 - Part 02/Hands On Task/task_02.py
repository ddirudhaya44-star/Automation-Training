# Task 02 - Negative Login
# Navigate to a login form, fill with wrong credentials,
# click submit, assert the error message is visible, screenshot the error state.

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # ---------------------------------------------------------------
    # NAVIGATION - go to the login page
    # ---------------------------------------------------------------
    page.goto("https://the-internet.herokuapp.com/login")

    # ---------------------------------------------------------------
    # ASSERTION 1 - verify we are on the right page before doing anything
    # ---------------------------------------------------------------
    expect(page).to_have_title("The Internet")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_label() - Priority 2
    # ACTION: fill() with WRONG username - this is a negative test
    # ---------------------------------------------------------------
    page.get_by_label("Username").fill("wronguser")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_label() - Priority 2
    # ACTION: fill() with WRONG password - deliberately invalid
    # ---------------------------------------------------------------
    page.get_by_label("Password").fill("wrongpassword")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_role() - Priority 1
    # ACTION: click() the submit button
    # ---------------------------------------------------------------
    page.get_by_role("button", name="Login").click()

    # ---------------------------------------------------------------
    # ASSERTION 2 - verify the error message is visible
    # get_by_text() - Priority 3, perfect for visible error messages
    # to_be_visible() has built-in auto-waiting - no sleep() needed
    # This is what makes it a negative test - we expect failure
    # ---------------------------------------------------------------
    expect(page.get_by_text("Your username is invalid!")).to_be_visible()

    # ---------------------------------------------------------------
    # SCREENSHOT - capture the error state as proof
    # ---------------------------------------------------------------
    page.screenshot(path="task_02_negative_login.png")

    browser.close()
