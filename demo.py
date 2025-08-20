from playwright.sync_api import sync_playwright
import pyperclip

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://cardtonic.com")

    page_text = page.inner_text("body")
    pyperclip.copy(page_text)
    
    browser.close()

