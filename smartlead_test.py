import requests
import os

# -------------------------
# STEP 1: Put your API key here (or set as env variable SMARTLEAD_API_KEY)

API_KEY = "97803594-39c9-46a6-8ba6-78e8ee482e0c_axaeptb" 
BASE_URL = "https://server.smartlead.ai/api/v1"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# -------------------------
# STEP 2: Example - Get list of campaigns
# -------------------------
def get_campaigns():
    url = f"{BASE_URL}/campaigns"
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        print("✅ Campaigns fetched successfully")
        for c in response.json().get("data", []):
            print(f"- {c['id']}: {c['name']}")
    else:
        print("❌ Error:", response.status_code, response.text)

if __name__ == "__main__":
    get_campaigns()
