"""
Drill B (partial) — JS prompt dialog with text input.

Same listener pattern as confirm and alert, but `prompt` adds a text
field to the native dialog. Pass the text to `accept(...)` and the page
sees that string as if the user had typed it.

Two tests in this file:

  1. Accept with "Hello" — page should echo "You entered: Hello".
  2. Dismiss — page should echo "You entered: null". The page's JS
     receives null when the user clicks Cancel on a prompt, and
     herokuapp's code stringifies that to the literal text "null".
"""

from playwright.sync_api import Page, expect


def test_js_prompt_accept_with_text(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # accept(<text>) — the string becomes the prompt's value.
    page.on("dialog", lambda dialog: dialog.accept("Hello"))

    page.get_by_role("button", name="Click for JS Prompt").click()

    expect(page.locator("#result")).to_have_text("You entered: Hello")


def test_js_prompt_dismiss_yields_null(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    page.on("dialog", lambda dialog: dialog.dismiss())

    page.get_by_role("button", name="Click for JS Prompt").click()

    # On dismiss, the page's prompt() call returns null in JS, and
    # herokuapp prints the literal string "null" to the result element.
    expect(page.locator("#result")).to_have_text("You entered: null")
