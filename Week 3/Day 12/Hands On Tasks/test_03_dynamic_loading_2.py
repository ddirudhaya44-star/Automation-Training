"""
Task 3 — /dynamic_loading/2

Same shape as Task 1, but a different waiting challenge:
on this page the "Hello World!" element is NOT in the DOM until Start
is clicked. The element is added to the DOM after the loading bar finishes.

Task 1 had the element hidden but already attached.
Task 3 has it not-yet-attached.

Both are handled identically by expect().to_be_visible() — it polls for
both attachment AND visibility. No code change is required.

This is the deeper lesson: the same waiting tool covers multiple kinds
of "not ready yet." You don't need to know which one the page is doing.
"""

from playwright.sync_api import Page, expect


def test_dynamic_loading_2_element_added_to_dom(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/2")

    page.get_by_role("button", name="Start").click()

    # 10s timeout — same loading bar duration as /dynamic_loading/1.
    expect(page.get_by_text("Hello World!")).to_be_visible(timeout=10_000)
