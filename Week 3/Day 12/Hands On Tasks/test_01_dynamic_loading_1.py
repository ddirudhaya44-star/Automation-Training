"""
Task 1 — /dynamic_loading/1

Navigate, click Start, assert "Hello World!" appears.
NO explicit waits. Auto-wait + expect() do all the work.

The page hides the element until Start is clicked, then a loading bar
runs for ~5 seconds, then the hidden element becomes visible.

Expected runtime: ~5-6 seconds (driven by the page's loading bar, not by us).
"""

from playwright.sync_api import Page, expect


def test_dynamic_loading_1_no_waits(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")

    page.get_by_role("button", name="Start").click()

    # The herokuapp loading bar runs for ~5 seconds, right at the boundary
    # of expect()'s default 5s timeout. We bump it to 10s so the assertion
    # has room to wait — this is the correct fix for a known slow operation.
    # NOT the same as adding a sleep: this still polls and exits the moment
    # the element becomes visible.
    expect(page.get_by_text("Hello World!")).to_be_visible(timeout=10_000)
