import requests
from scraper.base_scraper import BaseScrapper
import logging

class IndeedScraper(BaseScrapper):

    def scrape_jobs(self):
        url = "https://remotive.com/api/remote-jobs"


        jobs = []
        
        
        response = requests.get(url)
        print("Status code", response.status_code)

        data = response.json()

        print("Total jobs from API:", len(data.get("jobs", [])))

        for job in data.get("jobs",[]):
            jobs.append({
                "title":job.get("title",""),
                "company":job.get("company_name",""),
                "description":job.get("description","").lower()
            })

        return jobs

           

                  
        
      


