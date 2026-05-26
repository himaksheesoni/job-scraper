from playwright.sync_api import sync_playwright
import time
import pandas as pd

def scrape_indeed():
    jobs = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        url = "https://in.indeed.com/jobs?q=driver&l=India"
        page.goto(url, timeout=60000)

        time.sleep(6)

        # Scroll to load jobs
        for _ in range(8):
            page.mouse.wheel(0, 1500)
            time.sleep(1)

        cards = page.query_selector_all("div.job_seen_beacon")

        print(f"Found {len(cards)} jobs")

        for card in cards:
            try:
                title_el = card.query_selector("h2 span")
                title = title_el.inner_text() if title_el else ""

                company_el = card.query_selector(".companyName")
                company = company_el.inner_text() if company_el else ""

                location_el = card.query_selector(".companyLocation")
                location = location_el.inner_text() if location_el else ""

                salary_el = card.query_selector(".salary-snippet")
                salary = salary_el.inner_text() if salary_el else "Not Disclosed"

                link_el = card.query_selector("a")
                link = ""
                if link_el:
                    href = link_el.get_attribute("href")
                    if href:
                        link = "https://in.indeed.com" + href

                if not title:
                    continue

                jobs.append({
                    "Job Title": title,
                    "Company Name": company,
                    "Location": location,
                    "Salary": salary,
                    "Apply Link": link,
                    "Posted Date": "",
                    "Source": "Indeed"
                })

            except Exception as e:
                print("Error:", e)

        browser.close()

    return jobs


def save(jobs):
    df = pd.DataFrame(jobs)
    df.to_json("indeed_jobs.json", orient="records", indent=2)
    df.to_csv("indeed_jobs.csv", index=False)
    df.to_excel("indeed_jobs.xlsx", index=False)
    print(f"Saved {len(df)} Indeed jobs")


if __name__ == "__main__":
    save(scrape_indeed())