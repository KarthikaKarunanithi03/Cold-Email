import requests
import pandas as pd

API_KEY = "97803594-39c9-46a6-8ba6-78e8ee482e0c_axaeptb"
BASE_URL = "https://server.smartlead.ai/api/v1"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Example: reading leads from CSV
df = pd.read_csv("leads_final.csv")

# Convert first 5 leads into payload
leads = []
for _, row in df.head(5).iterrows():
    leads.append({
        "first_name": row["First Name"],
        "last_name": row["Last Name"],
        "company_name": row["Company Name"],
        "email": row["Email"],
        "custom_fields": {
            "step1_subject": row["Step1_Subject"],
            "step1_body": row["Step1_Body"]
        }
    })

payload = {
    "leads": leads
}

res = requests.post(f"{BASE_URL}/leads", headers=headers, json=payload)
print(res.status_code, res.json())
