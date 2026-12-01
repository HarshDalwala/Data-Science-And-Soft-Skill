"""Section C - Food Delivery Customer Intelligence System (menu-driven)"""
import statistics as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


# ----------------------- data loaded at startup -----------------------
def load_data():
    rng = np.random.default_rng(42)
    n = 300
    orders = pd.DataFrame({
        "order_value": rng.uniform(100, 1200, n).round(2),
        "delivery_distance_km": rng.uniform(0.5, 15, n).round(2),
        "restaurant_rating": rng.uniform(2.5, 5.0, n).round(1),
    })
    # delivery_time is right-skewed (a few very slow deliveries)
    orders["delivery_time_min"] = (20 + rng.exponential(8, n)
                                   + orders["delivery_distance_km"]).round(1)
    score = (0.15 * orders["delivery_distance_km"]
             - 0.5 * orders["restaurant_rating"] + rng.normal(0, 0.5, n))
    orders["cancelled"] = (score > np.quantile(score, 0.78)).astype(int)

    customers = pd.DataFrame({
        "monthly_orders": np.concatenate([rng.normal(m, 2, 70) for m in (8, 18, 30)]).round().clip(1),
        "avg_spend": np.concatenate([rng.normal(s, 40, 70) for s in (250, 450, 700)]).round(2),
        "avg_rating": np.concatenate([rng.normal(r, 0.25, 70) for r in (3.6, 4.2, 4.7)]).clip(1, 5).round(2),
    })
    return orders, customers


def train_model(orders):
    X = orders[["order_value", "delivery_distance_km", "restaurant_rating"]]
    return RandomForestClassifier(random_state=42).fit(X, orders["cancelled"])


# ----------------------- helpers -----------------------
def skew_direction(values):
    mean, median = st.mean(values), st.median(values)
    tol = 0.05 * median
    if mean - median > tol:
        return "right-skewed"
    if median - mean > tol:
        return "left-skewed"
    return "approximately symmetrical"


def read_float(prompt, lo, hi, name):
    raw = input(prompt).strip()
    try:
        val = float(raw)
    except ValueError:
        print(f"  Error: {name} must be a number (you typed '{raw}').")
        return None
    if not (lo <= val <= hi):
        print(f"  Error: {name} must be between {lo} and {hi} (you typed {val}).")
        return None
    return val


# ----------------------- menu options -----------------------
def option1(orders):
    print("\n--- Statistical Summary ---")
    for col in ["order_value", "delivery_time_min"]:
        vals = orders[col].tolist()
        direction = skew_direction(vals)
        print(f"\n{col}")
        print(f"  Mean   : {st.mean(vals):.2f}")
        print(f"  Median : {st.median(vals):.2f}")
        print(f"  Std Dev: {st.stdev(vals):.2f}")
        print(f"  Skew   : {direction}")
        if direction == "right-skewed":
            print("  Meaning: most values are on the low side, but a few very "
                  "large ones pull the average up. The median is a fairer 'typical' value.")
        elif direction == "left-skewed":
            print("  Meaning: most values are high, with a few very low ones "
                  "dragging the average down.")
        else:
            print("  Meaning: values are spread evenly around the centre, so "
                  "mean and median tell the same story.")


def option2(model):
    print("\n--- Predict Cancellation Risk ---")
    ov = read_float("Order value (100-5000): ", 100, 5000, "order_value")
    if ov is None:
        return
    dist = read_float("Delivery distance in km (0.1-50): ", 0.1, 50, "delivery_distance_km")
    if dist is None:
        return
    rating = read_float("Restaurant rating (1-5): ", 1, 5, "restaurant_rating")
    if rating is None:
        return
    x = pd.DataFrame([[ov, dist, rating]],
                     columns=["order_value", "delivery_distance_km", "restaurant_rating"])
    p = model.predict_proba(x)[0][1]
    label = "High Cancellation Risk" if p >= 0.5 else "Low Cancellation Risk"
    print(f"\nResult: {label} (predicted cancellation probability = {p:.2%})")


def option3(customers):
    print("\n--- Customer Segmentation (K-Means, k=3) ---")
    scaler = StandardScaler()
    X = scaler.fit_transform(customers)
    km = KMeans(n_clusters=3, n_init=10, random_state=42).fit(X)
    centroids = pd.DataFrame(scaler.inverse_transform(km.cluster_centers_),
                             columns=customers.columns).round(2)
    counts = pd.Series(km.labels_).value_counts().sort_index()
    for c in range(3):
        print(f"\nCluster {c}: {counts[c]} customers")
        for col in customers.columns:
            print(f"  {col:<15}: {centroids.loc[c, col]:.2f}")


# ----------------------- main loop -----------------------
def main():
    orders, customers = load_data()
    model = train_model(orders)
    while True:
        print("\n===== Food Delivery Customer Intelligence System =====")
        print("1. View Statistical Summary")
        print("2. Predict Cancellation Risk for a New Order")
        print("3. Run Customer Segmentation")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            option1(orders)
        elif choice == "2":
            option2(model)
        elif choice == "3":
            option3(customers)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
