# Task 04 - Fill, Clear, Refill
# Find a search input, fill with "first value", clear it,
# fill with "second value", press Enter, assert the results changed.

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # ---------------------------------------------------------------
    # NAVIGATION - go to a site with a search input
    # ---------------------------------------------------------------
    page.goto("https://www.amazon.com")

    # ---------------------------------------------------------------
    # ASSERTION 1 - verify we are on the right page
    # ---------------------------------------------------------------
    expect(page).to_have_title("Amazon.com. Spend less. Smile more.")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_role("textbox") - Priority 1
    # ACTION: fill() with first value
    # ---------------------------------------------------------------
    page.get_by_role("textbox", name="Search Amazon").fill("phone")

    # ---------------------------------------------------------------
    # ACTION: fill("") - clears the field
    # There is no .clear() in Playwright - fill("") is the correct way
    # ---------------------------------------------------------------
    page.get_by_role("textbox", name="Search Amazon").fill("")

    # ---------------------------------------------------------------
    # ACTION: fill() with second value - after clearing
    # ---------------------------------------------------------------
    page.get_by_role("textbox", name="Search Amazon").fill("laptop")

    # ---------------------------------------------------------------
    # ACTION: press Enter to trigger the search
    # ---------------------------------------------------------------
    page.get_by_role("textbox", name="Search Amazon").press("Enter")

    # ---------------------------------------------------------------
    # ASSERTION 2 - verify the URL changed with the second search value
    # Proves the clear and refill worked correctly
    # ---------------------------------------------------------------
    expect(page).to_have_url("https://www.amazon.com/s?k=laptop")

    # ---------------------------------------------------------------
    # SCREENSHOT - capture the results as proof
    # ---------------------------------------------------------------
    page.screenshot(path="task_04_fill_clear_refill.png")

    browser.close()
