"""
Task 4 — /upload  (file upload via set_input_files)

Create a throwaway file on disk, point the file input at it, click Upload,
assert the page echoes the filename back.

Two big ideas in this test:

1. NEVER click the "Choose File" button. That opens the OS-level file
   picker, which Playwright cannot drive. Use `set_input_files()` on the
   <input type="file"> directly — it sets the file as if the user had
   already picked it.

2. `tmp_path` is a pytest built-in fixture. Add it to the test signature
   and pytest hands you a fresh empty directory, auto-deleted after the
   test. Perfect for throwaway files like this one.
"""

from playwright.sync_api import Page, expect


def test_file_upload_echoes_filename(page: Page, tmp_path):
    # Build a sample file in the temp dir. Content does not matter for this
    # page — herokuapp only echoes the filename, not the content.
    sample = tmp_path / "notes.txt"
    sample.write_text("hello world")

    page.goto("https://the-internet.herokuapp.com/upload")

    # Set the file directly on the input. No click on "Choose File".
    page.locator("#file-upload").set_input_files(str(sample))

    page.get_by_role("button", name="Upload").click()

    expect(page.locator("#uploaded-files")).to_have_text("notes.txt")
