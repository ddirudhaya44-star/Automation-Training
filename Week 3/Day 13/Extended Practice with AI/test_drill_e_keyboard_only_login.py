"""
Drill E — Keyboard-only form submission.

Log in to /login using only the keyboard:
  1. Click into Username (one-time focus, like a user putting their cursor in)
  2. Type the username via keystrokes
  3. Tab to Password
  4. Type the password via keystrokes
  5. Press Enter to submit (no .click() on the Login button)

Then assert the success flash message on /secure.

------------------------------------------------------------------
When keyboard-only is better than fill():
------------------------------------------------------------------

`fill()` is the right call 9 times out of 10 — it is faster, atomic, and
does not depend on focus state. Reach for the keyboard when:

  1. Per-keystroke side effects matter.
     Autocomplete dropdowns and "search-as-you-type" boxes only fire
     their handlers on real keydown events. fill() sets the value in
     one shot and may skip the events the app depends on.
     (For these, page.locator(...).press_sequentially("text", delay=50)
     is often a better middle ground than raw keyboard.type.)

  2. There is no submit button.
     Some search bars only commit on Enter. Without a button to click,
     keyboard.press("Enter") is the only way in.

  3. You are testing the keyboard path itself.
     Accessibility tests that prove the form works without a mouse;
     tests that verify Tab order; hotkey-driven flows (Ctrl+S to save,
     Escape to close a modal). The point of these tests IS the keyboard.

  4. fill() does not work on the element type.
     contenteditable divs, custom widgets, and rich-text editors often
     misbehave with fill(). keyboard.type works at the browser level so
     the element only sees keystrokes, same as a real user.
"""

from playwright.sync_api import Page, expect


def test_login_via_keyboard_only(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    # One-time focus into the first field. A real user does this with
    # a click or by Tab-ing in from the URL bar — we click for clarity.
    page.get_by_label("Username").click()

    # Type the username via real keystrokes on whatever is focused.
    page.keyboard.type("tomsmith")

    # Move to the next field. The form's tab order must be correct or
    # this lands on the wrong element — that is part of what this test
    # incidentally verifies.
    page.keyboard.press("Tab")

    page.keyboard.type("SuperSecretPassword!")

    # Submit by pressing Enter. NO click on the Login button.
    page.keyboard.press("Enter")

    # Assert we landed on /secure with the success flash. Use partial
    # match because herokuapp's flash text ends with a clickable "x".
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")
