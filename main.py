from playwright.sync_api import sync_playwright
import pyperclip
from regex_funcs import email_match, phone_number_match

url = input("Enter website url: ")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(url)

    page_text = page.inner_text("body")
    pyperclip.copy(page_text)
    text = pyperclip.paste()
    browser.close()

    matches: list = email_match.email_matches(text)
    phone_nos: list = phone_number_match.phone_no_matches(text)

    for item in phone_nos:
        matches.append(item)

    if len(matches):
        with open("matches.txt", "w") as f:
            for match in matches:
                print(f"{match}\n")
                f.write(f"{match}\n")
    else:
        print("The program found no email or phone number matches")
