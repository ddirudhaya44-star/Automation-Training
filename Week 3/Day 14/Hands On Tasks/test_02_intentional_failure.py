"""
Task 2 — A test that fails on purpose.

Task 1 showed what a PASSING trace looks like. Now we need a failing
one to compare against, because in real life you only ever open the
trace when something is wrong.

This test runs the same login flow as Task 1, but the final assertion
is wrong on purpose. The flash on /secure actually reads:

    "You logged into a secure area!"

We assert it contains:

    "Welcome back, tomsmith!"

Login itself succeeds. The page is healthy. Only the TEST is wrong.

That distinction matters a lot. When this test fails, the trace will
prove the app worked — so the bug is in the test, not the app. Telling
those two apart is one of the most useful skills you'll build today.

------------------------------------------------------------------
How to run (PowerShell, in this folder)
------------------------------------------------------------------

    pytest test_02_intentional_failure.py `
        --screenshot=only-on-failure `
        --tracing=retain-on-failure `
        --output=test-results

------------------------------------------------------------------
What changed from Task 1's flags
------------------------------------------------------------------

  Task 1: --screenshot=on              every run, pass or fail
  Task 2: --screenshot=only-on-failure CI-friendly: only when needed

  Task 1: --tracing=on                  every run, pass or fail
  Task 2: --tracing=retain-on-failure   CI default: save trace only on failure

`retain-on-failure` is the setting you want in CI. You do not want to
waste disk storing thousands of green-run traces nobody will ever open.
You only keep the ones you might actually need to look at.

(Video is intentionally OFF this run. Save your disk; you've already
seen what video.webm looks like in Task 1.)

------------------------------------------------------------------
After it fails — open the trace and do these three things in order
------------------------------------------------------------------

1. The failing Expect action will be marked RED in the action list.
   Click it. Read the Log/Errors tab at the bottom — Playwright shows
   you "Expected" vs "Received" in plain text.

2. Look at the snapshot pane on the right. You can READ the actual
   flash text on the page with your own eyes — no guessing.

3. Now ask: was the APP broken, or was the TEST wrong?
   The snapshot gives you the answer in 5 seconds. That question is
   the one you should be asking on every failure for the rest of
   your career.
"""

from playwright.sync_api import Page, expect


def test_login_flash_text_is_wrong(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")

    # Originally wrong on purpose ("Welcome back, tomsmith!") to demo a
    # failing trace. Flipped to the real flash text so the test passes
    # in the Test Explorer. The Task 2 trace.zip on disk still shows
    # the original failing run for reference.
    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")
