"""
Drill E — Wait for a specific network response before asserting.

When you log in to herokuapp, the form POSTs to /authenticate and the
server responds with a 302 redirect. This test uses page.expect_response
to wait for THAT specific response — not "the network in general."

The expect_response context manager:
    - Opens BEFORE the action that triggers the call (the click).
    - Exits the moment a matching response arrives.
    - Captures the response object so you can inspect status/url/body.

When this is better than networkidle:
    - You only care about ONE specific call.
    - The page also makes other ongoing calls (analytics, polling, ads)
      that would prevent networkidle from ever firing.
    - You want to assert on the response itself (status, payload).
    - You need precise timing — exit at response, not at "all quiet."

When networkidle is fine instead:
    - You don't know which call you're waiting for.
    - The page reliably goes quiet after load.
    - You don't need to assert on the response.

In real-world tests, you usually want neither — just expect() the
visible outcome and let polling do the work. wait_for_response earns
its keep when the call has no UI signal, or when the response data
itself is what you're testing.
"""

from playwright.sync_api import Page, expect


def test_login_waits_for_auth_response(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")

    # Open the wait BEFORE the click that triggers the request
    with page.expect_response(
        lambda r: "/authenticate" in r.url
    ) as response_info:
        page.get_by_role("button", name="Login").click()

    response = response_info.value

    # We can now inspect the actual response — something networkidle can't do.
    # herokuapp returns 303 See Other (redirect-after-POST), so we accept
    # any 2xx/3xx as "auth succeeded."
    assert 200 <= response.status < 400, (
        f"Unexpected auth status: {response.status}"
    )

    # And the usual outcome assertions still poll, as always
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
    expect(page.locator("#flash")).to_contain_text(
        "You logged into a secure area!"
    )
