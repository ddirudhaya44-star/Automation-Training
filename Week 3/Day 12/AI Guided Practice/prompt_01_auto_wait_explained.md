# Prompt 01 — Playwright Auto-Waiting Explained

> **Prompt:** "Explain Playwright's auto-waiting in plain English. What does it check before clicking? When is it not enough?"

---

## Plain English

Playwright doesn't trust that an element is ready just because you found it. Before every action it runs a checklist on the element, and if any item fails, it waits a tiny bit and tries again — up to 30 seconds by default. You don't write code for this; it's automatic.

That is why most explicit waits people add to tests are redundant: Playwright was already going to wait.

---

## What `click()` checks before firing

| # | Check | Meaning |
|---|-------|---------|
| 1 | Attached | Element is in the DOM |
| 2 | Visible | Not `display:none`, not zero-sized |
| 3 | Stable | Not in the middle of an animation/transition |
| 4 | Enabled | Not disabled |
| 5 | Receives events | Nothing is on top of it (overlay, modal, tooltip) |

If any check fails, Playwright retries until they all pass or the timeout expires. If it never gets there, you get a clear error pointing at the locator and which check failed.

Other actions have similar (but not identical) lists:

| Action | Waits for the element to be |
|--------|------------------------------|
| `click()` | Attached, visible, stable, enabled, receiving events |
| `fill()` | Attached, visible, enabled, editable |
| `check()` | Attached, visible, stable, enabled, a checkbox |
| `hover()` | Attached, visible, stable, receiving events |
| `select_option()` | Attached, visible, enabled, a `<select>` |

---

## When auto-waiting is NOT enough

Auto-waiting gets you to the **action**. It does not get you to the **outcome**. There are five common situations where you need something more.

1. **Asserting an outcome.** `click()` waits for the *button*, not the *result*. If you want to know that a success message rendered after submit, you need `expect(...).to_be_visible()` on the message.

2. **Waiting for a network call.** Auto-wait can't see "the API came back with the right data." Use `page.wait_for_response(lambda r: ...)`.

3. **Waiting for a URL change after a redirect.** Use `page.wait_for_url(...)` or `expect(page).to_have_url(...)`.

4. **Waiting for a state change on an element you're not acting on.** A spinner disappearing while you wait to read a value, for example. Use `expect(spinner).to_be_hidden()`.

5. **Animations with no observable end signal.** Rare, but real. Last-resort `wait_for_timeout` territory.

---

## Mental model

> **Auto-wait gets you to the action. `expect()` gets you to the outcome.**

If your test is `goto → fill → click → expect`, you almost never need anything else.
