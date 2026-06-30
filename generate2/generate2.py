import json
import random
from datetime import date, timedelta

def generate_glucose_data(patient_id, gender, start_date):
    records = []
    current_date = start_date

    base_fbg = random.randint(95, 125)

    for day in range(1, 91):
        fbg = base_fbg + random.randint(-5, 5)
        abf = fbg + random.randint(40, 70)
        bl = fbg + random.randint(5, 20)
        al = bl + random.randint(50, 80)
        bd = fbg + random.randint(15, 30)
        ad = bd + random.randint(55, 85)
        hs = fbg + random.randint(25, 45)

        records.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "day": day,
            "FBG": fbg,
            "ABF": abf,
            "BL": bl,
            "AL": al,
            "BD": bd,
            "AD": ad,
            "HS": hs
        })
        current_date += timedelta(days=1)

    return {
        "patient_id": patient_id,
        "gender": gender,
        "units": "mg/dL",
        "measurement_schedule": "Seven scheduled daily glucose readings",
        "fields": {
            "FBG": "Fasting Blood Glucose",
            "ABF": "After Breakfast",
            "BL": "Before Lunch",
            "AL": "After Lunch",
            "BD": "Before Dinner",
            "AD": "After Dinner",
            "HS": "Bedtime"
        },
        "records": records
    }

start_date = date(2026, 4, 1)
patient_counter = 1

# 50 Woman
for i in range(1, 51):
    data = generate_glucose_data(patient_counter, "Woman", start_date)
    filename = f"Woman{i}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    patient_counter += 1

# 50 Man
for i in range(1, 51):
    data = generate_glucose_data(patient_counter, "Man", start_date)
    filename = f"Man{i}.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    patient_counter += 1

print("100 JSON files (50 Woman, 50 Man) successfully generated.")