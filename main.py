from playwright.sync_api import sync_playwright
from regex_funcs import email_match, phone_number_match
import sys
from urllib.parse import urlparse

url = input("> Enter website url (in this format 'https://website.com'): ")
if not url:
    print("Error: URL cannot be empty")
    sys.exit(1)

valid_url = urlparse(url)
if not valid_url.scheme or not valid_url.netloc:
    print("Error: invalid URL")
    sys.exit(1)

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    try:
        page.goto(url)
        text = page.inner_text("body")
    except Exception as e:
        print(f"Error: could not open the website.\nERROR DETAILS:{e}")
        browser.close()
        sys.exit(1)
    finally:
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
