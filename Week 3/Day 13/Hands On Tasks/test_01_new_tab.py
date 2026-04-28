"""
Task 1 — /windows  (new tabs and popups)

Click a "Click Here" link that opens in a new tab, then assert against
the new tab's URL and content.

The whole point of this test is the `with page.context.expect_page()`
block. It tells Playwright to start LISTENING for a new page BEFORE we
trigger the click that opens it. If we click first and then ask for the
new page, we race the browser and usually lose.
"""

from playwright.sync_api import Page, expect


def test_new_tab_opens_and_shows_new_window_heading(page: Page):
    page.goto("https://the-internet.herokuapp.com/windows")

    # Listener is armed BEFORE the click. The click then triggers the
    # popup, and `new_page_info.value` gives us the new tab once it appears.
    with page.context.expect_page() as new_page_info:
        page.get_by_role("link", name="Click Here").click()

    new_page = new_page_info.value
    new_page.wait_for_load_state()

    # Assertions go against `new_page`, not the original `page`.
    expect(new_page).to_have_url("https://the-internet.herokuapp.com/windows/new")
    expect(new_page.get_by_role("heading", name="New Window")).to_be_visible()
