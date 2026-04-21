# Prompt 04
# "Why is page.wait_for_timeout(3000) considered an anti-pattern?
# What should I use instead?"

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")

    # ---------------------------------------------------------------
    # BAD - Anti-pattern: fixed sleep
    # Waits exactly 3 seconds no matter what
    # Problem 1: if page loads in 0.5s, you wasted 2.5 seconds
    # Problem 2: if page takes 5s, test fails even though nothing is wrong
    # Problem 3: fixed sleeps hide the real timing bug instead of fixing it
    # ---------------------------------------------------------------
    page.wait_for_timeout(3000)  # avoid this

    # ---------------------------------------------------------------
    # GOOD - Use expect() with auto-waiting instead
    # Playwright retries until the condition is true or times out
    # No wasted time, no fragile fixed delays
    # ---------------------------------------------------------------
    expect(page.get_by_role("heading", name="Example Domain")).to_be_visible()

    # ---------------------------------------------------------------
    # More examples - replacing wait_for_timeout with smart assertions
    # ---------------------------------------------------------------

    # Instead of sleeping after a button click:
    page.get_by_role("button", name="Submit").click()
    # page.wait_for_timeout(3000)  -- do NOT do this
    expect(page.get_by_role("heading", name="Success")).to_be_visible()  # do this

    # Instead of sleeping after navigation:
    page.goto("https://example.com")
    # page.wait_for_timeout(2000)  -- do NOT do this
    expect(page).to_have_title("Example Domain")  # do this

    # ---------------------------------------------------------------
    # Rule: if AI uses wait_for_timeout(), replace it with expect()
    # The only acceptable use of wait_for_timeout() is debugging locally
    # Never leave it in a committed test
    # ---------------------------------------------------------------

    browser.close()
