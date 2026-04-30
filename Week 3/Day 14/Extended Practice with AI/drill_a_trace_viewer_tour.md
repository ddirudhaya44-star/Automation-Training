# Drill A — The Trace Viewer Tour (20 min)

> Open a trace and spend ten uninterrupted minutes clicking through it.
> Find five things the trace viewer can show you that you did not know
> about. Ask AI about each one.

---

## How to do this drill

1. Open Task 2's failing trace (it has more interesting state than
   the passing one):

       playwright show-trace "test-results\test-02-intentional-failure-py-test-login-flash-text-is-wrong-chromium\trace.zip"

2. Hunt for the five features below. After each one, ask yourself:
   "When would I reach for this in real debugging?"

3. Anything else you discover, add to the bottom of this file under
   "Things I found on my own" — that is the real point of the drill.

---

## Feature 1 — Metadata tab

Right next to the Actions tab (top-left of the viewer) there is a
**Metadata** tab. Click it.

You get: browser version, viewport size, test duration, start time,
test ID, the platform it ran on. Boring until the day a test fails
on CI but passes locally — then this tab tells you exactly what
viewport/browser CI used vs your machine. Save yourself the
"works on my machine" argument.

**Try it:** What viewport size did your run use?

---

## Feature 2 — Filter the action list

There is a **funnel icon** at the top-right of the action list panel.
Click it. You get a search/filter input.

Type `expect` — only assertions remain. Type `click` — only clicks.
On a 50-action test this is the difference between scanning a wall
of actions and finding the one you care about in two seconds.

**Try it:** Filter for `expect`. How many assertions did your test
make? (Hint: not just the explicit ones — every implicit auto-wait
shows up too.)

---

## Feature 3 — Network response bodies

You already noticed the **Network** tab at the bottom. Now click an
individual request — for example the `POST /authenticate` from the
Login action.

A side panel opens with **Headers**, **Body**, **Response** tabs.
For an API-heavy app this is gold: the request body shows what
your form actually sent, the response body shows what the server
returned, and the status code tells you whether the failure is
your test or the API.

**Try it:** Find the `POST /authenticate` request and look at its
form data. Did Playwright send `tomsmith` and `SuperSecretPassword!`
exactly?

---

## Feature 4 — Source tab with line highlighting

The bottom panel has a **Source** tab you have probably skipped.
Open it and click any action in the action list. The Source tab
jumps to the line of YOUR test code that produced that action,
with the line highlighted.

This is what lets you "step through" your test post-mortem. Click
each action in order and watch your code light up line by line.

**Try it:** Click the failing `Expect "to_contain_text"` action.
What line in `test_02_intentional_failure.py` is highlighted?

---

## Feature 5 — Pop-out snapshot with full DevTools

Top-right of the snapshot pane there is an icon that looks like a
square with an outgoing arrow. Click it — the snapshot opens in
its own browser tab.

In that tab, right-click anywhere → **Inspect**. You get the full
Chrome DevTools (Elements panel, computed styles, accessibility
tree, console) running on a frozen DOM. Browse the source like
the page is live, except it cannot navigate or change.

**Try it:** Pop out the snapshot from the failing assertion. Open
DevTools, find the `<div id="flash">` element, and read its actual
text content from the Elements panel.

---

## Bonus features worth knowing about

- **Keyboard shortcuts:** `Up` / `Down` arrow keys step through actions.
  No clicking required.
- **Settings gear** (top-right of the whole viewer) toggles things
  like dark mode and what to display in the timeline.
- **The trace is self-contained.** That zip can be emailed, dropped
  into a Slack thread, or attached to a Jira ticket. Whoever opens
  it sees exactly what you saw — no need to reproduce anything.

---

## Things I found on my own

(Fill this in as you explore. Note anything that surprised you.)

-
-
-
