"""
Task 2 — /javascript_alerts  (JS confirm dialog, accepted)

Click "Click for JS Confirm", accept the dialog, assert the page shows
"You clicked: Ok".

Dialogs are NOT in the DOM. They are rendered by the browser itself,
outside the page. So you cannot click OK with a locator. Instead you
register a handler on the `dialog` event BEFORE the click that triggers
the dialog. The handler decides accept vs dismiss.
"""

from playwright.sync_api import Page, expect


def test_js_confirm_accept_shows_ok_result(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Handler registered BEFORE the click. When the confirm dialog appears,
    # Playwright fires the `dialog` event, our lambda runs, and accept()
    # clicks "OK" on the native dialog.
    page.on("dialog", lambda dialog: dialog.accept())

    page.get_by_role("button", name="Click for JS Confirm").click()

    expect(page.locator("#result")).to_have_text("You clicked: Ok")
