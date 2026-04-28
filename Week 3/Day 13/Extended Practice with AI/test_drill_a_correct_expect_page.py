"""
Drill A — Popup race condition, CORRECT version.

Uses `with page.context.expect_page()` around the click — the listener
is armed before the action, so we cannot miss the popup event no matter
how fast the browser is.

Run 10 times via parametrize. Expect 10 passes.
"""

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize("run", range(10))
def test_new_tab_via_expect_page(page: Page, run):
    page.goto("https://the-internet.herokuapp.com/windows")

    with page.context.expect_page() as new_page_info:
        page.get_by_role("link", name="Click Here").click()

    new_page = new_page_info.value
    new_page.wait_for_load_state()

    expect(new_page).to_have_url("https://the-internet.herokuapp.com/windows/new")
