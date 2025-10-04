import pandas as pd

# 1️⃣ Read your input CSV
df = pd.read_csv("apollo-contacts-export (2).csv")

# 2️⃣ Keep only relevant columns
df = df[['First Name', 'Last Name', 'Title', 'Company Name', 'Email', 'Email Status', 'Industry', '# Employees', 'City', 'State', 'Country']]

# 3️⃣ Fill empty emails to avoid errors
df['Email'] = df['Email'].fillna('')

# 4️⃣ Generate Step1 → Step4 subjects and bodies
def generate_emails(row):
    first_name = row['First Name']
    company = row['Company Name']
    title = row['Title']

    # Example templates (you can customize)
    row['Step1_Subject'] = f"Quick question for you, {first_name}"
    row['Step1_Body'] = f"Hi {first_name},\nI noticed you are {title} at {company}. I’d love to discuss how we can help your team achieve more.\nBest regards."

    row['Step2_Subject'] = f"Following up, {first_name}"
    row['Step2_Body'] = f"Hi {first_name},\nJust wanted to check if you had a chance to consider my previous message about {company}.\nCheers."

    row['Step3_Subject'] = f"Any thoughts, {first_name}?"
    row['Step3_Body'] = f"Hi {first_name},\nI know you’re busy, but I believe our solution can bring value to {company}. Let’s schedule a quick chat."

    row['Step4_Subject'] = f"Last attempt to connect, {first_name}"
    row['Step4_Body'] = f"Hi {first_name},\nThis will be my last email. I’d still love to explore potential opportunities with {company} if you’re interested.\nThanks!"

    return row

df = df.apply(generate_emails, axis=1)

# 5️⃣ Save the output CSV
df.to_csv("cold_email_ready.csv", index=False)

print("✅ Cold email CSV created: cold_email_ready.csv")
