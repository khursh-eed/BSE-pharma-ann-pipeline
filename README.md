# BSE Pharma Announcements Data Pipeline

## Overview

This project builds an end-to-end data pipeline to extract, clean, and analyze corporate announcements from BSE India for 8 pharmaceutical companies (2019–2021).

The pipeline consists of:

1. Data acquisition via reverse-engineered BSE API
2. Data cleaning and normalization
3. Structured storage in SQLite
4. LLM-based comparative analysis

---

## Tech Stack

* Python
* Requests (API calls)
* SQLite
* Pandas
* Ollama (LLM - llama3)

---

## How to Run

### 1. Install dependencies

pip install -r requirements.txt
and install Ollama separately from https://ollama.com

---

### 2. Run scraper

python scraper/scraper.py

---

### 3. Clean data

python pipeline/cleaner.py

---

### 4. Validate data

python pipeline/validate.py

---

### 5. Run analysis (LLM)

Make sure Ollama is running:
ollama run llama3

Then:
python analysis/analyzer.py

---

## Data Summary

* Total rows: ~3665
* Companies: 8
* Time period: 2019–2021

---

## Validation Results


Total rows: 3665

Rows per company:
('Alkem', 255)
('Aurobindo Pharma', 810)
('Cipla', 488)
('Dr Reddy', 480)
('Ipca', 290)
('Lupin', 493)
('Sun Pharma', 513)
('Torrent Pharma', 336)

Rows per year:
(2019, 1289)
(2020, 1165)
(2021, 1211)

NULL checks:
announced_at NULL: 0
category NULL: 0
headline NULL: 0

Date range:
('2019-01-02T11:52:54', '2021-12-31T16:10:22.597')

Category distribution:
('Company Update', 2486)
('Other', 480)
('Insider Trading', 252)
('AGM/EGM', 160)
('Financial Results', 151)
('Board Meeting', 136)

Duplicate check:
Duplicates: 0

---

## Key Findings

1. Announcement volume increased significantly during COVID for most companies.
2. Regulatory filings spiked during 2020, indicating compliance pressure.
3. Some companies showed strong recovery patterns post-COVID.

---

## LLM Approach

Instead of passing raw data, aggregated datasets were used:

* company × covid_period
* company × category

This ensured meaningful and efficient analysis.

---

## Challenges Faced

* Reverse-engineering BSE API (XHR calls)
* Handling inconsistent date formats
* Ensuring correct rate limiting
* Forcing structured JSON output from local LLM

---

## Improvements (Future Work)

* Add visualization dashboard (matplotlib/streamlit)
* Implement retry + resume scraping
* Use PostgreSQL for scalability
* Improve category normalization

---

## Environment Variables

(Not required for Ollama)

---

## Project Structure

scraper/
    scarper.py
pipeline/
    cleaner.py
    validate.py
analysis/
    analyzer.py
outputs/
    analysis_output.json - (final one)
    analysis_output.json - (before prompt engineering)

---

## Final Output

* SQLite DB
* CSV dataset
* analysis_output.json

---
