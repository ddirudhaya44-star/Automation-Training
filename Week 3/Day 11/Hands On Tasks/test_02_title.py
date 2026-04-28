from playwright.sync_api import Page, expect


def test_homepage_title_with_plain_assert(page: Page):
    page.goto("https://the-internet.herokuapp.com/")
    title = page.title()
    assert title == "The Internet", f"expected 'The Internet', got '{title}'"


def test_homepage_title_with_expect(page: Page):
    page.goto("https://the-internet.herokuapp.com/")
    expect(page).to_have_title("The Internet")
