from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # show browser
    page = browser.new_page()

    # Open LinkedIn
    page.goto("https://www.linkedin.com/login")

    # Login (replace with your credentials)
    page.fill("input#username", "asifamjad724@gamil.com")
    page.fill("input#password", "Sigma@1820")
    page.click("button[type=submit]")

    time.sleep(5)

    # Search for Data Science
    page.goto("https://www.linkedin.com/search/results/all/?keywords=Data%20Science")

    time.sleep(10)
    browser.close()