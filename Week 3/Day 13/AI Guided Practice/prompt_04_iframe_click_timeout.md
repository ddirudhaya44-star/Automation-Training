# Prompt 04 — Iframe Click Times Out: What Is the Most Likely Cause?

> **Prompt:** "I have a test that opens an iframe and tries to click a button inside it, but the click times out. What is the most likely cause?"

---

## The headline answer

**The test is using `page.locator(...)` instead of `page.frame_locator(...).locator(...)`.**

Iframe content is not in the parent page's DOM. From the parent's point of view the iframe is a single `<iframe>` element — a black box. Any locator that runs against `page` is searching the parent document, and the button inside the iframe is simply not there. The locator polls, finds nothing, times out.

If your timeout error looks like this, that is what happened:

```
TimeoutError: Locator.click: Timeout 30000ms exceeded.
Call log:
  - waiting for get_by_role("button", name="Submit")
```

Same shape as the alert failure in Task 7: the element does not exist *where you are looking*.

---

## How to confirm it

In DevTools on the running page, run:

```js
document.querySelector('button[name="Submit"]')   // the parent's DOM
```

If that returns `null`, but the button is clearly visible on the page, your button is inside an iframe. The browser's own DOM API also can't see it from the top-level document, which is exactly the constraint Playwright respects.

---

## The fix

```python
# WRONG
page.get_by_role("button", name="Submit").click()

# RIGHT
frame = page.frame_locator("#payment-iframe")
frame.get_by_role("button", name="Submit").click()
```

`frame_locator(<css>)` enters the iframe and returns a `FrameLocator`. Locators chained off it run against the iframe's own DOM.

---

## Other possible causes, ranked

If you really are using `frame_locator` and still timing out, here is the order I would check:

### 1. Wrong selector for the iframe itself

`page.frame_locator("#wrong-id")` returns a FrameLocator that points at no iframe. Locators chained off it will never resolve. Inspect the parent page in DevTools and confirm the iframe's `id`, `name`, or other attribute matches your selector. A common gotcha is iframes with auto-generated IDs (`#mce_0_ifr` today, `#mce_3_ifr` next week) — prefer a stable `name` or `title` attribute.

### 2. Iframe not yet loaded

`frame_locator` waits for the iframe element to exist on the page, then waits for navigation inside it. But if the iframe loads its content asynchronously (e.g. an Intercom widget after analytics fire), the inner button might not be there yet. Add an assertion on something inside the iframe before the click to flush the wait:

```python
expect(frame.get_by_role("heading")).to_be_visible()
frame.get_by_role("button", name="Submit").click()
```

### 3. Nested iframe

The button is inside an iframe inside an iframe. Common with embedded payment widgets (your iframe → Stripe's iframe → the card field). Chain `frame_locator` calls:

```python
outer = page.frame_locator("#payment-widget")
inner = outer.frame_locator("iframe[name='card-frame']")
inner.locator("input[name='cardnumber']").fill("4242 4242 4242 4242")
```

### 4. Cross-origin iframe with a misleading match

Playwright can drive cross-origin iframes (it sees through the same-origin restriction the page itself can't), but if you have a `frame_locator("iframe")` and there are multiple iframes on the page, you may be entering the wrong one. Use a more specific selector.

### 5. The element is genuinely not clickable

Standard `click` failures still apply inside iframes: the element might be covered by an overlay, disabled, or have zero size. The error message will say so — read past the locator chain to the actual reason ("element is not enabled", "element is outside of the viewport", etc).

---

## Mental model

> **An iframe is a sealed envelope. `frame_locator` is the act of opening it.**
> If you forget to open the envelope, every locator you run against the parent page is searching the outside of it.
