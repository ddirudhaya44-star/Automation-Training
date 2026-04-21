# Prompt 01
# "In Playwright Python, how do I find an input box by its label
# and type 'Hello' into it? Show me two approaches and explain which is better."

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://example.com")

    # ---------------------------------------------------------------
    # Approach 1: fill()
    # Clears the field and sets the value instantly
    # Best for most tests - fast and clean
    # ---------------------------------------------------------------
    page.get_by_label("Email").fill("Hello")

    # ---------------------------------------------------------------
    # Approach 2: press_sequentially()
    # Types one character at a time with a delay between each keystroke
    # Use ONLY for autocomplete / search-as-you-type fields
    # because it fires keystroke events on every character
    # ---------------------------------------------------------------
    page.get_by_label("Email").press_sequentially("Hello", delay=100)

    # ---------------------------------------------------------------
    # Which is better?
    # fill() is better for most cases - instant and clean
    # press_sequentially() is only needed when the field reacts as you type
    #
    # Watch out: older tutorials use .type(text) - it is deprecated
    # If AI uses .type(), ask it to switch to .fill() or .press_sequentially()
    # ---------------------------------------------------------------

    browser.close()
