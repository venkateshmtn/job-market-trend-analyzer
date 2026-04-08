import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
import requests
from bs4 import BeautifulSoup
import logging
from utils.logger import setup_logger

setup_logger()

class BaseScrapper:

    def fetch_page(self, url):
        try:
            headers={
                "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
                "Accept-Language":"en-US,en;q=0.9"
            }

            response=requests.get(url, headers=headers, timeout=10, verify=False)
            print("Status Code:",response.status_code)
            print("Response Length:",len(response.text))

            response.raise_for_status()

            logging.info(f"Successfully fetched :{url}")
            soup = BeautifulSoup(response.text, "html.parser")
            print("Soup Created:", soup is not None)
            return soup
        
        except requests.exceptions.RequestException as e:
            logging.error(f"Error fectching page: {e}")
            print("Error:", e)
            return None