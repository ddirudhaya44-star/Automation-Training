from playwright.sync_api import Page, expect


def test_successful_login_shows_secure_area(page: Page):
    # Arrange
    page.goto("https://the-internet.herokuapp.com/login")

    # Act
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    # Assert
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
    expect(page.get_by_role("heading", name="Secure Area", exact=True)).to_be_visible()
