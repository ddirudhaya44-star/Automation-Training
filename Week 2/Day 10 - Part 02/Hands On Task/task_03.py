# Task 03 - Hover and Click
# Find a site with a hover-triggered dropdown menu.
# Hover the parent, click a child menu item, assert the URL changed.

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # ---------------------------------------------------------------
    # NAVIGATION - go to a site with a hover dropdown menu
    # ---------------------------------------------------------------
    page.goto("https://the-internet.herokuapp.com/hovers")

    # ---------------------------------------------------------------
    # ASSERTION 1 - verify we are on the right page
    # ---------------------------------------------------------------
    expect(page).to_have_title("The Internet")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_text() - Priority 3
    # ACTION: hover() - triggers the dropdown menu to appear
    # The child items are hidden until you hover the parent
    # ---------------------------------------------------------------
    page.get_by_text("Menu").hover()

    # ---------------------------------------------------------------
    # LOCATOR: get_by_role() - Priority 1
    # ACTION: click() - clicks the child menu item after hover revealed it
    # ---------------------------------------------------------------
    page.get_by_role("link", name="About").click()

    # ---------------------------------------------------------------
    # ASSERTION 2 - verify the URL changed after clicking the menu item
    # Proves the hover and click actually worked
    # ---------------------------------------------------------------
    expect(page).to_have_url("https://the-internet.herokuapp.com/about")

    # ---------------------------------------------------------------
    # SCREENSHOT - capture the result as proof
    # ---------------------------------------------------------------
    page.screenshot(path="task_03_hover_click.png")

    browser.close()
