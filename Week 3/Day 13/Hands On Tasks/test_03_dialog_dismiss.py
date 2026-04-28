"""
Task 3 — /javascript_alerts  (JS confirm dialog, DISMISSED)

Same flow as Task 2, but we click Cancel instead of OK on the confirm
dialog. The page reacts by writing "You clicked: Cancel" to #result.

The only difference vs Task 2 is `dialog.dismiss()` in place of
`dialog.accept()`. Everything else — the listener-before-click ordering,
the dialog event API, the assertion target — is identical.
"""

from playwright.sync_api import Page, expect


def test_js_confirm_dismiss_shows_cancel_result(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Same listener pattern as Task 2, but dismiss() clicks Cancel.
    page.on("dialog", lambda dialog: dialog.dismiss())

    page.get_by_role("button", name="Click for JS Confirm").click()

    expect(page.locator("#result")).to_have_text("You clicked: Cancel")
