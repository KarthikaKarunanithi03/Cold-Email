import pandas as pd
import requests
import time
import json

# ======================
# CONFIG
# ======================
APOLLO_CSV = "leads_final.csv"
CLEANED_CSV = "cleaned.csv"
ENRICHED_CSV = "enriched.csv"
LEADS_JSON = "leads_payload.json"

HUNTER_API_KEY = "1abecc0001aa69f0c485f60e239da9d261e9d38e"
SMARTLEAD_API_KEY = "97803594-39c9-46a6-8ba6-78e8ee482e0c_cu86i34"
SMARTLEAD_BASE_URL = "https://server.smartlead.ai/api/v1"  # Use server URL for GET requests
WEBHOOK_URL = "https://karthikakarunanithi.app.n8n.cloud/webhook/89799432-5dd8-482e-904b-854660bef6a5"

# ======================
# HEADERS
# ======================
HEADERS = {
    "X-API-Key": SMARTLEAD_API_KEY,
    "Content-Type": "application/json"
}

# ======================
# 1. CLEAN CSV
# ======================
def clean_csv():
    df = pd.read_csv(APOLLO_CSV)
    df = df[['First Name','Last Name','Title','Company Name','Email','# Employees','City','State','Country']]
    df = df.dropna(subset=['Email'])
    df.to_csv(CLEANED_CSV, index=False)
    print("✅ Cleaned CSV saved:", CLEANED_CSV)
    return df

# ======================
# 2. ENRICH EMAILS (Hunter)
# ======================
def enrich_emails(df):
    verified = []
    for email in df['Email']:
        try:
            res = requests.get(
                f"https://api.hunter.io/v2/email-verifier?email={email}&api_key={HUNTER_API_KEY}"
            )
            status = res.json().get("data", {}).get("status", "unknown")
        except Exception:
            status = "error"
        verified.append(status)
        time.sleep(1)
    df["Email Status"] = verified
    df = df[df["Email Status"] == "valid"]
    df.to_csv(ENRICHED_CSV, index=False)
    print("✅ Enriched CSV saved:", ENRICHED_CSV)
    return df

# ======================
# 3. FETCH EXISTING CAMPAIGNS
# ======================
def fetch_campaigns():
    res = requests.get(f"{SMARTLEAD_BASE_URL}/campaigns?api_key={SMARTLEAD_API_KEY}", headers=HEADERS)
    if res.status_code == 200:
        campaigns = res.json()
        print("✅ Campaigns fetched:")
        for c in campaigns:
            print(f"- {c['name']} | Status: {c['status']} | ID: {c['id']}")
        return campaigns
    else:
        print("❌ Failed to fetch campaigns:", res.status_code, res.text)
        return []

# ======================
# 4. PREPARE LEAD PAYLOADS
# ======================
def trigger_n8n_webhook(leads_payload):
    try:
        res = requests.post(WEBHOOK_URL, json={"leads": leads_payload})
        if res.status_code == 200:
            print("✅ Workflow triggered successfully in n8n")
        else:
            print("❌ Failed to trigger workflow:", res.status_code, res.text)
    except Exception as e:
        print("❌ Exception while triggering webhook:", str(e))

def prepare_leads_payload(df, campaign_id=None):
    leads_payload = []
    for _, row in df.iterrows():
        lead = {
            "email": row['Email'],
            "first_name": row['First Name'],
            "last_name": row['Last Name'],
            "company_name": row['Company Name']
        }
        if campaign_id:
            lead["campaign_id"] = campaign_id
        leads_payload.append(lead)

    # Save to JSON for manual upload or n8n import
    with open(LEADS_JSON, "w") as f:
        json.dump({"leads": leads_payload}, f, indent=4)
    print(f"✅ Leads JSON prepared: {LEADS_JSON}")
    print(f"Total leads ready: {len(leads_payload)}")
    return leads_payload


# ======================
# RUN EVERYTHING
# ======================
if __name__ == "__main__":
    df_clean = clean_csv()
    df_enriched = enrich_emails(df_clean)
    
    campaigns = fetch_campaigns()
    campaign_id = campaigns[0]['id'] if campaigns else None

    leads = prepare_leads_payload(df_enriched, campaign_id)
    trigger_n8n_webhook(leads)  # <- pass the actual data, not the function

    # ======================
    # 5. TRIGGER N8N WEBHOOK
    # ======================
    import json, requests

    WEBHOOK_URL = "https://karthikakarunanithi.app.n8n.cloud/webhook-test/89799432-5dd8-482e-904b-854660bef6a5"

    with open("leads_payload.json") as f:
        data = json.load(f)

    res = requests.post(WEBHOOK_URL, json=data)
    print(res.status_code, res.text)
import requests, json

API_KEY = "97803594-39c9-46a6-8ba6-78e8ee482e0c_axaeptb"
URL = "https://server.smartlead.ai/api/v1/campaigns/{campaign_id}/leads"
LEADS_JSON = "leads_payload.json"

with open(LEADS_JSON) as f:
    data = json.load(f)

payload = {
    "leads": data["leads"]
}

headers = {
    "X-API-Key": API_KEY,          # <-- Auth here
    "Content-Type": "application/json"
}

res = requests.post(URL, headers=headers, json=payload)

print("Status:", res.status_code, res.text)

# import requests

# SMARTLEAD_API_KEY = "97803594-39c9-46a6-8ba6-78e8ee482e0c_axaeptb"
# SMARTLEAD_BASE_URL = "https://server.smartlead.ai/api/v1"

# res = requests.get(f"{SMARTLEAD_BASE_URL}/campaigns?api_key={SMARTLEAD_API_KEY}")
# print(res.status_code)
# print(res.text)
