from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import gspread
from google.oauth2.service_account import Credentials
import re
import time
import os

class WebScraper:
    def __init__(self):
        self.setup_google_sheets()

    def setup_google_sheets(self):
        scope = ['https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive']

        creds = Credentials.from_service_account_file(
            '../google_auth/credentials.json', scopes=scope)
        self.gc = gspread.authorize(creds)

    def setup_driver(self, browser='chrome'):
        if browser == 'chrome':
            driver_path = os.path.join(os.path.dirname(__file__), '../drivers/chromedriver')
            service = Service(driver_path)
            options = webdriver.ChromeOptions()
            options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            return webdriver.Chrome(service=service, options=options)

    def scrape_website(self, url, options):
        driver = self.setup_driver()
        scraped_data = []

        try:
            driver.get(url)
            time.sleep(3)

            soup = BeautifulSoup(driver.page_source, 'html.parser')

            if options['text']:
                texts = [p.get_text().strip() for p in soup.find_all(['p', 'h1', 'h2', 'h3'])]
                for text in texts[:10]:  # Limit to first 10
                    if text:
                        scraped_data.append(['Text', text])

            if options['links']:
                links = soup.find_all('a', href=True)
                for link in links[:10]:
                    scraped_data.append(['Link', link.get('href'), link.get_text().strip()])

            if options['images']:
                images = soup.find_all('img', src=True)
                for img in images[:10]:
                    scraped_data.append(['Image', img.get('src')])

        finally:
            driver.quit()

        return scraped_data

    def save_to_sheet(self, sheet_url, data):
        sheet_id = re.search(r'/spreadsheets/d/([a-zA-Z0-9-_]+)', sheet_url).group(1)
        sheet = self.gc.open_by_key(sheet_id).sheet1

        # Clear existing data and add headers
        sheet.clear()
        sheet.append_row(['Type', 'Content', 'Additional Info'])

        # Add scraped data
        for row in data:
            sheet.append_row(row)

    def scrape_and_save(self, website_url, sheet_url, options):
        data = self.scrape_website(website_url, options)
        self.save_to_sheet(sheet_url, data)
        return len(data)
