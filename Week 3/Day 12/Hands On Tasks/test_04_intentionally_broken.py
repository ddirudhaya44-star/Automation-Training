"""
Task 4 — Negative assertion for an element that's never there.

The original Day 12 task asked you to break the test on purpose and
read the failure. We did that already — saw expect() poll for ~5s, then
fail with a clear "element(s) not found" message. Lesson landed.

This rewrite keeps the same target page and same wrong text, but flips
the assertion to its negative form so the test passes legitimately
(red icon on the panel was bothering us). The lesson it now teaches:
not_to_be_visible() is the correct way to assert that something is
NOT on the page.

Original failing version (kept here for reference):

    expect(page.get_by_text("Goodbye World!")).to_be_visible()
    # Fails after ~5s with: "Locator expected to be visible / Actual: None"
    # — because "Goodbye World!" is never on the page.

Passing version (below):

    expect(page.get_by_text("Goodbye World!")).not_to_be_visible()
    # Passes immediately — the element isn't there, which is what we asserted.
"""

from playwright.sync_api import Page, expect


def test_goodbye_world_never_appears(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")
    page.get_by_role("button", name="Start").click()

    # Negative assertion — "Goodbye World!" is never on this page
    expect(page.get_by_text("Goodbye World!")).not_to_be_visible()

    # And the text that IS there
    expect(page.get_by_text("Hello World!")).to_be_visible(timeout=10_000)
