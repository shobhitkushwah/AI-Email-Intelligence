import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "data" / "emails.csv"

# Load existing dataset
df_existing = pd.read_csv(csv_path)
print("Existing rows:", len(df_existing))
print("Existing columns:", df_existing.columns.tolist())

# 100+ new realistic emails across categories & priorities
new_emails = [
    # --- WORK ---
    {"text": "Please review the Q4 project roadmap before tomorrow's standup meeting.", "category": "Work", "priority": "High"},
    {"text": "Client requested urgent changes to the API authentication module by EOD.", "category": "Work", "priority": "High"},
    {"text": "Reminder: Submit your weekly timesheet and sprint progress report today.", "category": "Work", "priority": "Medium"},
    {"text": "Let's sync up at 3 PM to discuss the deployment pipeline and server logs.", "category": "Work", "priority": "Medium"},
    {"text": "Sharing the notes from today's product architecture brainstorming session.", "category": "Work", "priority": "Low"},
    {"text": "Can you share the updated Figma wireframes for the dashboard redesign?", "category": "Work", "priority": "Medium"},
    {"text": "Production database latency spiked above 500ms, investigating immediately.", "category": "Work", "priority": "High"},
    {"text": "Quarterly performance review schedule has been shared on the HR portal.", "category": "Work", "priority": "Low"},
    {"text": "Please approve the pull request for the payment gateway hotfix.", "category": "Work", "priority": "High"},
    {"text": "Team lunch is planned for Friday at 1 PM to celebrate the release.", "category": "Work", "priority": "Low"},
    {"text": "Deadline for submitting the client proposal draft is tomorrow morning.", "category": "Work", "priority": "High"},
    {"text": "Updated onboarding documentation is now available in the shared drive.", "category": "Work", "priority": "Low"},
    {"text": "Need your sign-off on the staging environment test cases before release.", "category": "Work", "priority": "Medium"},
    {"text": "Board presentation slides need final numbers from the analytics team.", "category": "Work", "priority": "High"},
    {"text": "Monthly townhall meeting link and agenda attached for your reference.", "category": "Work", "priority": "Low"},
    {"text": "Server SSL certificate expires in 48 hours, renew immediately to avoid downtime.", "category": "Work", "priority": "High"},
    {"text": "Could you look into the minor CSS alignment issue on the profile page?", "category": "Work", "priority": "Low"},
    {"text": "Vendor contract renewal needs legal review by the end of this week.", "category": "Work", "priority": "Medium"},

    # --- FINANCE ---
    {"text": "Your monthly credit card statement for October is now ready to view.", "category": "Finance", "priority": "Medium"},
    {"text": "Alert: A transaction of $1,250.00 was debited from your checking account.", "category": "Finance", "priority": "High"},
    {"text": "Invoice #8842 for cloud hosting services is overdue. Please pay immediately.", "category": "Finance", "priority": "High"},
    {"text": "Your tax return filing receipt and acknowledgement form are attached.", "category": "Finance", "priority": "Medium"},
    {"text": "Salary slip for the current month has been credited and uploaded.", "category": "Finance", "priority": "Low"},
    {"text": "Suspicious login attempt detected on your online banking profile.", "category": "Finance", "priority": "High"},
    {"text": "Auto-debit of $49.99 for your annual software subscription succeeded.", "category": "Finance", "priority": "Low"},
    {"text": "Reminder: Home loan EMI payment is due in 3 days. Maintain sufficient balance.", "category": "Finance", "priority": "High"},
    {"text": "Your mutual fund SIP installment has been processed successfully.", "category": "Finance", "priority": "Low"},
    {"text": "Reimbursement claim #309 for travel expenses has been approved.", "category": "Finance", "priority": "Medium"},
    {"text": "Payment failed for your domain renewal. Update your billing card now.", "category": "Finance", "priority": "High"},
    {"text": "Annual dividend summary and capital gains statement for FY 2025-26.", "category": "Finance", "priority": "Low"},
    {"text": "GST invoice generated for your recent hardware purchase.", "category": "Finance", "priority": "Low"},
    {"text": "Wire transfer of $5,000 received from international client.", "category": "Finance", "priority": "Medium"},
    {"text": "Notice: Minimum balance threshold breached in your savings account.", "category": "Finance", "priority": "High"},
    {"text": "Quarterly budget allocation report for engineering department attached.", "category": "Finance", "priority": "Medium"},

    # --- SUPPORT ---
    {"text": "Ticket #49201: User unable to reset password due to expired verification link.", "category": "Support", "priority": "High"},
    {"text": "Thank you for contacting customer support. Your issue has been resolved.", "category": "Support", "priority": "Low"},
    {"text": "Escalation: Enterprise customer reporting 502 Bad Gateway errors on checkout.", "category": "Support", "priority": "High"},
    {"text": "We have received your refund request and will process it within 5 business days.", "category": "Support", "priority": "Medium"},
    {"text": "How would you rate your recent experience with our technical support team?", "category": "Support", "priority": "Low"},
    {"text": "Bug report: Mobile app crashes when uploading PDF files larger than 10MB.", "category": "Support", "priority": "High"},
    {"text": "Your warranty replacement order has been shipped. Tracking ID enclosed.", "category": "Support", "priority": "Medium"},
    {"text": "Account verification pending: Please upload a valid government ID.", "category": "Support", "priority": "Medium"},
    {"text": "Scheduled maintenance window on Sunday from 2 AM to 4 AM UTC.", "category": "Support", "priority": "Low"},
    {"text": "Follow-up on your open support ticket regarding webhook delivery delays.", "category": "Support", "priority": "Medium"},
    {"text": "Critical outage reported in US-East region affecting multiple customer accounts.", "category": "Support", "priority": "High"},
    {"text": "Your feedback helps us improve. Take this 2-minute customer survey.", "category": "Support", "priority": "Low"},
    {"text": "Two-factor authentication has been enabled on your account as requested.", "category": "Support", "priority": "Low"},
    {"text": "Customer complaint regarding double billing on subscription plan.", "category": "Support", "priority": "High"},

    # --- PERSONAL ---
    {"text": "Hey, are we still on for dinner tonight at 8 PM near downtown?", "category": "Personal", "priority": "Medium"},
    {"text": "Happy Birthday! Wishing you an amazing year ahead filled with success.", "category": "Personal", "priority": "Low"},
    {"text": "Mom called—please call her back as soon as you get free from work.", "category": "Personal", "priority": "High"},
    {"text": "Here are the photos from our weekend road trip to the mountains!", "category": "Personal", "priority": "Low"},
    {"text": "Flight itinerary confirmation for your upcoming family vacation in December.", "category": "Personal", "priority": "High"},
    {"text": "Doctor's appointment confirmed for tomorrow at 10:30 AM at City Clinic.", "category": "Personal", "priority": "High"},
    {"text": "Let's catch up over coffee this Saturday morning if you are around.", "category": "Personal", "priority": "Low"},
    {"text": "Don't forget to pick up groceries and birthday cake on your way home.", "category": "Personal", "priority": "Medium"},
    {"text": "Gym membership renewal reminder for next month.", "category": "Personal", "priority": "Low"},
    {"text": "Sharing the playlist I made for our upcoming workout sessions.", "category": "Personal", "priority": "Low"},
    {"text": "Urgent: Need your help with shifting luggage to the new apartment today.", "category": "Personal", "priority": "High"},
    {"text": "Book club meetup rescheduled to next Wednesday evening.", "category": "Personal", "priority": "Low"},

    # --- PROMOTIONS ---
    {"text": "Flat 60% OFF on all winter fashion! Limited time weekend flash sale.", "category": "Promotions", "priority": "Low"},
    {"text": "Exclusive early access: Black Friday deals start tonight at midnight!", "category": "Promotions", "priority": "Low"},
    {"text": "Upgrade to Pro plan today and get 3 months completely free.", "category": "Promotions", "priority": "Low"},
    {"text": "Your $20 reward voucher is expiring tonight! Redeem before midnight.", "category": "Promotions", "priority": "Low"},
    {"text": "Top 10 AI tools you must try in 2026 — Weekly Tech Newsletter.", "category": "Promotions", "priority": "Low"},
    {"text": "Buy 1 Get 1 Free on all large pizzas! Order now with code PIZZA50.", "category": "Promotions", "priority": "Low"},
    {"text": "New arrivals in electronics: Smartwatches starting at just $99.", "category": "Promotions", "priority": "Low"},
    {"text": "Special student discount: Save 40% on cloud certifications this week.", "category": "Promotions", "priority": "Low"},
    {"text": "You left items in your shopping cart! Complete your order now.", "category": "Promotions", "priority": "Low"},
    {"text": "Join our free live webinar on mastering Python for Data Science.", "category": "Promotions", "priority": "Low"},

    # --- SPAM ---
    {"text": "CONGRATULATIONS! You have won $1,000,000 in the international lottery! Claim now!", "category": "Spam", "priority": "Low"},
    {"text": "Urgent: Your bank account will be suspended unless you click this link immediately.", "category": "Spam", "priority": "Low"},
    {"text": "Earn $5,000 per week working from home with zero experience required!", "category": "Spam", "priority": "Low"},
    {"text": "Hot singles in your area are waiting to chat with you right now!", "category": "Spam", "priority": "Low"},
    {"text": "Secret crypto investment trick billionaires don't want you to know! Guaranteed 10x.", "category": "Spam", "priority": "Low"},
    {"text": "Claim your free iPhone 17 Pro Max today by filling out this quick form!", "category": "Spam", "priority": "Low"},
    {"text": "Final warning: Unclaimed inheritance funds of $4.5M waiting for transfer.", "category": "Spam", "priority": "Low"},
    {"text": "Lose 15 kg in 7 days with this miracle herbal pill! Order now.", "category": "Spam", "priority": "Low"},
    {"text": "Click here to verify your PayPal credentials or face permanent account lock.", "category": "Spam", "priority": "Low"},
    {"text": "Exclusive casino bonus! Deposit $10 and get $500 free spins instantly.", "category": "Spam", "priority": "Low"},
]

df_new = pd.DataFrame(new_emails)

# Match existing casing of category/priority if needed
existing_cats = {c.lower(): c for c in df_existing["category"].dropna().unique()}
existing_pris = {p.lower(): p for p in df_existing["priority"].dropna().unique()}

df_new["category"] = df_new["category"].apply(lambda x: existing_cats.get(x.lower(), x))
df_new["priority"] = df_new["priority"].apply(lambda x: existing_pris.get(x.lower(), x))

# Combine and remove duplicates based on email text
df_combined = pd.concat([df_existing, df_new], ignore_index=True)
df_combined.drop_duplicates(subset=["text"], keep="first", inplace=True)

df_combined.to_csv(csv_path, index=False)

print("Updated total rows:", len(df_combined))
print("\nCategory Distribution:\n", df_combined["category"].value_counts())
print("\nPriority Distribution:\n", df_combined["priority"].value_counts())