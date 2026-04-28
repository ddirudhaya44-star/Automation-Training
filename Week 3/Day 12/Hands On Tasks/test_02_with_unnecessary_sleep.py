"""
Task 2 — Same flow as Task 1, but with an unnecessary sleep before the click.

The lesson: a fixed sleep adds runtime even when it's redundant. The click
already auto-waits for the Start button. The sleep buys nothing.

Run this and compare its runtime to test_01. It should be ~1 second slower.

After observing the difference, remove the wait_for_timeout line — that
restores the test to the clean version. Leaving the sleep in is a habit
worth breaking.
"""

from playwright.sync_api import Page, expect


def test_dynamic_loading_1_with_redundant_sleep(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")

    # Redundant — click() already waits for the button to be actionable.
    # This line wastes 1 second per run for no benefit.
    page.wait_for_timeout(1000)

    page.get_by_role("button", name="Start").click()

    # 10s timeout because the herokuapp loading bar runs ~5s; the default
    # 5s timeout is too tight (see test_01 for the diagnosis).
    expect(page.get_by_text("Hello World!")).to_be_visible(timeout=10_000)
