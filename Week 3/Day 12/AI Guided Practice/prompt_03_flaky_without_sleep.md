# Prompt 03 — Five Non-Sleep Causes of Flakiness

> **Prompt:** "Give me five reasons a Playwright test might be flaky that have nothing to do with adding a sleep. For each, what is the right fix?"

---

When a test is flaky, "add a sleep" is almost never the answer — it's a coverup. Here are the five real causes that come up over and over, and what to do about each.

---

## 1. Element is covered by an overlay or modal

The locator finds the button. The button is visible. But a cookie banner, modal, or tooltip is sitting on top of it. `click()` waits for *receives events*, sees the overlay intercepting, and times out.

**Fix:** Wait for the overlay to disappear (or dismiss it explicitly), *then* click.

```python
expect(page.locator(".cookie-banner")).to_be_hidden()
page.get_by_role("button", name="Submit").click()
```

---

## 2. Race between two async actions

The test assumes step A finishes before step B starts, but both are async and the order is not guaranteed. Sometimes A wins, sometimes B does — instant flakiness.

**Fix:** Wait *explicitly* for the first action to land before triggering the second. Don't assume order — assert it.

```python
page.get_by_role("button", name="Save").click()
expect(page.get_by_text("Saved")).to_be_visible()   # wait for the outcome
page.get_by_role("button", name="Continue").click()
```

---

## 3. Stale data after navigation

You navigate, the DOM is there, but the AJAX call that populates the table hasn't returned yet. You read the table → empty or wrong data → assertion fails.

**Fix:** Either wait for the specific network response, or assert on the *content* (which polls).

```python
# Option A — wait for the API
with page.expect_response(lambda r: "api/users" in r.url):
    page.goto("/users")

# Option B — assert on what should appear
page.goto("/users")
expect(page.get_by_role("row")).to_have_count(10)
```

---

## 4. Test relies on order or state from a previous test

Test A creates a user; Test B logs in as that user. If they run out of order (or A fails), B explodes for a reason that has nothing to do with B.

**Fix:** Each test sets up its own state. Use fixtures for shared setup. Tests must be independent and runnable in any order, including alone.

```python
@pytest.fixture
def created_user(api_client):
    user = api_client.create_user(...)
    yield user
    api_client.delete_user(user.id)

def test_login(page, created_user):
    page.goto("/login")
    page.get_by_label("Email").fill(created_user.email)
    ...
```

---

## 5. Locator matches multiple elements (sometimes)

`page.locator("button")` matches one button on Tuesday and three on Wednesday because a feature flag added two more. The test passes for now, but the strict-mode error is one ship away.

**Fix:** Use a *specific* locator — role + name, label, test-id. If you really mean "the first one," say so explicitly.

```python
# Brittle
page.locator("button").click()

# Specific
page.get_by_role("button", name="Submit").click()

# Or, when "the first" is genuinely the requirement
page.get_by_role("button").first.click()
```

---

## The meta-lesson

Every flaky test has a *real cause*. A sleep is just enough delay to mask it on a good day. Diagnose first, patch second — a patch without a diagnosis is an excuse disguised as a fix.
