# Rule-Based Expert System using Forward Chaining

print("=" * 50)
print("RULE-BASED EXPERT SYSTEM")
print("=" * 50)

print("\nEnter symptoms separated by commas.")
print("Available symptoms:")
print("fever, cough, sore_throat, body_pain, headache, fatigue, sneezing\n")

user_input = input("Symptoms: ").lower()

facts = set(symptom.strip() for symptom in user_input.split(","))

rules = [
    (
        {"fever", "cough"},
        "flu",
        "Rule Applied: Fever + Cough -> Flu"
    ),
    (
        {"flu", "body_pain"},
        "viral_fever",
        "Rule Applied: Flu + Body Pain -> Viral Fever"
    ),
    (
        {"sneezing", "headache"},
        "common_cold",
        "Rule Applied: Sneezing + Headache -> Common Cold"
    ),
    (
        {"sore_throat", "fever"},
        "throat_infection",
        "Rule Applied: Sore Throat + Fever -> Throat Infection"
    ),
    (
        {"fatigue", "headache"},
        "stress",
        "Rule Applied: Fatigue + Headache -> Stress"
    ),
]

print("\nInference Process")
print("-" * 30)

changed = True

while changed:
    changed = False

    for condition, conclusion, message in rules:
        if condition.issubset(facts) and conclusion not in facts:
            facts.add(conclusion)
            print(message)
            changed = True

print("\nFinal Diagnosis")
print("-" * 30)

diagnosis = facts - {
    "fever",
    "cough",
    "body_pain",
    "headache",
    "fatigue",
    "sneezing",
    "sore_throat"
}

if diagnosis:
    for disease in diagnosis:
        print("✔", disease.replace("_", " ").title())
else:
    print("No matching disease found.")

print("\nThank you for using the Expert System.")