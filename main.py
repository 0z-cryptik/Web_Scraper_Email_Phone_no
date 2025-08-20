from playwright.sync_api import sync_playwright
import pyperclip
from regex_funcs import email_match

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://cardtonic.com")

    page_text = page.inner_text("body")
    pyperclip.copy(page_text)

    matches: list = email_match.email_matches(pyperclip.paste())

    print(matches)

    browser.close()

