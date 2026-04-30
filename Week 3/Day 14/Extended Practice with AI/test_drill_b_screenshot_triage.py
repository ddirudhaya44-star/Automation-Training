"""
Drill B — Screenshot Triage (15 min).

Three tests below fail for THREE DIFFERENT reasons. Your job:

  1. Run them. Each will produce a PNG at the moment of failure.
  2. Open each PNG in turn — WITHOUT looking at the test body yet.
  3. From the PNG alone, write down what you SEE and what you
     think the likely cause of the failure is.
  4. THEN open the test code and check whether your guess matched.

This drill trains "PNG → likely cause" inference. Real QA work
involves looking at a screenshot and forming a hypothesis in five
seconds. The hypothesis is right most of the time, and even when
wrong it gives you a starting point.

------------------------------------------------------------------
How to run (from Extended Practice with AI folder)
------------------------------------------------------------------

    pytest test_drill_b_screenshot_triage.py `
        --screenshot=only-on-failure `
        --output=test-results

After the run you'll have three folders in test-results/, one per
test, each with a `test-failed-1.png`. Open them in turn.

------------------------------------------------------------------
The triage exercise
------------------------------------------------------------------

For each PNG, before opening the code, answer:

  - What does the page actually show?
  - What was the test (by its name) probably TRYING to verify?
  - Given the gap, what is the likely cause of the failure?

Tell me your three answers in chat. I will only confirm or correct
AFTER you commit to a guess. Reading code first defeats the drill.
"""

from playwright.sync_api import Page, expect


def test_dashboard_loads(page: Page):
    page.goto("https://the-internet.herokuapp.com/dashboard")
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()


def test_login_with_provided_password_works(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("WrongPassword123")
    page.get_by_role("button", name="Login").click()
    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")


def test_logout_link_is_visible(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    expect(page.get_by_role("link", name="Logout")).to_be_visible()
