# Prompt 02 — Why `page.locator` Can't Click "OK" on an Alert

> **Prompt:** "Why can I not use `page.locator` to click 'OK' on a JavaScript `alert`? Explain what dialogs actually are and show me the right pattern."

---

## What a JavaScript dialog actually is

When a page calls `alert("Hi")`, `confirm("Sure?")`, or `prompt("Name?")`, the browser **pauses the page** and renders a small modal. That modal is **not HTML**. It is drawn by the browser's UI layer — the same layer that draws the address bar, the back button, and the bookmarks. From inside the page, you cannot inspect it, style it, or interact with it.

Open DevTools while a `confirm` dialog is showing and try to inspect the OK button. You can't. There is nothing in the DOM to inspect. The dialog lives outside the page entirely.

This is by design. JavaScript dialogs predate the modern web. They were intended as a guaranteed-uniform, OS-level confirmation mechanism that pages could not customize, hide, or fake. Their inflexibility is the feature.

---

## What `page.locator` does

`page.locator(...)` (and its friends `get_by_role`, `get_by_text`, etc.) builds a query against the **DOM tree** of the page. When you call `.click()`, Playwright:

1. Resolves the locator against the current DOM
2. Waits for the element to be attached, visible, stable, enabled, and receiving events
3. Sends a synthesized click event to that element

If the element is not in the DOM, step 1 returns nothing, and step 2 polls forever. You saw exactly that in Task 7's call log:

```
waiting for get_by_role("button", name="OK")
```

It will never find one because the OK button on a native alert is not, and never will be, in the DOM.

---

## The right pattern: the `dialog` event

Playwright treats native dialogs as a separate channel. When the page is about to show one, Playwright emits a `dialog` event. You hand it a **handler**, not a locator:

```python
page.on("dialog", lambda dialog: dialog.accept())
page.get_by_role("button", name="Click for JS Alert").click()
```

The `dialog` object the handler receives has four useful members:

| Method / property | What it does |
|---|---|
| `dialog.accept()` | Clicks OK. For `prompt` you can pass text: `dialog.accept("hello")`. |
| `dialog.dismiss()` | Clicks Cancel. (No-op for plain `alert` — it has no Cancel.) |
| `dialog.message` | The text the dialog is showing. Read it for assertions. |
| `dialog.type` | `"alert"`, `"confirm"`, or `"prompt"`. |

---

## Why the listener has to be registered FIRST

Same race condition as `expect_page`. The dialog appears synchronously when the page calls `alert(...)`. If no listener is registered at that moment, Playwright's default behavior kicks in (it auto-dismisses to keep the page from hanging) and your code never gets a say.

Register the handler **before** the click that triggers the dialog. Always.

---

## Beware the gotcha: `page.on` is permanent

`page.on("dialog", handler)` stays registered for the life of the page. If your test triggers two dialogs and you only meant to handle the first one, the second one fires the same handler. For a single-purpose test that's fine, but in longer flows you may want `page.once("dialog", handler)` to fire exactly once.

---

## Mental model

> **A locator is a query against HTML. An alert is not HTML. So no locator will ever find one.**
> Use the `dialog` event because the dialog is an event, not an element.
