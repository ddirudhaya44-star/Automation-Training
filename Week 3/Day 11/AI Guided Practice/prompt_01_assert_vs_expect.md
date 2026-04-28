# Prompt 01 — Plain `assert` vs Playwright `expect()`

> **Prompt:** "Explain the difference between a plain Python `assert` and Playwright's `expect()`. When should I use each one? Give me two short examples."

---

## The core difference: retrying

| Feature | Plain `assert` | Playwright `expect()` |
|---------|----------------|-----------------------|
| Checks the value | Once | Repeatedly, until timeout (default 5s) |
| Knows about the DOM | No | Yes |
| Auto-waits for UI | No | Yes |
| Failure message | Generic | Detailed (locator + actual + expected) |
| Use for | Pure data, already-fetched values | Anything touching a live web page |

Plain `assert` asks the question **once** and gives up. If the page is still loading, the element is still appearing, or the request hasn't finished — too bad, it fails.

`expect()` **keeps checking** until either the condition becomes true OR the timeout expires. That's why Playwright tests are so much less flaky than traditional ones.

---

## When to use each

**Use plain `assert` when** the value is already known and won't change:

- Math or string operations (`result = 1 + 1`)
- Values you just read from an API response
- Objects already in memory
- Anything deterministic that doesn't involve the browser

**Use `expect()` when** the value lives in a live web page:

- Text on an element (`to_have_text`)
- Visibility (`to_be_visible`, `to_be_hidden`)
- Page URL (`to_have_url`)
- Element state (`to_be_enabled`, `to_be_checked`)
- Count of matching elements (`to_have_count`)

---

## Example 1 — Plain `assert` (pure data)

```python
def test_addition_returns_expected_sum():
    result = 1 + 1
    assert result == 2, f"expected 2, got {result}"
```

No browser, no DOM, no timing. Pure Python. `assert` is the right tool.

---

## Example 2 — Playwright `expect()` (live DOM)

```python
from playwright.sync_api import Page, expect

def test_login_lands_on_secure_area(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    # The URL may take a moment to update after click — expect() waits
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")
```

If we had used `assert page.url == "..."` here, the test would likely fail intermittently — depending on whether the redirect happened before the assertion ran. `expect()` polls until the URL updates, eliminating that class of flakiness.

---

## Rule of thumb

> **If the value can change over time because the browser is still working — use `expect()`. Otherwise, plain `assert` is fine.**
