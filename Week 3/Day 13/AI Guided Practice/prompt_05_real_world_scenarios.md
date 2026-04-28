# Prompt 05 — Five Real-World Second-Surface Scenarios

> **Prompt:** "Give me five real-world scenarios where a simple click triggers a popup, a dialog, or a download. For each, what is the specific Playwright idiom I should use?"

---

## The five scenarios

| # | Scenario | Surface | Idiom |
|---|---|---|---|
| 1 | Click a "Share on Twitter" button — opens a Twitter compose window in a new tab | New tab | `with page.context.expect_page() as info:` around the click |
| 2 | Click "Delete project" — browser shows a `confirm("Are you sure?")` dialog | JS dialog | `page.on("dialog", lambda d: d.accept())` registered before the click |
| 3 | Click "Export to CSV" on a reports page — file streams down to the user's Downloads folder | Download | `with page.expect_download() as info:` around the click |
| 4 | Click "Upload avatar" on a profile page — opens the OS file picker | File input | Locate the underlying `<input type="file">` and call `.set_input_files(path)`. Never click the visible button. |
| 5 | Click "Pay with card" inside a Stripe Checkout iframe — fill the card form | Iframe | `page.frame_locator("iframe[name='card']").locator("input[name='cardnumber']").fill(...)` |

---

## Walking through each one

### 1. "Share on Twitter" → new tab

The button has `target="_blank"` (or calls `window.open(...)`). A new tab opens with Twitter's compose URL pre-populated. The original page does not navigate.

```python
with page.context.expect_page() as new_page_info:
    page.get_by_role("link", name="Share on Twitter").click()

twitter = new_page_info.value
expect(twitter).to_have_url(re.compile(r"twitter\.com/intent/tweet"))
```

Why this idiom: the new tab is an event on the context. You must be listening before it fires.

---

### 2. "Delete project" → confirm dialog

Standard "are you sure?" flow. The page calls `confirm(...)` — usually as a last guard before a destructive action.

```python
page.on("dialog", lambda d: d.accept())
page.get_by_role("button", name="Delete project").click()
expect(page.get_by_text("Project deleted")).to_be_visible()
```

Why this idiom: the dialog is not in the DOM. `dialog` event is the only way in.

A note: many modern apps replace `confirm()` with a custom modal — a styled `<div>` with a real OK button. **Those are NOT JS dialogs.** They are HTML, and you click them with regular locators. The way to tell: open DevTools while the modal is showing. If you can inspect the OK button, it's an HTML modal. If you can't, it's a JS dialog.

---

### 3. "Export to CSV" → download

Click the export button, the server returns a file with `Content-Disposition: attachment; filename=report.csv`, the browser streams it down.

```python
with page.expect_download() as download_info:
    page.get_by_role("button", name="Export to CSV").click()

report = download_info.value
target = tmp_path / report.suggested_filename
report.save_as(target)
assert target.read_text().startswith("id,name,email")
```

Why this idiom: same race condition as popups. The download is an event on the page. Listen first, click second.

---

### 4. "Upload avatar" → file input

The visible "Upload avatar" button is almost always a styled label or `<button>` that programmatically triggers a hidden `<input type="file">`. Sometimes the input is `display: none`; sometimes it's positioned off-screen; sometimes it's wrapped in a `<label>` that has `for="..."`.

```python
# Find the underlying input — usually you'll need to inspect the DOM to find its selector.
page.locator("input[type='file'][name='avatar']").set_input_files("photo.jpg")
page.get_by_role("button", name="Save").click()
```

Why this idiom: the OS file picker is unreachable. `set_input_files` works on the input directly, and (bonus) does not care that the input is hidden.

---

### 5. "Pay with card" → iframe (Stripe / payment widgets)

Stripe Checkout, Stripe Elements, Square, Adyen, and most other PCI-scoped payment forms render their card field inside a same-origin iframe (sometimes nested two deep). This is a regulatory requirement — the iframe isolates the card number from the merchant's JavaScript.

```python
card_frame = page.frame_locator("iframe[title='Secure card payment input frame']")
card_frame.locator("input[name='cardnumber']").fill("4242 4242 4242 4242")
card_frame.locator("input[name='exp-date']").fill("12/30")
card_frame.locator("input[name='cvc']").fill("123")
page.get_by_role("button", name="Pay").click()
```

Why this idiom: the iframe seals off its DOM. `frame_locator` is the only way through. Many real Stripe integrations are nested iframes — chain `frame_locator` calls if so.

---

## How to spot the right idiom in a PR you're reviewing

When you see a click in a test, ask yourself: **does this click open a second surface?**

- New tab? → there must be a `with page.context.expect_page()` wrapping it
- Dialog? → there must be a `page.on("dialog", ...)` above it
- Download? → there must be a `with page.expect_download()` wrapping it
- Upload? → there must NOT be a click on "Choose File" — there must be a `set_input_files`
- Iframe element? → the locator chain must go through `frame_locator` first

If any of those is missing where it ought to be, the test is a flake waiting to happen — either it works on the author's machine and breaks in CI, or it fails 1-in-50 runs forever. Either way, send it back.

---

## Mental model

> **A click that "just clicks" needs no special idiom. A click that opens a second surface always does.**
> The whole job of these idioms is to bridge the gap between "I clicked a thing" and "the second surface is now mine to assert against."
