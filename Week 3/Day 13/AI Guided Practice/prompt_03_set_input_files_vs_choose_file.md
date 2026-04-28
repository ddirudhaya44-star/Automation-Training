# Prompt 03 — `set_input_files` vs Clicking "Choose File"

> **Prompt:** "Show me the wrong way and the right way to automate a file upload. Why does `set_input_files` exist instead of clicking 'Choose File'?"

---

## The wrong way

```python
# WRONG
page.get_by_role("button", name="Choose File").click()
# ... now what?
```

The click works. A native OS file picker opens — the same one you get in Notepad's File → Open. Then your test stops, because:

- That picker is **not part of the web page**. It is a window provided by Windows / macOS / Linux.
- Playwright drives **the browser**, not the OS. It cannot type a path into the picker, cannot click "Open", cannot dismiss it.
- Your test sits there until the picker times out (or you Ctrl+C it).

This is the same lesson as alerts in Prompt 02: if a UI element is not in the page's DOM, no Playwright locator can drive it. The OS file picker is the most extreme example of that — it isn't even rendered by the browser at all.

---

## The right way

```python
# RIGHT
page.locator("#file-upload").set_input_files(str(some_path))
page.get_by_role("button", name="Upload").click()
```

`set_input_files` writes the file path **directly into the `<input type="file">` element**. From the page's perspective this is indistinguishable from the user picking a file in the picker — the input fires its `change` event, gets a populated `FileList`, and the form is ready to submit.

The OS picker never opens. There is nothing to drive, so there is nothing to break.

---

## Why this is possible

The browser has special privileges with `<input type="file">`. Normally, JavaScript cannot set the value of a file input — that would be a security hole (any page could silently exfiltrate files from your disk). But the **automation layer** Playwright sits on top of (Chrome DevTools Protocol, WebKit's automation interface, Firefox's Marionette) has authority the page itself does not. It can populate the input as if the user had picked the file.

`set_input_files` is the public face of that capability.

---

## What `set_input_files` accepts

| Argument shape | Use it when |
|---|---|
| A string path: `set_input_files("notes.txt")` | One file |
| A list of paths: `set_input_files(["a.txt", "b.txt"])` | Input has `multiple` |
| `set_input_files([])` | You want to clear the input (de-select files) |
| `FilePayload` dict with `name`/`mime_type`/`buffer` | You want to upload an in-memory file without writing to disk |

That last form is great for tests that need to upload generated content (e.g. a CSV built on the fly) without touching `tmp_path`.

---

## When the input is hidden

Many real apps style the picker with a custom button and **hide the actual `<input>`** behind it (`display: none` or off-screen). This breaks `page.locator(...).click()` even before you get to the picker problem — Playwright refuses to click a hidden element.

`set_input_files` does not care about visibility. It works on the input directly, hidden or not. That is another reason it exists.

If you really need to handle the picker (e.g. a custom dropzone with no `<input>`), Playwright also has `page.expect_file_chooser()`, but 99% of upload tests do not need it. Reach for the input first.

---

## Mental model

> **The picker is the OS. The input is the page. Drive the page, not the OS.**
