def ask_yes_no(question):
    while True:
        answer = input(question + " (yes/no): ").strip().lower()
        if answer in ["yes", "no"]:
            return answer
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

def ask_stability(question):
    while True:
        answer = input(question + " (stable/variable): ").strip().lower()
        if answer in ["stable", "variable"]:
            return answer
        else:
            print("Invalid input. Please enter 'stable' or 'variable'.")

# -------------------------
# 1. Collect Inputs
# -------------------------

responses = {}

responses["regulated"] = ask_yes_no(
    "Is your organisation in a heavily regulated industry?"
)

responses["workload"] = ask_stability(
    "Is your workload demand stable or variable?"
)

responses["it_team"] = ask_yes_no(
    "Do you have a dedicated IT operations team?"
)

responses["data_residency"] = ask_yes_no(
    "Is there a requirement for data to remain within a specific country or region?"
)

responses["consortium"] = ask_yes_no(
    "Is your organisation part of an industry consortium with shared technical requirements?"
)

# -------------------------
# 2. Scoring Logic
# -------------------------

scores = {
    "Public Cloud": 0,
    "Private Cloud": 0,
    "Hybrid Cloud": 0,
    "Community Cloud": 0
}

# Regulation impact
if responses["regulated"] == "yes":
    scores["Private Cloud"] += 2
    scores["Hybrid Cloud"] += 1
    scores["Community Cloud"] += 1
else:
    scores["Public Cloud"] += 2

# Workload stability
if responses["workload"] == "variable":
    scores["Public Cloud"] += 2
    scores["Hybrid Cloud"] += 1
else:
    scores["Private Cloud"] += 1

# IT team capability
if responses["it_team"] == "yes":
    scores["Private Cloud"] += 2
    scores["Hybrid Cloud"] += 1
else:
    scores["Public Cloud"] += 2

# Data residency
if responses["data_residency"] == "yes":
    scores["Private Cloud"] += 2
    scores["Hybrid Cloud"] += 1
else:
    scores["Public Cloud"] += 1

# Consortium membership
if responses["consortium"] == "yes":
    scores["Community Cloud"] += 3

# -------------------------
# 3. Recommendation
# -------------------------

recommendation = max(scores, key=scores.get)

# -------------------------
# 4. Justification Builder
# -------------------------

reasons = []

if responses["regulated"] == "yes":
    reasons.append("you operate in a regulated industry requiring higher control and compliance")

if responses["workload"] == "variable":
    reasons.append("your workload demand is variable, benefiting from elastic scaling")
else:
    reasons.append("your workload demand is stable and predictable")

if responses["it_team"] == "yes":
    reasons.append("you have an internal IT team capable of managing infrastructure")

if responses["data_residency"] == "yes":
    reasons.append("you require strict data residency controls")

if responses["consortium"] == "yes":
    reasons.append("you are part of an industry consortium with shared requirements")

justification = ", ".join(reasons)

# -------------------------
# 5. Output Result
# -------------------------

print("\n--------------------------------------------")
print("Recommendation:", recommendation)
print("Reason:")
print(f"Based on your responses, {justification}, the {recommendation} model provides the best balance of control, scalability, compliance, and operational responsibility.")
print("--------------------------------------------")