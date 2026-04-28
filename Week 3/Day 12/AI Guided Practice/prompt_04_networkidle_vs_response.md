# Prompt 04 — `networkidle` vs `wait_for_response`

> **Prompt:** "When should I use `wait_for_load_state('networkidle')` versus `wait_for_response`? Show me a concrete example of each."

---

These two tools sound similar but they answer different questions.

| | `wait_for_load_state("networkidle")` | `wait_for_response(lambda r: ...)` |
|---|---|---|
| Question it answers | "Has the page stopped chattering with the server?" | "Did the *specific* call I care about come back?" |
| Granularity | All network traffic, lumped together | One request, by URL/method/status |
| Speed | Slow — must wait 500ms of silence | Fast — fires the moment that one response lands |
| Fails when | Page polls or pings forever | Rare — only if the call never happens |

**Rule of thumb:** if you can name the API call you're waiting for, use `wait_for_response`. If you cannot — and the page is "done loading-ish" — use `networkidle`.

---

## Example A — `networkidle` (you don't know the call, you just want "settled")

```python
def test_dashboard_renders_after_load(page: Page):
    page.goto("https://example.com/dashboard")
    page.wait_for_load_state("networkidle")

    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()
```

**Good when:** you're new to the page, lots of small calls fire on load, and you just need everything to settle.

**Bad when:** the app polls every few seconds (chat, notifications, telemetry). `networkidle` will *never* fire because the network is never quiet for 500ms — your test times out for no good reason.

---

## Example B — `wait_for_response` (you know the exact call)

```python
def test_user_table_populates(page: Page):
    with page.expect_response(
        lambda r: "/api/users" in r.url and r.status == 200
    ):
        page.goto("https://example.com/users")

    expect(page.get_by_role("row")).to_have_count(10)
```

**Good when:** one specific endpoint feeds the thing you're testing.

The `with` block opens *before* the action that triggers the call (the `goto`), and exits the moment a matching response arrives — much tighter than waiting for the whole page to go quiet. You can also assert on the response itself (status, body) if you need to.

---

## Honest preference

In real tests you usually want neither. You want:

```python
page.goto("https://example.com/users")
expect(page.get_by_role("row")).to_have_count(10)
```

That `expect()` already polls until the rows appear — it implicitly waits for the API call without you needing to know about it. Reach for `wait_for_response` only when:

- You specifically need to assert on the response (status code, payload)
- There is no good DOM signal to assert against
- You need to wait for a side-effect call that doesn't change the visible UI

Reach for `networkidle` even more rarely — only when the page genuinely settles and you have no specific element to assert on.
