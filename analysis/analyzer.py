import requests
import sqlite3
import pandas as pd
import json

# load data
conn = sqlite3.connect("bse_pharma_announcements.db")
df = pd.read_sql_query("SELECT * FROM announcements", conn)

# aggregations
df_volume = df.groupby(["company_name", "covid_period"]).size().reset_index(name="count")
df_categories = df.groupby(["company_name", "category"]).size().reset_index(name="count")

volume_str = df_volume.to_markdown()
cat_str = df_categories.to_markdown()

prompt = f"""
You are a financial data analyst.

Analyze the dataset and return STRICT JSON ONLY.

DO NOT write explanations.
DO NOT write text.
DO NOT write markdown.
ONLY return valid JSON.

If you do not follow JSON format, the output is invalid.

Volume Data:
{volume_str}

Category Data:
{cat_str}

Answer these:

1. Which company had most and least announcements?
2. COVID impact trends
3. Regulatory activity comparison
4. Board meeting trends
5. COVID disruption signal

Return EXACTLY in this format:

{{
  "volume_comparison": {{
    "most_active_company": "",
    "least_active_company": "",
    "covid_impact": ""
  }},
  "regulatory_comparison": {{
    "summary": ""
  }},
  "board_meeting_comparison": {{
    "summary": ""
  }},
  "covid_disruption_signal": {{
    "strongest_signal_company": "",
    "key_observation": ""
  }},
  "key_findings": [
    "",
    "",
    ""
  ]
}}
"""

# call ollama
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }
)

output = response.json()["response"]

# save
with open("analysis_output.json", "w") as f:
    f.write(output)

print("Analysis saved!")