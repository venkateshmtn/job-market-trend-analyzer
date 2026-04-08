"""
from scraper.base_scraper import BaseScrapper

def test_scraper():
    url="https://example.com"

    scraper = BaseScrapper()
    soup = scraper.fetch_page(url)

    if soup:
        if soup.title:
            print("Page Title:", soup.title.text)
        else:
            print("Page fetched but no title found")
    else:
        print("Failed to fetch page")

if __name__ == "__main__":
    test_scraper()
"""
from scraper.indeed_scraper import IndeedScraper
from parser.skill_parser import SkillExtractor
from database.db_setup import init_db
from database.db_insert import save_jobs

def run():
    scraper = IndeedScraper()
    extractor = SkillExtractor()

    init_db()

    raw_jobs = scraper.scrape_jobs()

    processed_jobs = []

    

    for job in raw_jobs:
        skills=extractor.extract_skills(job["description"])

        processed_jobs.append({
            "title":job["title"],
            "company":job["company"],
            "skills":skills
        }
        )
    save_jobs(processed_jobs)
    
    print(f"\nSaved {len(processed_jobs)} jobs to database")

if __name__ == "__main__":
    run()
