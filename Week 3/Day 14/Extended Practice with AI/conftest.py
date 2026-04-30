"""
Drill D — Console error listener as a global fixture.

This conftest auto-attaches a console listener to every test in this
folder. It COLLECTS errors and prints them after each test — but does
NOT auto-fail.

------------------------------------------------------------------
Why "report, don't fail" by default
------------------------------------------------------------------

Most apps emit console noise from third-party scripts (analytics,
fonts, ads). Auto-failing on every console.error would turn your
suite red overnight. The right first move is:

  1. SEE what fires across your suite.
  2. Triage signal vs noise.
  3. THEN decide what to actually fail on.

------------------------------------------------------------------
Three modes you can flip to after triage
------------------------------------------------------------------

1. STRICT (pageerror only)
   Only fail on uncaught JS exceptions. Ignore console.error
   entirely. Lowest noise, catches the worst class of bugs.

2. ALLOWLIST (filter known-good patterns)
   Keep both listeners, but skip messages matching known noise:

       SKIP_PATTERNS = ["analytics.example.com", "ERR_NAME_NOT_RESOLVED"]
       def on_console(msg):
           if msg.type != "error": return
           if any(p in msg.text for p in SKIP_PATTERNS): return
           errors.append(...)

3. HARD ASSERT
   Once your noise floor is at zero, fail any test that catches
   anything:
       assert errors == [], f"console errors: {errors}"

This conftest stays in REPORT mode. Read the output, then choose.

------------------------------------------------------------------
Scope
------------------------------------------------------------------

This conftest only applies to tests in THIS folder. To apply
globally to your Hands On Tasks tests too, lift it up one level
to Day_14/conftest.py.
"""

import pytest


@pytest.fixture(autouse=True)
def capture_console_errors(page, request):
    errors: list[tuple[str, str]] = []

    def on_pageerror(exc):
        errors.append(("pageerror", str(exc)))

    def on_console(msg):
        if msg.type == "error":
            errors.append(("console.error", msg.text))

    # Listeners must register BEFORE any navigation happens. The
    # autouse fixture runs before the test body, so we are early.
    page.on("pageerror", on_pageerror)
    page.on("console", on_console)

    yield errors

    # After the test runs, print whatever we caught. Use pytest -s
    # to see this output (otherwise pytest swallows print).
    if errors:
        print(f"\n[{request.node.name}] {len(errors)} console signal(s) caught:")
        for kind, text in errors:
            display = text if len(text) < 160 else text[:157] + "..."
            print(f"  {kind}: {display}")
