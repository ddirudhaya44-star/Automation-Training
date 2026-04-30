# Prompt 01 — What a Playwright trace file contains

> Explain what a Playwright trace file contains. What can I see in it that I cannot see in a screenshot alone?

---

## The one-line answer

A screenshot is one pixel grid frozen at one moment. A trace is every
pixel grid PLUS everything Playwright was doing around them — actions,
DOM, network, console, source — all linked to a single timeline you
can scrub through.

---

## What is actually inside `trace.zip`

If you renamed it to `trace.zip.bak` and unzipped it manually, you'd
find this kind of stuff:

- **`trace.trace`** and **`trace.network`** — the structured event log:
  every Playwright action with timing, every network request and
  response, every console message, every DOM change
- **`*.html`** — DOM snapshots at every action. Two per action:
  one BEFORE the action, one AFTER. These are real, complete HTML
  documents you can replay
- **`*.png`** — screenshots captured automatically at key moments
- **`resources/`** — fonts, CSS, images, JS that the snapshots need
  to render correctly when you reopen them later
- **Source code of the test itself**, so the viewer can highlight
  which line each action came from

The viewer command `playwright show-trace` is what stitches that pile
of files into the timeline + actions panel + snapshot pane you have
been using all day.

---

## What you can see in a trace that you can't see in a screenshot

| Question | Screenshot | Trace |
|---|---|---|
| What did the page look like at THIS exact step? | Only the final moment | Every single moment |
| What was the DOM here? Can I run a locator against it? | No — pixels only | Yes — frozen DOM, fully queryable |
| What network request fired when I clicked Login? | Invisible | Full POST body, response, status, timing |
| Did anything go to the JavaScript console? | Invisible | Every log, error, warning |
| What action was Playwright executing right then? | Inferred | Listed explicitly with timing |
| Expected text vs actual text on a failed assertion? | Actual only | Both, side by side |
| How long did each step take? | Total only | Per-action milliseconds |
| Where in my test code is this happening? | No idea | Source tab highlights the line |

---

## The move you actually used today (Task 3)

You typed `text=Welcome back, tomsmith!` into the Locator tab against
Task 2's failing snapshot. The viewer returned **0 matches**. In about
five seconds that single result proved three things at once:

1. The text was not on the page at the moment of failure.
2. The app was healthy — it had rendered the correct flash banner.
3. The test had the wrong expectation.

A screenshot would have shown you the page. The trace let you
**interrogate** it. That is the difference, distilled.

---

## When a screenshot is actually enough

Traces are heavier (hundreds of KB to a few MB) and slow the run
slightly. Don't reach for them when a screenshot would do:

- "Did it look right at the end?" — screenshot is enough.
- Sharing a visual bug with a non-engineer — screenshot is friendlier.
- Python-level errors (`NameError`, `ImportError`, `SyntaxError`) —
  the trace cannot help here because the test never reached the
  browser. Your `name=tomsmith` quote-less mishap on Task 1 was
  exactly this kind. Tier 1 alone solved it in seconds.

For every failure where Playwright actually ran code in a browser
and something went wrong, the trace is the answer. Default to
`--tracing=retain-on-failure` in CI and you will almost never wish
you had more evidence.
