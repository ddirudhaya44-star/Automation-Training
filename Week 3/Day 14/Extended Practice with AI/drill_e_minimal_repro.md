# Drill E — Minimal Repro (15 min)

> Take a failing test and reduce it to the smallest possible
> reproduction. One navigation, one action, one assertion.
> Ask AI why minimal reproductions are the gold standard of
> bug reports.

---

## The principle

A "minimal repro" is the smallest possible test that still
demonstrates the bug. Everything else — login flow, navigation,
data setup, unrelated assertions — gets stripped out.

It is the gold standard of bug reports for three reasons:

1. **It isolates the real cause.** When you remove a step and
   the bug still reproduces, that step was not the cause. When
   you remove a step and the bug goes away, you just found
   something important.

2. **It runs in seconds.** A 50-line test takes 30s to fail.
   A 5-line minimal repro takes 2s. Multiplied across 100
   debugging cycles, that is the difference between debugging
   for an hour and debugging for ten minutes.

3. **It survives sharing.** Minimal repros translate. Hand a
   200-line test full of project-specific helpers to AI or to
   a stranger and they cannot run it. Hand them six lines of
   pure Playwright and they can paste it into their own setup
   and reproduce in 30 seconds.

---

## How to reduce a failing test

Work outside-in. Each pass, ask "if I remove this, does the
bug still reproduce?":

1. **Remove unrelated assertions.** If the test asserts five
   things and only one fails, the other four are noise.

2. **Remove unused setup.** Cookies, mock data, fixture chains
   that the failing line does not actually depend on.

3. **Hard-code the failing state.** Instead of "log in, navigate,
   click three things to get to the broken page", use cookies or
   a direct URL to land on the broken page in one step.

4. **Inline imports and helpers.** Page Objects are great for
   suite organization, terrible for reproductions. For the repro
   itself, write raw Playwright. Whoever opens it should not need
   to read your project's utils to understand the bug.

5. **Strip the docstring and comments.** Or rather, strip
   everything EXCEPT a one-line comment that names the bug. The
   minimal repro is the story; the assertion is the punchline.

The endpoint: ideally **one goto, one or two actions, one
assertion.** Sometimes you cannot get below three actions. That
is fine — minimal does not mean tiny, it means "nothing you can
remove without losing the bug."

---

## A worked example

Original failing test (something realistic, with auth + nav +
multiple checks):

```python
def test_dashboard_after_login_shows_welcome(page: Page):
    # Login flow
    page.goto("https://app.example.com/login")
    page.get_by_label("Email").fill("user@example.com")
    page.get_by_label("Password").fill("hunter2")
    page.get_by_role("button", name="Sign in").click()
    expect(page).to_have_url("https://app.example.com/home")

    # Navigate to dashboard
    page.get_by_role("link", name="Dashboard").click()
    expect(page).to_have_url("https://app.example.com/dashboard")

    # The actual assertion (this is what is failing)
    expect(page.get_by_role("heading", name="Welcome back!")).to_be_visible()

    # Plus three other things this test happens to also check
    expect(page.get_by_text("Last login:")).to_be_visible()
    expect(page.locator(".user-avatar")).to_be_visible()
    expect(page.locator("nav")).to_be_visible()
```

Minimal repro of the SAME bug (heading not appearing on dashboard):

```python
def test_dashboard_welcome_heading(page: Page):
    # Skip the login by injecting the session cookie directly.
    page.context.add_cookies([{
        "name": "session",
        "value": "<known-good-session-token>",
        "domain": "app.example.com",
        "path": "/",
    }])

    page.goto("https://app.example.com/dashboard")
    expect(page.get_by_role("heading", name="Welcome back!")).to_be_visible()
```

Eight lines instead of fifteen. Fails in 2 seconds instead of 30.
Has zero unrelated assertions. Easy to paste into a Slack thread
or a Jira ticket. Easy to hand to AI: "this fails, why?".

---

## Why this matters for AI-assisted debugging

When you ask AI for help with a 50-line test, AI has to read all
50 lines AND your project structure AND guess what is unrelated.
The conversation goes:

> "Could it be the login flow?"
> "No, login works."
> "Could it be the navigation?"
> "No, navigation works."
> "Could it be the cookie?"
> ...

Five turns of guessing. With a minimal repro, the conversation is
one turn:

> "This 8-line test fails on the heading assertion. The heading
> sometimes does not render. What are the likeliest causes?"

AI can give a real answer immediately because there is nothing
else to look at.

The same logic applies when you file a bug ticket, when you ask
a teammate, or when you come back to your own code three months
later. **The smaller the repro, the cheaper the conversation.**

---

## The drill, in one sentence

Take any failing test you have on disk (Tasks 2, 5, or one of
Drill B's three failures BEFORE we fix them). Try to cut it in
half without losing the failure. Then cut it in half again. Stop
when removing one more line makes the bug disappear. **That is
the minimal repro.**
