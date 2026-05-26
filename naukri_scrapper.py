from playwright.sync_api import sync_playwright
import time
import pandas as pd

def scrape_naukri():
    jobs = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.naukri.com/jobs-in-india", timeout=60000)

        time.sleep(6)

        # Scroll
        for _ in range(8):
            page.mouse.wheel(0, 1500)
            time.sleep(1)

        cards = page.query_selector_all("div.srp-jobtuple-wrapper")

        print(f"Found {len(cards)} jobs")

        for card in cards:
            try:
                title_el = card.query_selector("a.title")
                title = title_el.inner_text() if title_el else ""

                company_el = card.query_selector("a.comp-name")
                company = company_el.inner_text() if company_el else ""

                location_el = card.query_selector(".locWdth")
                location = location_el.inner_text() if location_el else ""

                salary_el = card.query_selector(".sal-wrap")
                salary = salary_el.inner_text() if salary_el else "Not Disclosed"

                link = ""
                if title_el:
                    href = title_el.get_attribute("href")
                    if href:
                        link = href

                if not title:
                    continue

                jobs.append({
                    "Job Title": title,
                    "Company Name": company,
                    "Location": location,
                    "Salary": salary,
                    "Apply Link": link,
                    "Posted Date": "",
                    "Source": "Naukri"
                })

            except Exception as e:
                print("Error:", e)

        browser.close()

    return jobs


def save(jobs):
    df = pd.DataFrame(jobs)
    df.to_json("naukri_jobs.json", orient="records", indent=2)
    df.to_csv("naukri_jobs.csv", index=False)
    df.to_excel("naukri_jobs.xlsx", index=False)
    print(f"Saved {len(df)} Naukri jobs")


if __name__ == "__main__":
    save(scrape_naukri())