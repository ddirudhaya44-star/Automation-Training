# Task 01 - The Search Flow
# Open a public site, find the search input, fill it with "laptop",
# press Enter or click the search button, assert the URL or title changed.

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # ---------------------------------------------------------------
    # NAVIGATION - go to a public e-commerce demo site
    # ---------------------------------------------------------------
    page.goto("https://www.amazon.com")

    # ---------------------------------------------------------------
    # ASSERTION 1 - verify we are on the right page before searching
    # ---------------------------------------------------------------
    expect(page).to_have_title("Amazon.com. Spend less. Smile more.")

    # ---------------------------------------------------------------
    # LOCATOR: get_by_role("textbox") - Priority 1
    # Targets the search input by its accessibility role
    # ACTION: fill() - best choice for plain input fields
    # ---------------------------------------------------------------
    page.get_by_role("textbox", name="Search Amazon").fill("laptop")

    # ---------------------------------------------------------------
    # ACTION: press Enter to trigger the search
    # Alternative: click the search button using get_by_role("button")
    # ---------------------------------------------------------------
    page.get_by_role("textbox", name="Search Amazon").press("Enter")

    # ---------------------------------------------------------------
    # ASSERTION 2 - verify the URL changed after search
    # Proves the search actually ran and navigated to results page
    # ---------------------------------------------------------------
    expect(page).to_have_url("https://www.amazon.com/s?k=laptop")

    # ---------------------------------------------------------------
    # SCREENSHOT - capture the search results as proof
    # ---------------------------------------------------------------
    page.screenshot(path="task_01_search_results.png")

    browser.close()
