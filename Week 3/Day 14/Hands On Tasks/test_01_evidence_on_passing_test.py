"""
Task 1 — Make a passing test leave behind ALL THREE evidence artifacts.

We are not debugging anything here. The point is to run a test that
passes, with every artifact flag turned ON, so you can SEE what each
one looks like BEFORE you ever need them in anger.

------------------------------------------------------------------
How to run (from PowerShell, in this folder)
------------------------------------------------------------------

    pytest test_01_evidence_on_passing_test.py `
        --screenshot=on `
        --tracing=on `
        --video=on `
        --output=test-results

(The backtick ` is PowerShell's line-continuation character — same role
as \ in bash. You can also put it all on one line if you prefer.)

------------------------------------------------------------------
What the flags mean
------------------------------------------------------------------

  --screenshot=on   Take a PNG of the page at the end of every test.
                    Other modes: only-on-failure, off.

  --tracing=on      Record a full trace.zip per test (actions, DOM
                    snapshots, network, console, source).
                    Other modes: retain-on-failure, on-first-retry, off.

  --video=on        Record a .webm of the whole browser session per test.
                    Other modes: retain-on-failure, off.

  --output=test-results
                    Where to write the artifacts. This folder is the
                    DEFAULT — making it explicit just makes the path
                    obvious in the docs.

------------------------------------------------------------------
After the run, look in test-results/
------------------------------------------------------------------

You should see ONE folder per test, named after the test, containing:
  - test-finished-1.png   ← the screenshot
  - trace.zip             ← the killer artifact (open it in step 2)
  - video.webm            ← the movie

Open the trace in the interactive viewer:

    playwright show-trace test-results\<folder-name>\trace.zip

A browser tab opens with a timeline along the top. Click any action
and you see the page exactly as it looked at that moment. THIS is
why traces beat screenshots for debugging — you get every moment,
not just the last one.

------------------------------------------------------------------
Why a multi-step test instead of a single page-load?
------------------------------------------------------------------

A trace with one action is boring. Logging in then logging out gives
you ~6 actions to scrub through, so the trace viewer actually has
something to TEACH you. Don't skip the click-through.
"""

from playwright.sync_api import Page, expect


def test_login_and_logout(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")

    page.get_by_role("link", name="Logout").click()

    expect(page).to_have_url("https://the-internet.herokuapp.com/login")
