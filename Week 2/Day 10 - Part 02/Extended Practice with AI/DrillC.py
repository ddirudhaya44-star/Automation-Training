# Drill C - Spot the Anti-Patterns
# AI generated a 30-line script with 5 anti-patterns hidden inside.
# Can you find all 5 before reading the answers below?

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://the-internet.herokuapp.com/login")

    # ANTI-PATTERN 1: wait_for_timeout - fixed sleep hides timing bugs
    # FIX: use expect(...).to_be_visible() instead
    page.wait_for_timeout(3000)

    # ANTI-PATTERN 2: raw CSS descendant chain - brittle, breaks if HTML changes
    # FIX: use get_by_label("Username") instead
    page.locator('form div input[type="text"]').fill("tomsmith")

    # ANTI-PATTERN 3: .type() is deprecated
    # FIX: use .fill() or .press_sequentially() instead
    page.locator('input#password').type("SuperSecretPassword!")

    # ANTI-PATTERN 4: force=True masks a real bug
    # FIX: investigate why the button is not clickable instead
    page.get_by_role("button", name="Login").click(force=True)

    # ANTI-PATTERN 5: no assertion after the action - proves nothing
    # FIX: add expect(page).to_have_url(...) or expect(...).to_be_visible()
    page.wait_for_timeout(2000)

    page.screenshot(path="drillC_anti_patterns.png")

    # ---------------------------------------------------------------
    # ANSWERS - 5 Anti-Patterns Found:
    # 1. wait_for_timeout(3000) - fixed sleep, use expect() instead
    # 2. locator('form div input[type="text"]') - brittle CSS chain
    # 3. .type() - deprecated, use .fill() or .press_sequentially()
    # 4. click(force=True) - masks the real bug
    # 5. No assertion after login - test proves nothing
    # ---------------------------------------------------------------

    browser.close()
