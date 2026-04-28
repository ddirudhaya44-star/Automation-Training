# Prompt 05 — Diagnosing Intermittent CI Failures

> **Prompt:** "My CI pipeline fails intermittently on a test that always passes locally. I already added a 5-second sleep and it still fails sometimes. What should I actually be investigating?"

---

The 5-second sleep is the giveaway — it has already proven the problem is not *just* timing. If a sleep big enough to slow the suite down does not fix it, you have a *different* bug, and the sleep is masking it.

Here is the order to investigate.

---

## 1. Read the actual failure — don't skim it

Not "the test failed at line 42." What does Playwright say *at* line 42?

- **"Element not visible"** → an element is there but hidden, or covered by an overlay
- **"Expected text to contain X, got Y"** → the page rendered, but the data is wrong
- **"Navigation timeout exceeded"** → a redirect or load never completed
- **"Locator resolved to N elements"** → strict-mode violation; locator is too loose

Each error points at a different root cause. The exact message is the most valuable artifact you have.

---

## 2. Look at the trace, not the log

Run the failing test in CI with tracing on:

```bash
pytest --tracing on-first-retry
```

Open the trace in Playwright Trace Viewer. You see, frame by frame: the DOM at the moment of failure, the network requests, the console output. 90% of "mystery flakes" become obvious in 30 seconds with a trace. *(Day 14 covers this in depth.)*

---

## 3. Compare the environment

CI is not your laptop. Things that commonly differ:

| Difference | Symptom it causes |
|------------|-------------------|
| Viewport size (CI default vs your monitor) | Button off-screen, "not visible" failures |
| Browser / OS (Linux CI vs Windows local) | Font metrics shift, `stable` check fails on animations |
| Concurrency (pytest-xdist) | Tests collide on shared data, login sessions |
| Time zone / locale | "Today" labels, date pickers, currency formatting |
| Network latency | Assertions that *just* passed locally now miss |
| Headless vs headed | Subtle render differences, different default sizes |

---

## 4. Hunt for shared state

If different tests touch the same database row, the same logged-in user, or the same uploaded file — they will collide on parallel runs in unpredictable ways.

**Tell-tale symptom:** failure rate goes up as the suite grows. Early in the project everything passed; now that there are 200 tests, three fail every run, but it's a different three each time.

**Fix:** each test creates its own data. Fixtures, unique IDs, isolated accounts.

---

## 5. Look at the *timing* of the failure, not just the duration

Patterns reveal causes:

- **"Fails 1 in 20 runs, randomly"** → race condition or flaky network
- **"Fails every Tuesday at 6pm"** → a scheduled job is racing your test
- **"Fails on Mondays"** → cold cache, weekend deploy left bad state
- **"Fails after a deploy"** → real bug, the deploy broke something

A failure log without timestamps is half a clue.

---

## 6. Reproduce 50 times locally with the CI invocation

```bash
pytest path/to/test_x.py --count=50
```

(Requires `pytest-repeat`.)

- Still passes 50/50 locally but fails in CI → the **environment** is the variable, investigate CI
- Fails locally too once you crank up the count → it's the **test**, investigate the code

---

## 7. Capture evidence on failure

A screenshot and a video from the failing CI run vs a passing one is worth a thousand log lines. *(Day 14 will cover automatic capture on failure.)*

---

## The discipline

> Adding a sleep to a flaky test is like turning the volume up on a song you don't like — it doesn't fix anything, it just changes when you notice the problem.

Diagnose the *real* cause first. The sleep, if you ever need one, is a last resort — and you almost never do.
