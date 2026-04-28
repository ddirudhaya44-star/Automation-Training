"""
Task 7 — JS alert: the wrong way vs the right way.

We deliberately wrote the wrong-way test first, ran it once, and watched
it fail with this exact error:

    playwright._impl._errors.TimeoutError: Locator.click: Timeout 5000ms exceeded.
    Call log:
      - waiting for get_by_role("button", name="OK")

That is the signature failure mode for "AI tried to click OK on an alert
with a locator". The OK button is not in the DOM — the alert is rendered
by the browser itself, outside the page. No locator can ever find it.

Wrong version (kept here for reference):

    page.get_by_role("button", name="Click for JS Alert").click()
    page.get_by_role("button", name="OK").click()   # ← times out, OK is not in the DOM
    expect(page.locator("#result")).to_have_text("You successfully clicked an alert")

Right version (below): register a `dialog` handler BEFORE the click that
triggers the alert. JS alerts only support .accept() — there is no Cancel
button on a plain alert (unlike confirm), so dismiss() is a no-op for it.
"""

from playwright.sync_api import Page, expect


def test_alert_accepted_via_dialog_event(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # Register the handler BEFORE the click. The native alert pops up,
    # Playwright fires the `dialog` event, our lambda runs, accept()
    # closes it. No locator involved — that is the whole point.
    page.on("dialog", lambda dialog: dialog.accept())

    page.get_by_role("button", name="Click for JS Alert").click()

    expect(page.locator("#result")).to_have_text("You successfully clicked an alert")
