# Creates SAMPLE (synthetic) delivery data used by Task 1 and Section C
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
n = 600
dist = rng.uniform(1, 25, n).round(1)
hour = rng.integers(8, 24, n)
df = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + n),
    "order_time": [f"2026-11-{d:02d} {h:02d}:{m:02d}" for d, h, m in
                   zip(rng.integers(1, 31, n), hour, rng.integers(0, 60, n))],
    "city": rng.choice(["Surat", "Ahmedabad", "Vadodara", "Rajkot"], n),
    "restaurant": rng.choice(["Spice Hub", "Pizza Point", "Dosa Corner", "Biryani House", "Burger Barn"], n),
    "distance_km": dist,
    "delivery_time_min": (15 + 1.8 * dist + rng.normal(0, 4, n)).round(),
    "order_value": rng.integers(120, 1500, n)})
df.to_csv("delivery_data.csv", index=False)
