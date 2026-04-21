# Prompt 03
# "Explain expect(page).to_have_title(...).
# Why are assertions essential at the end of every test?"

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")

    # ---------------------------------------------------------------
    # expect(page).to_have_title("Home")
    # Checks that the current page's browser tab title is "Home"
    # It does NOT navigate anywhere - it is a verification, not an action
    # Think of it like checking the name on a book cover
    # ---------------------------------------------------------------
    expect(page).to_have_title("Example Domain")

    # ---------------------------------------------------------------
    # expect(page).to_have_url("https://example.com/")
    # Checks that the current URL matches exactly
    # ---------------------------------------------------------------
    expect(page).to_have_url("https://example.com/")

    # ---------------------------------------------------------------
    # expect(element).to_be_visible()
    # Checks that a specific element is visible on the page
    # ---------------------------------------------------------------
    expect(page.get_by_role("heading", name="Example Domain")).to_be_visible()

    # ---------------------------------------------------------------
    # expect(element).to_have_value("sam@example.com")
    # Checks that an input field contains the expected value
    # ---------------------------------------------------------------
    expect(page.get_by_label("Email")).to_have_value("sam@example.com")

    # ---------------------------------------------------------------
    # Why are assertions essential?
    #
    # A step without a check is incomplete
    # You clicked Submit - but did it actually work?
    # Without expect(), the test just runs without crashing
    # It does NOT prove anything worked correctly
    #
    # Playwright assertions have built-in auto-waiting
    # They retry for a few seconds until the condition is true or they time out
    # This is why you rarely need sleep() calls
    # ---------------------------------------------------------------

    browser.close()
