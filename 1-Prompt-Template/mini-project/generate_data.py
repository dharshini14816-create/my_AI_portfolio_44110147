
import pandas as pd
import random
from datetime import date, timedelta

# Make the generated data repeatable
random.seed(42)

# Sample event details
events = [
    "AI Workshop",
    "Web Development Bootcamp",
    "Cybersecurity Seminar",
    "Python Programming",
    "Cloud Computing Workshop"
]

departments = ["CSE", "IT", "ECE", "EEE", "MECH"]

records = []

# Generate 120 registration records
for i in range(1, 121):

    event = random.choice(events)
    department = random.choice(departments)
    year = random.randint(1, 4)

    registered_date = date(2026, 1, 1) + timedelta(
        days=random.randint(0, 300)
    )

    attended = random.choice(["Yes", "No"])

    # Feedback is available only if the student attended
    if attended == "Yes":
        feedback = random.randint(1, 5)
    else:
        feedback = None

    records.append({
        "reg_id": i,
        "event_name": event,
        "department": department,
        "year_of_study": year,
        "registered_on": registered_date,
        "attended": attended,
        "feedback_score": feedback
    })

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Save the CSV inside the data folder
df.to_csv("data/event_registrations.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df.head())
