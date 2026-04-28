from playwright.sync_api import Page, expect


# Task 6: Deliberately weak assertion.
# This test "passes" even if login fails — because <body> is
# visible on literally every page. That's why it's a bad test.
def test_login_does_something(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    expect(page.locator("body")).to_be_visible()
