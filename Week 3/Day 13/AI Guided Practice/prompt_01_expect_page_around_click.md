# Prompt 01 — Why `expect_page` Must Wrap the Click

> **Prompt:** "Write a Playwright test that clicks a link on `the-internet.herokuapp.com/windows`, waits for the new tab to open, and asserts its URL. Explain why `expect_page` must wrap the click."

---

## The test

```python
from playwright.sync_api import Page, expect


def test_new_tab_opens_and_shows_new_window_heading(page: Page):
    page.goto("https://the-internet.herokuapp.com/windows")

    with page.context.expect_page() as new_page_info:
        page.get_by_role("link", name="Click Here").click()

    new_page = new_page_info.value
    new_page.wait_for_load_state()

    expect(new_page).to_have_url("https://the-internet.herokuapp.com/windows/new")
    expect(new_page.get_by_role("heading", name="New Window")).to_be_visible()
```

---

## Why the `with` block is mandatory

The short answer: **a popup is an event, not a return value**. Playwright doesn't get a notification that says "this click is going to open a tab". The new tab just appears, asynchronously, after the click fires. If you're not already listening when it appears, you've missed it.

The `with page.context.expect_page() as info:` line **arms a one-shot listener** for the `page` event on the context. Inside the block, you do the action that triggers the popup. When you exit the block, Playwright blocks until the listener has captured the event (or times out).

---

## Why "click first, then ask" is broken

Beginners often write:

```python
# WRONG
page.get_by_role("link", name="Click Here").click()
new_page = page.context.pages[-1]   # grab "the latest tab"
```

This has two problems:

1. **It races the browser.** Between the click returning and your next line running, the new tab might not have finished opening yet. `context.pages[-1]` could still be the original page. Sometimes it works, sometimes it doesn't — classic flake.

2. **`pages[-1]` is not "the new tab"; it is "the most-recently-opened tab".** If anything else opens a tab in the meantime (a third-party script, a rogue listener), you grab the wrong one.

`expect_page` solves both. It waits *specifically* for the next `page` event on the context, with a generous timeout, and hands you the actual `Page` object that was created. No guesswork, no array indexing.

---

## The "listener before action" rule applies to three idioms today

| Surface | Listener |
|---|---|
| New tab / popup | `with page.context.expect_page() as info:` |
| Download | `with page.expect_download() as info:` |
| Specific network response | `with page.expect_response(predicate) as info:` |

All three follow the same shape: arm the listener, do the action **inside** the `with` block, then read `info.value` after.

---

## Mental model

> **You cannot catch a ball you weren't holding your glove out for.**
> The click is the throw. The `with` block is the glove. Put the glove out first.
