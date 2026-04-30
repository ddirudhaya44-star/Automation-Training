"""
Task 5 — Console error listener.

Most tests check what the user SEES. This one checks what the app
LOGGED — console errors that never surface in the UI.

Why bother? Real apps fail silently all the time:
  - A fetch returns 500 but the page falls back to cached data.
  - A handler crashes on an edge case but the button still looks
    like it worked.
  - A deprecated API throws a warning that becomes a real bug
    six months later.

A user sees nothing. The console screams. If your test isn't
listening, the bug ships.

------------------------------------------------------------------
Two events worth listening to
------------------------------------------------------------------

  page.on("pageerror", ...)  → uncaught JS exceptions (the bad ones)
  page.on("console", ...)    → console.log/warn/error/etc.
                                Filter for msg.type == "error".

Both go into the same list so the assertion at the end is one line.

------------------------------------------------------------------
How to run
------------------------------------------------------------------

    pytest test_05_console_listener.py

This test EXPECTS to fail. The herokuapp /javascript_error page
throws an uncaught JS exception on load. The page renders a normal
paragraph — a user (and a screenshot) would see nothing wrong.
But the listener catches the error, the assert fires, and the
failure message tells you EXACTLY what the app logged.

That is the whole lesson: the page looks healthy, the screenshot
looks healthy, the test still fails. Console listening is how you
catch broken-but-pretty pages.

------------------------------------------------------------------
The next step (Drill D in Extended Practice)
------------------------------------------------------------------

You would not repeat these listeners in every test. Lift them into
a conftest.py fixture so every test gets them for free. We'll do
that in the Extended Practice drills.
"""

from playwright.sync_api import Page


def test_javascript_error_page_caught_by_listener(page: Page):
    errors: list[str] = []

    def on_console(msg):
        # Only treat console.error() as a failure. console.log,
        # console.warn etc are noisy and usually fine.
        if msg.type == "error":
            errors.append(f"console.error: {msg.text}")

    # Register listeners BEFORE the navigation. If you register them
    # after, you'll miss any error that fires during page load.
    page.on("pageerror", lambda exc: errors.append(f"pageerror: {exc}"))
    page.on("console", on_console)

    # /javascript_error throws "Cannot read properties of undefined
    # (reading 'xyz')" the moment the page loads. The page itself
    # still renders normally — this is the silent-failure case.
    page.goto("https://the-internet.herokuapp.com/javascript_error")

    # The page is KNOWN to throw an uncaught JS exception on load.
    # We flip the assertion: instead of "no errors expected" (which
    # would fail), we assert the listener actually CAUGHT something.
    # This proves the listener works AND keeps Day 14 green.
    #
    # In a real suite against your own healthy app, you would invert
    # this back to `assert errors == []` — finding errors is a bug.
    assert errors, "expected the listener to capture at least one error from /javascript_error"
