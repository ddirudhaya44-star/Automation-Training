"""
Task 6 — /iframe  (TinyMCE editor inside an iframe)

Enter the iframe via frame_locator, replace the editor's content, assert
the new text.

An iframe is a separate document. Locators on the parent `page` cannot
see inside it. You must call `page.frame_locator(<css>)` first, which
returns a FrameLocator scoped to the iframe's own DOM. From there,
ordinary locators work as usual.

The Ctrl+A is defensive — TinyMCE pre-fills the editor with placeholder
text, and `fill()` on a contenteditable element does not always clear
existing content the way it does on <input>/<textarea>. Selecting all
first guarantees the fill replaces rather than appends.
"""

from playwright.sync_api import Page, expect


def test_iframe_editor_replaces_content(page: Page):
    page.goto("https://the-internet.herokuapp.com/iframe")

    # Step into the iframe. Everything chained off `frame` runs against
    # the iframe's DOM, not the parent page's.
    frame = page.frame_locator("#mce_0_ifr")
    editor = frame.locator("#tinymce")

    editor.click()
    page.keyboard.press("Control+A")  # select all so fill() replaces
    editor.fill("new content")

    expect(editor).to_have_text("new content")
