import requests

# 🔑 Your Smartlead API Key
API_KEY = "97803594-39c9-46a6-8ba6-78e8ee482e0c_axaeptb"
BASE_URL = "https://api.smartlead.ai/v1"

# ✅ Correct headers dictionary (do not import wsgiref.headers!)
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Example campaign payload
campaign_payload = {
    "name": "Cold Email ReachOut",
    "sending_account_ids": [],  # add your sending account IDs here
    "email_subject": "Hello from Smartlead",
    "email_body": "This is a test email sent via Smartlead API."
}

# Send request
res = requests.post(f"{BASE_URL}/campaigns", headers=headers, json=campaign_payload)

# Handle response
if res.status_code == 200:
    print("✅ Campaign created:", res.json())
else:
    print("❌ Error:", res.status_code, res.text)
