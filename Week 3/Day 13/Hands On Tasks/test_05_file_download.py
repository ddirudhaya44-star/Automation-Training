"""
Task 5 — /download  (file download via expect_download)

Click a download link, save the file into a temp dir, assert it exists
with non-zero size.

Same "expect the event, then trigger it" pattern as new tabs in Task 1.
The listener is armed BEFORE the click; the click triggers the download;
`download_info.value` gives us the Download object once the browser
finishes pulling the bytes.

The assertion uses plain `assert`, not `expect()`. The file is a Path on
disk, not a DOM node — there is nothing to poll, so no retry-based
matcher is needed.
"""

from playwright.sync_api import Page


def test_download_saves_file_with_nonzero_size(page: Page, tmp_path):
    page.goto("https://the-internet.herokuapp.com/download")

    # The page lists files; we grab the first link inside the download box.
    # Its text is the filename, e.g. "some-file.txt". We don't pick by name
    # because herokuapp's file list rotates as people use the page.
    with page.expect_download() as download_info:
        page.locator(".example a").first.click()

    download = download_info.value

    # `suggested_filename` is what the server told the browser to call the
    # file. Saving with that name keeps the test honest about what a real
    # user would see in their Downloads folder.
    target = tmp_path / download.suggested_filename
    download.save_as(target)

    assert target.exists()
    assert target.stat().st_size > 0
