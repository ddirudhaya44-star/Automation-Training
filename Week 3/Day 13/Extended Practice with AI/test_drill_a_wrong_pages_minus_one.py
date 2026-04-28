"""
Drill A — Popup race condition, WRONG version.

Click first, then grab `context.pages[-1]` and hope it is the new tab.
There is no listener — we are racing the browser. To make the race more
visible we deliberately do NOT call `wait_for_load_state` on the new
page; that way an early read can catch it before navigation commits and
we see `about:blank` instead of the expected URL.

Run 10 times via parametrize. Pass count is unpredictable — that is the
point. On a slow machine or busy network you will see flakes.
"""

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize("run", range(10))
def test_new_tab_via_pages_index(page: Page, run):
    page.goto("https://the-internet.herokuapp.com/windows")

    page.get_by_role("link", name="Click Here").click()

    # No listener was armed. We just hope the new page is in the list.
    new_page = page.context.pages[-1]

    # Tight timeout so a slow popup actually fails instead of being
    # rescued by Playwright's default polling. 1500ms is generous for a
    # local browser but tight enough that any real race shows up.
    expect(new_page).to_have_url(
        "https://the-internet.herokuapp.com/windows/new",
        timeout=1500,
    )
