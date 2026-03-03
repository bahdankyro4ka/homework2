import random

def ask_yes_no(question):
    while True:
        answer = input(question + " (yes/no): ").strip().lower()
        if answer in ["yes", "no"]:
            return answer
        print("Invalid input. Please enter 'yes' or 'no'.")

def ask_responsibility():
    while True:
        answer = input("Whose responsibility? (provider/customer/both/none): ").strip().lower()
        if answer in ["provider", "customer", "both", "none"]:
            return answer
        print("Invalid input. Please enter provider, customer, both, or none.")

# ------------------------------------------------------------
# Scenario Definitions
# ------------------------------------------------------------

scenarios = [
    {
        "tool": "Microsoft 365",
        "situation": "Multi-factor authentication (MFA) is available but not enabled for any users.",
        "is_risk": True,
        "responsible": "customer",
        "explanation": "Microsoft provides MFA as a feature, but enabling and enforcing it is the customer's responsibility."
    },
    {
        "tool": "Google Workspace",
        "situation": "Google suffers a breach due to a flaw in its own data center encryption implementation.",
        "is_risk": True,
        "responsible": "provider",
        "explanation": "Infrastructure security and encryption implementation are the provider’s responsibility."
    },
    {
        "tool": "Salesforce",
        "situation": "User profiles are configured with excessive permissions beyond job requirements.",
        "is_risk": True,
        "responsible": "customer",
        "explanation": "Access control configuration inside the tenant is managed by the customer."
    },
    {
        "tool": "Zoom",
        "situation": "Meetings are publicly accessible because passcodes were not enabled.",
        "is_risk": True,
        "responsible": "customer",
        "explanation": "Zoom provides security settings, but enabling them is the customer's responsibility."
    },
    {
        "tool": "Slack",
        "situation": "Slack experiences a global outage due to server failure.",
        "is_risk": False,
        "responsible": "none",
        "explanation": "This is an availability issue, not a security misconfiguration by the customer."
    },
    {
        "tool": "Dropbox",
        "situation": "Sensitive files are shared via public links without password protection.",
        "is_risk": True,
        "responsible": "customer",
        "explanation": "Sharing settings are controlled by the customer."
    },
    {
        "tool": "GitHub",
        "situation": "A private repository is accidentally made public by an organisation administrator.",
        "is_risk": True,
        "responsible": "customer",
        "explanation": "Repository visibility settings are controlled by the customer."
    },
    {
        "tool": "Microsoft 365",
        "situation": "A zero-day vulnerability exists in Microsoft’s Exchange Online backend systems.",
        "is_risk": True,
        "responsible": "provider",
        "explanation": "Platform-level vulnerabilities are the provider’s responsibility to patch."
    }
]

# ------------------------------------------------------------
# Quiz Logic
# ------------------------------------------------------------

random.shuffle(scenarios)

score = 0
max_score = len(scenarios) * 2

print("\nSaaS Shared Responsibility Model Quiz")
print("--------------------------------------\n")

for index, scenario in enumerate(scenarios, start=1):
    print(f"Scenario {index} of {len(scenarios)}")
    print("Tool:", scenario["tool"])
    print("Situation:", scenario["situation"])
    print()

    user_risk = ask_yes_no("Is this a security risk?")
    
    if user_risk == ("yes" if scenario["is_risk"] else "no"):
        print("Risk identification: CORRECT (+1)")
        score += 1
        risk_correct = True
    else:
        print("Risk identification: INCORRECT")
        risk_correct = False

    if scenario["is_risk"]:
        user_resp = ask_responsibility()
        if user_resp == scenario["responsible"]:
            print("Responsibility: CORRECT (+1)")
            score += 1
        else:
            print("Responsibility: INCORRECT")
    else:
        print("No responsibility question (not a security risk).")

    print("Explanation:", scenario["explanation"])
    print("-" * 50)

# ------------------------------------------------------------
# Final Assessment
# ------------------------------------------------------------

print("\nFinal Score:", score, "/", max_score)

if score <= 5:
    level = "Novice"
elif score <= 10:
    level = "Developing"
elif score <= 14:
    level = "Proficient"
else:
    level = "Expert"

print("Assessment Level:", level)

if level == "Novice":
    print("You may need to review the Shared Responsibility Model more closely.")
elif level == "Developing":
    print("You understand some core concepts but should strengthen provider vs customer distinctions.")
elif level == "Proficient":
    print("Strong understanding of SaaS security responsibilities.")
else:
    print("Excellent mastery of the Shared Responsibility Model.")