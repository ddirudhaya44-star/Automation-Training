# from playwright.sync_api import sync_playwright   # load the toolbox

# with sync_playwright() as p:                       # start Playwright, auto-cleanup
#     browser = p.chromium.launch(headless=True)    # open Chrome
#     page = browser.new_page()                      # open a new tab
#     page.goto("https://bbc.com")               # navigate to URL
#     print(page.title())                            # read and print the page title
#     page.screenshot(path="out.png")
#     browser.close()                                # shut the browser down

from playwright.sync_api import sync_playwright        # load the toolbox

with sync_playwright() as p:                           # start Playwright, auto-cleanup
    browser = p.chromium.launch(headless=False)        # open Chrome
    page = browser.new_page()                          # open a new tab
    page.goto("https://wikipedia.org")                 # navigate to first page
    page.screenshot(path="screenshot_01.png")          # take first screenshot
    page.get_by_role("link", name="English").click()   # click English link
    page.wait_for_load_state("networkidle")            # wait for second page to load
    page.screenshot(path="screenshot_02.png")          # take second screenshot
    print("Page 1 done, Page 2 done")                  # confirm both done
    browser.close()                                    # shut the browser down

    from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless="False")
    page = browser.new_page()
    page.goto("https://example.com")
    print(page.title())
    browser.close()