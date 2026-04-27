import sqlite3
from datetime import datetime
from dateutil import parser
import re
# connecting to db
conn = sqlite3.connect("bse_pharma_announcements.db")
cursor = conn.cursor()
print("Connected to db")
# adding new cols
columns = [
    "announced_date TEXT",
    "year INTEGER",
    "month INTEGER",
    "quarter TEXT",
    "covid_period TEXT",
    "headline_word_count INTEGER"
]

for col in columns:
    try:
        cursor.execute(f"ALTER TABLE announcements ADD COLUMN {col}")
    except:
        pass  # column already exists

conn.commit()

# cleanign func
def clean_date(date_str):
    try:
        date_str = re.sub(r'\s+', ' ', date_str).strip()
        dt = parser.parse(date_str)

        # filter only valid years
        if dt.year not in [2019, 2020, 2021]:
            return None

        return dt
    except:
        return None
    
# processing all rows
cursor.execute("SELECT announcement_id, announced_at, headline, category FROM announcements")
rows = cursor.fetchall()

for row in rows:
    announcement_id, announced_at, headline, category = row

    dt = clean_date(announced_at)
    if not dt:
        continue
    # print("cleaned data")

    announced_date = dt.date().isoformat()
    year = dt.year
    month = dt.month

    # quarter
    q = (month - 1) // 3 + 1
    quarter = f"Q{q} {year}"

    # covid period
    if dt < datetime(2020, 3, 1):
        covid_period = "Pre-COVID"
    elif dt.year == 2020:
        covid_period = "During-COVID"
    else:
        covid_period = "Post-COVID"

    # headline word count
    word_count = len(headline.split()) if headline else 0

    # print("updating announcements")

    cursor.execute("""
    UPDATE announcements
    SET announced_date=?, year=?, month=?, quarter=?, covid_period=?, headline_word_count=?
    WHERE announcement_id=?
    """, (
        announced_date,
        year,
        month,
        quarter,
        covid_period,
        word_count,
        announcement_id
    ))

conn.commit()

# cat norm
def normalize_category(cat):
    if not cat:
        return "Other"

    cat = cat.lower()

    if "board" in cat:
        return "Board Meeting"
    elif "financial" in cat or "result" in cat:
        return "Financial Results"
    elif "agm" in cat or "egm" in cat:
        return "AGM/EGM"
    elif "insider" in cat:
        return "Insider Trading"
    elif "shareholding" in cat:
        return "Shareholding"
    elif "trading window" in cat:
        return "Trading Window"
    elif "update" in cat:
        return "Company Update"
    else:
        return "Other"
    
cursor.execute("SELECT announcement_id, category FROM announcements")
rows = cursor.fetchall()

for announcement_id, category in rows:
    new_cat = normalize_category(category)

    

    cursor.execute("""
    UPDATE announcements SET category=? WHERE announcement_id=?
    """, (new_cat, announcement_id))

print("Normalised category")

conn.commit()
conn.close()