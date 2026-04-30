# Prompt 05 — Screenshot looks correct, test still failed

> I see a screenshot where the page looks correct but the test still
> failed. What are three reasons that might happen?

---

## The setup

This is one of the most disorienting situations in test debugging.
The PNG looks fine. The page rendered. Why did the test still fail?

Three real reasons. Each one is invisible to a screenshot and each
one has a different Day 14 evidence move that exposes it.

---

## Reason 1 — The element is there, but COVERED

The element you targeted exists in the DOM, even rendered with the
right styles, but at the moment of the click another element is
sitting on top of it. Common culprits:

- A cookie consent banner that loaded late
- A modal dialog that opened on top
- A sticky header overlapping a button just below it
- A "skeleton loader" that hasn't been replaced yet
- A focused autocomplete dropdown blocking the next field

Playwright's auto-wait will sit there until the element is
"actionable" — visible, stable, AND not obscured by anything.
When it never becomes actionable, the click times out. The
screenshot only shows the **end** state, by which time the
overlay may have closed itself, leaving you with a screenshot
of a perfectly fine-looking page.

**How to confirm:**
- Open the trace
- Click the failing action
- Look at the Before snapshot (not just After) — the overlay is
  often visible there
- Use the Locator tab: type your locator. If the matched element
  shows as obscured, that is your answer.

**Common fix:**
- Wait for or dismiss the overlay before the action
- For cookie banners, accept them in a `beforeEach` or in conftest

---

## Reason 2 — The element is visible, but NOT INTERACTABLE

It is on the page, you can see it, but it does not respond. Common
causes:

- `disabled` attribute set on an input or button
- CSS `pointer-events: none`
- `aria-disabled="true"` on a custom button
- The element is `readonly`
- It is behind a transparent overlay you cannot see in the screenshot

A user can see the element. So can your screenshot. Neither of you
can interact with it.

**How to confirm:**
- Open the trace, click the failing action
- Look at the Before snapshot's DOM (use the popout / inspect feature)
- Check the element's attributes: `disabled`, `aria-disabled`,
  `pointer-events`
- The trace's failure message often says "element is not enabled"
  or "element is not visible" explicitly — read it

**Common fix:**
- Wait for the precondition that enables the element (a form
  becoming valid, a previous step completing)
- If the element is genuinely supposed to be disabled, your test
  has the wrong expectation

---

## Reason 3 — RACE CONDITION (timing)

The element was not on the page when you asserted, even though it
appeared moments later. Or it was there briefly and then disappeared
again. The screenshot at the END of the test shows the steady state,
which can look completely fine — the bug was in the half-second
window your test ran through.

Examples:
- A flash banner that auto-dismisses after 3 seconds — your test
  hit it at 3.1s
- A loading spinner you asserted on AFTER it had already finished
  loading
- A toast notification you asserted on BEFORE it had appeared
- An animation that plays once then resolves to a different DOM

**How to confirm:**
- Open the trace
- Look at the timeline filmstrip at the top — scrub through the
  thumbnails. The element may flicker in and out
- Click multiple actions in sequence and watch how the snapshot
  evolves
- Compare the Before vs After of the failing action — sometimes
  the answer is "it was there in Before, gone in After"

**Common fix:**
- Use Playwright's web-first assertions like
  `expect(locator).to_be_visible()` which auto-wait, instead of
  bare `assert page.locator(...).is_visible()`
- Move the assertion earlier or later in the flow
- For elements that disappear, use `expect(locator).to_have_count(0)`
  with a sensible timeout to wait for them to leave

---

## The unifying lesson

A screenshot only knows what the page looked like at one moment.
Tests fail across a span of time, with a DOM that may have been
in many states. The trace, with its per-action snapshots and
filmstrip, shows you the WHOLE span — which is why you reach for
it the moment the screenshot does not match the failure.

The mental shortcut:

> "Screenshot shows fine, test still failed" = open the trace,
> step through the actions, find the moment that does NOT look fine.
