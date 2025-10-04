import pandas as pd
import requests
import time

# Load your leads CSV
df = pd.read_csv("company.csv")

# Add a column for emails if not present
if 'Email' not in df.columns:
    df['Email'] = ""

API_KEY = "1abecc0001aa69f0c485f60e239da9d261e9d38e"

for index, row in df.iterrows():
    first_name = row['First Name']
    last_name = row['Last Name']
    company_name = row['Company Name']

    # Convert company name to domain (simple conversion)
    domain = company_name.lower().replace(" ", "") + ".com"

    url = f"https://api.hunter.io/v2/email-finder?first_name={first_name}&last_name={last_name}&domain={domain}&api_key={API_KEY}"
    response = requests.get(url).json()

    # Get email if found
    email = response.get('data', {}).get('email')
    if email:
        df.at[index, 'Email'] = email

    # Avoid hitting API limits
    time.sleep(1)  # 1 second pause

# Save enriched CSV
df.to_csv("leads_enriched.csv", index=False)
print("Email enrichment complete!")
