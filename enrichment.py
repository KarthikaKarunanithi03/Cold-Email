import pandas as pd

# Load enriched leads CSV
df = pd.read_csv("cold_email_ready.csv")

# Ensure new columns exist
email_columns = [
    "Step1_Subject","Step1_Body",
    "Step2_Subject","Step2_Body",
    "Step3_Subject","Step3_Body",
    "Step4_Subject","Step4_Body"
]
for col in email_columns:
    df[col] = ""  # Initialize empty

# Define a simple email template generator
def generate_emails(first_name, company_name):
    emails = {
        "Step1_Subject": f"Quick question for you, {first_name}",
        "Step1_Body": f"Hi {first_name},\nI noticed you are at {company_name}. I’d love to discuss how we can help your team achieve more.\nBest regards.",
        "Step2_Subject": f"Following up, {first_name}",
        "Step2_Body": f"Hi {first_name},\nJust wanted to check if you had a chance to consider my previous message about {company_name}.\nCheers.",
        "Step3_Subject": f"Any thoughts, {first_name}?",
        "Step3_Body": f"Hi {first_name},\nI know you’re busy, but I believe our solution can bring value to {company_name}. Let’s schedule a quick chat.",
        "Step4_Subject": f"Last attempt to connect, {first_name}",
        "Step4_Body": f"Hi {first_name},\nThis will be my last email. I’d still love to explore potential opportunities with {company_name} if you’re interested.\nThanks!"
    }
    return emails

# Fill the email sequences
for index, row in df.iterrows():
    first_name = row['First Name'] if pd.notnull(row['First Name']) else "there"
    company_name = row['Company Name'] if pd.notnull(row['Company Name']) else ""
    emails = generate_emails(first_name, company_name)
    for col, value in emails.items():
        df.at[index, col] = value

# Save final CSV
df.to_csv("leads_final.csv", index=False)
print("Cold email sequences added successfully!")
