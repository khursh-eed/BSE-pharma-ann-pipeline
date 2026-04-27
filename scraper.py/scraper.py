import sqlite3
from datetime import datetime

import requests
import time
import random

url = "https://api.bseindia.com/BseIndiaAPI/api/AnnSubCategoryGetData/w"

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "Referer": "https://www.bseindia.com/corporates/ann",
    "Accept": "application/json, text/plain, */*"
}

companies = {
    "Sun Pharma": "524715",
    "Dr Reddy": "500124",
    "Cipla": "500087",
    "Aurobindo Pharma": "532215",
    "Lupin": "500257",
    "Torrent Pharma": "500420",
    "Alkem": "539523",
    "Ipca": "524494"
}

all_data = []
from calendar import monthrange

conn = sqlite3.connect("bse_pharma_announcements.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS announcements (
    announcement_id TEXT PRIMARY KEY,
    company_name TEXT,
    scrip_code TEXT,
    announced_at TEXT,
    headline TEXT,
    category TEXT,
    subcategory TEXT,
    has_attachment INTEGER,
    scraped_at TEXT
)
""")

conn.commit()

for company, scrip_code in companies.items():
    print(f"\nScraping {company}...")

    for year in range(2019, 2022):
        for month in range(1, 13):

            last_day = monthrange(year, month)[1]

            start_date = f"{year}{month:02d}01"
            end_date = f"{year}{month:02d}{last_day}"

            params = {
                "pageno": 1,
                "strCat": -1,
                "strPrevDate": start_date,
                "strToDate": end_date,
                "strSearch": "P",
                "strType": "C",
                "strScrip": scrip_code,
                "subcategory": -1
            }

            try:
                response = requests.get(url, headers=headers, params=params)
                data = response.json()

                records = data.get("Table", [])

                print(f"{company} | {start_date} → {len(records)}")

                # add company name into each record
                for r in records:
                    try:
                        announcement_id = r.get("NEWSID")
                        headline = r.get("NEWSSUB", "").strip()
                        category = r.get("CATEGORYNAME", "")
                        subcategory = r.get("SUBCATNAME", "")
                        announced_at = r.get("NEWS_DT", "")
                        attachment = r.get("ATTACHMENTNAME")

                        has_attachment = 1 if attachment else 0

                        cursor.execute("""
                        INSERT OR IGNORE INTO announcements VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """, (
                            announcement_id,
                            company,
                            scrip_code,
                            announced_at,
                            headline,
                            category,
                            subcategory,
                            has_attachment,
                            datetime.now().isoformat()
                        ))

                    except Exception as e:
                        print("Insert error:", e)

                conn.commit()

            except Exception as e:
                print("Error:", e)

            time.sleep(random.uniform(2, 4))  
            # IMPORTANT

cursor.execute("SELECT COUNT(*) FROM announcements")
print("Rows in DB:", cursor.fetchone()[0])

conn.close()



