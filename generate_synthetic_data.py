import pandas as pd
import random
import math
from datetime import datetime, timedelta
import os

# -----------------------------
# Config
# -----------------------------
NUM_ROOMS = 10
DAYS = 30
INTERVAL_MINUTES = 5

OUTPUT_PATH = "data/energy_data.csv"

os.makedirs("data", exist_ok=True)

rows = []

start_time = datetime(2025, 1, 1, 0, 0, 0)

print("⚙️ Generating synthetic data...")

for room in range(1, NUM_ROOMS + 1):
    base_load = random.randint(80, 150)

    timestamps = []
    powers = []

    total_points = int((24 * 60 / INTERVAL_MINUTES) * DAYS)

    for i in range(total_points):
        ts = start_time + timedelta(minutes=i * INTERVAL_MINUTES)

        hour = ts.hour
        day = ts.weekday()

        # Simulate daily usage pattern
        daily_factor = 50 * math.sin((hour / 24) * 2 * math.pi)

        # Room type behavior simulation
        if room % 3 == 0:   # lab-like behavior
            room_factor = random.randint(50, 120)
        else:               # normal classroom/office
            room_factor = random.randint(20, 60)

        noise = random.uniform(-10, 10)

        power = max(10, base_load + daily_factor + room_factor + noise)
        powers.append(power)
        timestamps.append(ts)

    # Build ML rows
    for i in range(2, len(powers) - 1):
        row = {
            "power_t": round(powers[i], 2),
            "power_t_1": round(powers[i - 1], 2),
            "power_t_2": round(powers[i - 2], 2),
            "hour": timestamps[i].hour,
            "day": timestamps[i].weekday(),
            "target": round(powers[i + 1], 2)
        }
        rows.append(row)

# Save to CSV
df = pd.DataFrame(rows)
df.to_csv(OUTPUT_PATH, index=False)

print(f"✅ Synthetic dataset generated: {OUTPUT_PATH}")
