"""
Task 5 — /dynamic_controls

The page has a checkbox and a Remove/Add button. Click Remove and the
checkbox disappears (after a brief loading message).

This task practices the *negative* assertion: not_to_be_visible().
Like to_be_visible(), it polls until the element is gone (or until timeout).

The naive instinct is to grab the checkbox first, click Remove, then
assert it's gone. That works. Note that we DON'T need any explicit wait
between the click and the assertion — not_to_be_visible() handles the
waiting for us.
"""

from playwright.sync_api import Page, expect


def test_remove_checkbox_makes_it_disappear(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_controls")

    checkbox = page.get_by_role("checkbox")
    expect(checkbox).to_be_visible()  # baseline — it's there before we click

    page.get_by_role("button", name="Remove").click()

    expect(checkbox).not_to_be_visible()  # polls until the checkbox is gone
