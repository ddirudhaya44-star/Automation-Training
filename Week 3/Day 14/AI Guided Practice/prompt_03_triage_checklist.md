# Prompt 03 — Triage checklist for a failing Playwright test

> Give me a triage checklist for debugging a failing Playwright test
> in strict order. I want to stop guessing and start reading evidence.

---

## The discipline

When a test fails, work through this list **in order**. Do not skip
ahead. Do not start guessing. Do not paste the test file at AI and
ask "why is it failing?" — that is the worst possible first move,
because neither of you has any evidence yet.

---

## The checklist

### 1. Read the failure message

Pull out three things:
- **Test name** (which test failed)
- **Locator/expectation** (what Playwright was waiting for)
- **Reality** (what actually happened — `not found`, `timeout`,
  `expected X received Y`, etc.)

Read the line number — it points to where the failure happened.
If the message is a Python error (`NameError`, `ImportError`,
`SyntaxError`), STOP HERE. The trace cannot help with these and
you have everything you need.

### 2. Open the screenshot

`--screenshot=only-on-failure` saves one PNG per failed test.
Look at it for ten seconds. Ask:
- Was the element really not there?
- Was it covered by something (modal, banner, cookie wall)?
- Was the page even on the URL you expected?

Often the answer is obvious from one glance.

### 3. Open the trace

`--tracing=retain-on-failure` saves a `trace.zip` per failed test.
Open it with `playwright show-trace <path>`. In the action list:
- Click the failing action — it will be marked red
- Read the call log on the right (`Errors` tab) for expected vs actual
- Click backward through earlier actions: did the previous step
  actually do what you thought it did?

The DOM snapshot pane shows the page exactly as it was at the
moment of failure. Use the Locator tab to test selectors against
the frozen DOM.

### 4. Check the Console and Network tabs in the trace

Look for **red** entries. Two questions:
- Is there a JavaScript error from the app at the moment of failure?
- Did a critical network request fail or return an error code?

If yes to either, the app may genuinely be broken — not your test.
But also check: would I see this same red entry on a passing run?
If yes, it is environmental noise and not the cause.

### 5. Re-read the test code

With everything from steps 1-4 in your head, re-read the test:
- Does the locator actually match what is on the page?
- Are you asserting on the correct text / URL / value?
- Are listeners registered BEFORE the action that triggers them?
- Are you waiting on the right state, or asserting before the
  page has finished rendering?

### 6. Only NOW form a hypothesis

You have the message, the screenshot, the trace, the network and
console state, and a fresh re-read of the code. NOW you can guess
intelligently — and now is also when AI is genuinely useful,
because you can hand over evidence instead of just symptoms.

---

## Why this order

Each step is **cheaper** than the next:

| Step | Time cost | Skip rate |
|---|---|---|
| 1 — failure message | seconds | never skip |
| 2 — screenshot | seconds | rarely skip |
| 3 — trace | a minute | skip if 1+2 already solved it |
| 4 — console/network | a minute | skip if app is clearly fine |
| 5 — re-read code | a few minutes | last resort |
| 6 — hypothesis | as long as it takes | only after 1-5 |

Going in order means you spend the least possible time on each
failure. People who skip to step 6 first regularly burn 30 minutes
guessing when the answer was in step 1.

---

## The anti-pattern

> "Help, my test is failing! Here's the test code, what's wrong?"

This is the bad first message — to AI, to your team, to yourself.
You have no evidence. You are asking someone else to do triage you
have not done.

The good version:

> "My test failed at line 23. The failure says
> `expected '#flash' to contain 'Welcome' but page text is
> 'You logged into a secure area!'`. The trace snapshot shows
> the secure page is rendering correctly. I think the test
> assertion is wrong — can you help me confirm?"

That is a triaged failure. AI can give you a real answer in one
turn instead of guessing at four.
