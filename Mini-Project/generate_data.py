
import pandas as pd
import random
from pathlib import Path
from datetime import datetime, timedelta

# Make sample data reproducible
random.seed(42)

# Create data folder automatically
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Sample event details
events = [
    "AI Workshop",
    "Web Development Bootcamp",
    "Cybersecurity Awareness",
    "Python for Beginners",
    "Cloud Computing Seminar",
    "Data Science Meetup"
]

departments = ["CSE", "IT", "ECE", "EEE", "BME"]

# Generate 100 sample registrations
records = []

start_date = datetime(2026, 11, 1)

for i in range(1, 101):

    event = random.choice(events)
    department = random.choice(departments)
    year = random.randint(1, 4)

    registration_date = start_date + timedelta(
        days=random.randint(0, 30)
    )

    attendance = random.choice(["Yes", "No"])

    if attendance == "Yes":
        feedback = random.randint(1, 5)
    else:
        feedback = None

    records.append({
        "reg_id": 1000 + i,
        "event_name": event,
        "department": department,
        "year_of_study": year,
        "registered_on": registration_date.strftime("%Y-%m-%d"),
        "attended": attendance,
        "feedback_score": feedback
    })

# Convert records into a DataFrame
df = pd.DataFrame(records)

# Save CSV file
csv_path = DATA_DIR / "event_registrations.csv"

df.to_csv(csv_path, index=False)

print("Sample dataset generated successfully!")
print(f"Total registrations: {len(df)}")
print(f"Saved location: {csv_path}")
print("\nDataset preview:")
print(df.head())
