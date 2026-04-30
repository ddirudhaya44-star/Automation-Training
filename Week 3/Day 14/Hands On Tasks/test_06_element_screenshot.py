"""
Task 6 — Element-only screenshots.

Whole-page screenshots are great for triage. But sometimes you only
care about one piece of the page:

  - Visual regression on a specific component (a card, a button,
    a flash banner) without the rest of the page polluting the diff.
  - Bug reports — attach just the broken element, not 1200px of
    surrounding page nobody cares about.
  - Reducing flake — if a banner or analytics widget animates
    every load, a full-page snapshot will be different every run
    even though your component is identical.

The API is dead simple: locator(...).screenshot(path=...).

------------------------------------------------------------------
How to run
------------------------------------------------------------------

    pytest test_06_element_screenshot.py

After the run you'll have a screenshots/ folder next to this file
with two PNGs:

  - heading.png        just the "Secure Area" h2
  - flash_banner.png   just the green success banner

Open them. Notice they are exactly element-sized — no whitespace,
no background, no layout chrome. Each one tells a focused story.

------------------------------------------------------------------
A note on paths
------------------------------------------------------------------

The path is relative to wherever pytest was launched from. We use
a `screenshots/` subfolder so the artifacts don't pollute the
test directory itself. Playwright creates the folder if it doesn't
exist.
"""

from pathlib import Path

from playwright.sync_api import Page, expect


def test_screenshot_individual_elements(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")

    # Screenshot just the heading. The PNG will be exactly the
    # bounding box of the h2 — no surrounding whitespace.
    #
    # exact=True is required here because /secure has TWO headings
    # whose names contain "Secure Area":
    #   <h2>Secure Area</h2>
    #   <h4>Welcome to the Secure Area. When you are done...</h4>
    # Without exact=True, partial match grabs both and strict mode
    # rightly refuses to guess which one we meant.
    page.get_by_role("heading", name="Secure Area", exact=True).screenshot(
        path="screenshots/heading.png"
    )

    # Screenshot just the flash banner. Useful for "show me what
    # the success message looked like" bug reports.
    page.locator("#flash").screenshot(
        path="screenshots/flash_banner.png"
    )

    # Sanity check that both files actually got written.
    assert Path("screenshots/heading.png").exists()
    assert Path("screenshots/flash_banner.png").exists()
