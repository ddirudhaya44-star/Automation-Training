from playwright.sync_api import Page, expect


def test_contact_form_submission_shows_success_message(page: Page):
    # --- Arrange -----------------------------------------------------------
    # Open the contact page and prepare the data we'll submit.
    page.goto("https://automationexercise.com/contact_us")
    expect(page.get_by_role("heading", name="Get In Touch")).to_be_visible()

    name = "Dawson QA"
    email = "dawson.qa@example.com"
    subject = "Training run - Day 11"
    message = "Testing AAA structure on a public contact form."

    # --- Act ---------------------------------------------------------------
    # The one behavior under test: filling and submitting the form.
    page.get_by_placeholder("Name").fill(name)
    page.get_by_placeholder("Email", exact=True).fill(email)
    page.get_by_placeholder("Subject").fill(subject)
    page.locator("#message").fill(message)

    # The site shows a native confirm() dialog before submit.
    # Without this handler, Playwright will hang waiting for it.
    page.once("dialog", lambda d: d.accept())
    page.get_by_role("button", name="Submit").click()

    # --- Assert ------------------------------------------------------------
    # Strong assertion: the exact success banner the app renders on success.
    success = page.locator("div.status.alert.alert-success")
    expect(success).to_be_visible()
    expect(success).to_have_text(
        "Success! Your details have been submitted successfully."
    )
