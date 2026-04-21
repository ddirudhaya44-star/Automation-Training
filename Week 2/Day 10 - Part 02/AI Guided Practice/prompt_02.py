# Prompt 02
# "What is the difference between page.locator(...) and page.get_by_role(...)?
# When should I use each?"

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")

    # ---------------------------------------------------------------
    # get_by_role() - Priority 1 (BEST CHOICE)
    # Targets elements the way screen readers and accessibility tools see them
    # By their PURPOSE, not their appearance
    # Stable - even if CSS class or ID changes, the role stays the same
    # ---------------------------------------------------------------
    page.get_by_role("button", name="Submit").click()
    page.get_by_role("textbox", name="Email").fill("sam@example.com")
    page.get_by_role("heading", name="Welcome")

    # ---------------------------------------------------------------
    # page.locator() - Priority 5-6 (FALLBACK)
    # Targets elements by CSS selector, XPath, or custom data attributes
    # Use when get_by_role, get_by_label, get_by_text won't work
    # More brittle - breaks if HTML structure or attributes change
    # ---------------------------------------------------------------
    page.locator('[data-testid="submit-btn"]')       # custom data attribute
    page.locator('xpath=//button[@id="save"]')       # XPath fallback
    page.locator('div > div > button')               # CSS descendant - avoid this

    # ---------------------------------------------------------------
    # When to use each?
    #
    # get_by_role()  → default choice for buttons, inputs, headings, links
    # get_by_label() → form fields that have a visible label
    # get_by_text()  → plain visible text on the page
    # locator()      → last resort when none of the above work
    #
    # If AI jumps straight to locator() with CSS or XPath,
    # ask it for a better locator using get_by_role or get_by_label
    # ---------------------------------------------------------------

    browser.close()
