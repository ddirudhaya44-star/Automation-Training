"""
Task 4 — page.pause() and live debugging.

So far Day 14 has been forensics: tests run, fail, leave evidence,
you read it later. This task is the OPPOSITE. We freeze a test
mid-run and poke at the LIVE page using Playwright's Inspector.

------------------------------------------------------------------
When to reach for page.pause()
------------------------------------------------------------------

  - You're writing a NEW test and don't yet know the right locators.
    Use the Pick Locator button to generate them.
  - A test fails intermittently and you want to inspect state at
    the exact moment things would have moved on.
  - You suspect a timing issue and need to see the page yourself,
    not a snapshot of it.

Why not just use --headed --slowmo? That replays the WHOLE test
slowly. page.pause() stops at one specific line so you can spend
ten minutes there if you want to. Surgical, not theatrical.

------------------------------------------------------------------
How to run
------------------------------------------------------------------

    pytest test_04_page_pause.py --headed

(The pytest.ini already has --headed, so plain `pytest test_04_page_pause.py`
also works. Being explicit here is just for clarity.)

When the test hits page.pause(), TWO windows appear:

  1. The browser, frozen at the login page.
  2. The Playwright Inspector — a small panel with Resume, Step Over,
     a "Pick locator" button (crosshair icon), and a Locator field
     for trying selectors live.

The test does NOT advance until you click Resume. Take your time.

------------------------------------------------------------------
What to actually DO once paused (~5 minutes of poking)
------------------------------------------------------------------

A. Try locators in the Inspector's Locator field.
   Each one highlights matching elements on the live browser:

     get_by_label("Username")
     get_by_role("textbox", name="Username")
     get_by_role("button", name="Login")
     locator("#flash")           # nothing — flash isn't there yet
     locator("h2")               # the "Login Page" heading

   Notice the matched count next to your input. Locators that find
   nothing show 0; ambiguous ones show >1 and would fail in strict mode.

B. Use the Pick Locator button (the crosshair icon).
   Click it, then click any element on the live browser page.
   Playwright generates the strongest locator it can — usually a
   role-based one — and pastes it back into the Inspector.
   This is how you write resilient locators WITHOUT guessing.
   Try it on: the Username field, the Login button, the heading.

C. Use the live browser's dev tools.
   Right-click any element in the live browser, choose Inspect.
   Real DevTools, real DOM, real time. Same as you'd use on any site.

D. Step through the rest of the test.
   Click Step Over (the icon next to Resume). It runs ONE action
   then re-pauses. Great for "what does this line do exactly?".

When you've tried all four, click Resume. The test finishes the
login flow normally and ends green.
"""

from playwright.sync_api import Page, expect


def test_explore_login_page_with_pause(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    # Uncomment to freeze the test here. Browser stays open and LIVE —
    # you can hover, click, scroll, try locators in the Inspector. Click
    # Resume in the Inspector to let the test continue.
    #
    # Commented out so this test runs cleanly in the Test Explorer
    # (page.pause() hangs forever when no human is around to resume it).
    # page.pause()

    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")
