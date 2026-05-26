from naukri_scrapper import scrape_naukri
from indeed_scrapper import scrape_indeed
import pandas as pd

print("\nRunning Naukri Scraper...")
naukri_jobs = scrape_naukri()

print("\nRunning Indeed Scraper...")
indeed_jobs = scrape_indeed()

all_jobs = naukri_jobs + indeed_jobs

df = pd.DataFrame(all_jobs)

df.to_json("all_jobs.json", orient="records", indent=2)
df.to_csv("all_jobs.csv", index=False)
df.to_excel("all_jobs.xlsx", index=False)

print(f"\nTOTAL JOBS COLLECTED: {len(df)}")