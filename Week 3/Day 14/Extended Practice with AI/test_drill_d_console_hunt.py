"""
Drill D — Console Error Hunt.

The conftest.py next to this file auto-attaches a console listener
to every test here. We're not asserting in the conftest — just
collecting and printing.

Two tests below visit two different pages so you can FEEL the
difference between noise and signal:

  - test_login_page_quiet
      Visits /login. Page is "healthy" but herokuapp loads
      third-party analytics that fail to resolve. Listener will
      catch that NOISE.

  - test_javascript_error_page_loud
      Visits /javascript_error. Page intentionally throws an
      uncaught JS exception. Listener catches a real SIGNAL.

Both tests pass. The point is to read the printed output and
spot the difference.

------------------------------------------------------------------
How to run (use -s so pytest does NOT swallow print output)
------------------------------------------------------------------

    pytest test_drill_d_console_hunt.py -s

After the run, look for the "[test_name] N console signal(s) caught:"
lines. Compare what each test caught.
"""

from playwright.sync_api import Page, expect


def test_login_page_quiet(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    expect(page.get_by_role("heading", name="Login Page")).to_be_visible()


def test_javascript_error_page_loud(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_error")
    # The page itself is minimal — just trigger the load and let the
    # conftest listener catch the JS exception that fires during it.
    expect(page).to_have_url("https://the-internet.herokuapp.com/javascript_error")
