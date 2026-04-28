"""
Drill D — Load State Comparison.

Same navigation test, three different waiting strategies. Run each
function five times via the Testing panel, record the runtimes,
then decide which one you would actually keep.

Target page is practicetestautomation.com because it loads third-party
trackers and images — that makes "networkidle" measurably slower than
"domcontentloaded", which makes the differences visible. On a perfectly
static page, all three would be roughly the same.

Predicted ordering (fastest to slowest):
    1. test_no_explicit_wait       — page.goto already waits for "load"
    2. test_dom_content_loaded     — usually a no-op on top of goto
    3. test_network_idle           — must wait 500ms of zero traffic

Recording sheet:
                            run 1   run 2   run 3   run 4   run 5   avg
    no_explicit_wait        _____   _____   _____   _____   _____   _____
    dom_content_loaded      _____   _____   _____   _____   _____   _____
    network_idle            _____   _____   _____   _____   _____   _____

Verdict heuristic:
- If the heading appears and your assertion is about the heading,
  you don't need any explicit load-state wait — auto-wait + expect()
  already handles it.
- domcontentloaded is rarely the right answer. It's fired before JS runs.
- networkidle is the most expensive and the most likely to never fire
  on apps that poll the server. Reach for it only when the page genuinely
  settles AND you have no specific element to assert on.

The "right" answer for this drill is almost always #1 — no explicit wait.
"""

from playwright.sync_api import Page, expect

URL = "https://practicetestautomation.com/practice-test-login/"


def test_no_explicit_wait(page: Page):
    page.goto(URL)
    expect(page.get_by_role("heading", name="Test Login")).to_be_visible()


def test_dom_content_loaded(page: Page):
    page.goto(URL)
    page.wait_for_load_state("domcontentloaded")
    expect(page.get_by_role("heading", name="Test Login")).to_be_visible()


def test_network_idle(page: Page):
    page.goto(URL)
    page.wait_for_load_state("networkidle")
    expect(page.get_by_role("heading", name="Test Login")).to_be_visible()
