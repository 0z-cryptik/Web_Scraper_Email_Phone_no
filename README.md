## Email and Phone Number Web Scraper
This is a web scraper that can visit any webpage and scrape the emails and phone numbers on the page

### How it works
* The program prompts the user for a website/webpage link
* Then it visits the webpage and copies all its text content
* It then runs the text through regex patterns that matches emails and phone numbers
* It stores the extracted email and phone numbers(if any) in a "matches.txt" file 

### To run the code
* Install the requirements and playwright files
```bash
    pip install -r requirements.txt
    playwright install
```
* Run the code
```bash
    python main.py
```