"""
Task 6 — The "AI-generated with sleeps" version of Task 5.

This is what AI typically produces when asked for the same flow without
guidance. Compare it line-by-line and runtime-wise to test_05.

Comparison:

                          test_05 (clean)        test_06 (sleepy)
    Lines of test code    8                       12
    Explicit waits        0                       3
    Runtime               ~1-2 seconds            ~5+ seconds
    Robustness            High (condition-based)  Low (fixed guesses)

The sleepy version "works" — the test passes. But every sleep is either:
  - Wasting time on a fast machine, OR
  - About to fail on a slow machine when 2 seconds isn't quite enough.

It's worse code that takes longer to run. Both at once.
"""

from playwright.sync_api import Page, expect


def test_remove_checkbox_with_sleeps(page: Page):
    page.goto("https://the-internet.herokuapp.com/dynamic_controls")

    # "Wait for the page to load" — goto already did this
    page.wait_for_timeout(2000)

    # "Make sure the checkbox is there" — but we didn't even need to assert
    # it before the action; we could have just clicked Remove
    page.wait_for_timeout(1000)

    page.get_by_role("button", name="Remove").click()

    # "Wait for the removal to finish" — assertion would have polled for us.
    # NOTE: 2000ms used to be here and FAILED on a normal run because the
    # herokuapp removal animation is ~2-2.5 seconds. We bumped it to 3000ms
    # so the test passes "reliably." This is exactly the AI-sleep failure
    # mode — the right number is a guess, and the guess goes stale.
    page.wait_for_timeout(3000)

    # One-shot assertion with no retry — fragile
    assert page.get_by_role("checkbox").count() == 0
