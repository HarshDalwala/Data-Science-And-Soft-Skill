"""Section B - Practical Coding Tasks (M7-A1)
Run: python section_b_tasks.py
"""
import statistics as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA


# ---------------------------------------------------------------
# TASK 1: Delivery Time Statistical Profiler
# ---------------------------------------------------------------
def task1():
    print("\n" + "=" * 50)
    print("SECTION B - TASK 1: Delivery Time Statistical Profiler")
    print("=" * 50)
    times = [22, 25, 27, 28, 26, 30, 29, 24, 33, 35, 27, 28,
             31, 38, 26, 28, 95, 110, 82]  # 3 outliers > 75

    mean = st.mean(times)
    median = st.median(times)
    mode = st.mode(times)
    var = st.variance(times)
    sd = st.stdev(times)

    print(f"{'Number of orders':<22}: {len(times)}")
    print(f"{'Mean':<22}: {mean:8.2f} min")
    print(f"{'Median':<22}: {median:8.2f} min")
    print(f"{'Mode':<22}: {mode:8.2f} min")
    print(f"{'Variance (sample)':<22}: {var:8.2f}")
    print(f"{'Std Deviation':<22}: {sd:8.2f} min")

    tol = 0.05 * median  # 5% band counts as 'approximately equal'
    if mean - median > tol:
        verdict = ("RIGHT-SKEWED (positively skewed): mean > median, "
                   "pulled up by a few very long deliveries.")
    elif median - mean > tol:
        verdict = "LEFT-SKEWED (negatively skewed): mean < median."
    else:
        verdict = "APPROXIMATELY SYMMETRICAL: mean is close to median."
    print(f"{'Skew conclusion':<22}: {verdict}")


# ---------------------------------------------------------------
# TASK 2: Order Dataset Preprocessor
# ---------------------------------------------------------------
def task2():
    print("\n" + "=" * 50)
    print("SECTION B - TASK 2: Order Dataset Preprocessor")
    print("=" * 50)
    df = pd.DataFrame({
        "order_id": range(1, 13),
        "restaurant_rating": [4.2, 3.8, np.nan, 4.5, 3.1, 4.0,
                              np.nan, 4.7, 3.5, 4.1, 3.9, 4.4],
        "payment_method": ["Cash", "Card", "Wallet", "Card", "Cash", "Wallet",
                           "Card", "Cash", "Wallet", "Card", "Cash", "Wallet"],
        "cuisine_type": ["Indian", "Chinese", "Italian", "Fast Food", "Indian",
                         "Italian", "Chinese", "Fast Food", "Indian", "Italian",
                         "Chinese", "Fast Food"],
        "order_value": [350.0, 520.5, 610.0, 220.0, 410.0, 700.0,
                        280.0, 190.0, 450.0, 530.0, 320.0, 260.0],
    })
    print("Missing values BEFORE:\n", df.isnull().sum(), sep="")

    df["restaurant_rating"] = df["restaurant_rating"].fillna(
        df["restaurant_rating"].mean())
    print("\nMissing values AFTER:\n", df.isnull().sum(), sep="")

    # get_dummies replaces the original categorical columns automatically
    df = pd.get_dummies(df, columns=["payment_method", "cuisine_type"], dtype=int)

    cols = ["restaurant_rating", "order_value"]
    df[cols] = MinMaxScaler().fit_transform(df[cols])

    pd.set_option("display.width", 200)
    pd.set_option("display.max_columns", None)
    print("\nFinal preprocessed DataFrame:\n", df.round(3), sep="")


# ---------------------------------------------------------------
# TASK 3: Order Cancellation Classifier
# ---------------------------------------------------------------
def task3():
    print("\n" + "=" * 50)
    print("SECTION B - TASK 3: Order Cancellation Classifier")
    print("=" * 50)
    rng = np.random.default_rng(42)
    n = 200
    df = pd.DataFrame({
        "order_value": rng.uniform(100, 1200, n).round(2),
        "delivery_distance_km": rng.uniform(0.5, 15, n).round(2),
        "hour_of_day": rng.integers(0, 24, n),
        "restaurant_rating": rng.uniform(2.5, 5.0, n).round(1),
    })
    # cancellation more likely for long distance / low rating -> ~22% cancelled
    score = (0.15 * df["delivery_distance_km"]
             - 0.5 * df["restaurant_rating"]
             + rng.normal(0, 0.5, n))
    df["cancelled"] = (score > np.quantile(score, 0.78)).astype(int)
    print(f"Cancelled share: {df['cancelled'].mean():.1%}")

    X = df.drop(columns="cancelled")
    y = df["cancelled"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42)

    model = RandomForestClassifier(random_state=42).fit(X_train, y_train)
    pred = model.predict(X_test)

    print("\nClassification Report:\n")
    print(classification_report(y_test, pred, target_names=["Not Cancelled (0)",
                                                            "Cancelled (1)"]))
    tn, fp, fn, tp = confusion_matrix(y_test, pred, labels=[0, 1]).ravel()
    print("Confusion Matrix")
    print(f"{'':<20}{'Pred: 0':>12}{'Pred: 1':>12}")
    print(f"{'Actual: 0':<20}{'TN = ' + str(tn):>12}{'FP = ' + str(fp):>12}")
    print(f"{'Actual: 1':<20}{'FN = ' + str(fn):>12}{'TP = ' + str(tp):>12}")


# ---------------------------------------------------------------
# TASK 4: K-Means + PCA
# ---------------------------------------------------------------
def task4():
    print("\n" + "=" * 50)
    print("SECTION B - TASK 4: Customer Segmentation (K-Means + PCA)")
    print("=" * 50)
    rng = np.random.default_rng(42)
    # three natural groups: occasional, regular, power users
    groups = [
        (10, 2, 250, 40, 3.6, 0.3, 60),
        (20, 3, 450, 60, 4.2, 0.3, 60),
        (32, 4, 700, 80, 4.7, 0.2, 60),
    ]
    rows = []
    for mo, mo_s, av, av_s, rt, rt_s, cnt in groups:
        rows.append(np.column_stack([
            rng.normal(mo, mo_s, cnt).round().clip(1),
            rng.normal(av, av_s, cnt),
            rng.normal(rt, rt_s, cnt).clip(1.0, 5.0),
        ]))
    df = pd.DataFrame(np.vstack(rows).round(2),
                      columns=["monthly_orders", "avg_order_value",
                               "avg_delivery_rating"])
    df["monthly_orders"] = df["monthly_orders"].astype(int)
    print(f"Customers: {len(df)}")

    X = StandardScaler().fit_transform(df)

    ks = range(2, 10)
    inertias = [KMeans(n_clusters=k, n_init=10, random_state=42).fit(X).inertia_
                for k in ks]
    for k, i in zip(ks, inertias):
        print(f"k={k}: inertia={i:.2f}")

    plt.figure(figsize=(7, 4))
    plt.plot(list(ks), inertias, marker="o")
    plt.xlabel("Number of clusters (k)")
    plt.ylabel("Inertia")
    plt.title("Elbow Method for Optimal k")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("elbow_plot.png", dpi=120)

    # Elbow in the plot is at k=3 (matches the 3 groups generated above).
    # Check your own graph and change this if your elbow differs.
    best_k = 3
    km = KMeans(n_clusters=best_k, n_init=10, random_state=42).fit(X)
    df["cluster"] = km.labels_
    print(f"\nOptimal k chosen from elbow: {best_k}")
    print(df["cluster"].value_counts().sort_index())

    pcs = PCA(n_components=2, random_state=42).fit_transform(X)
    plt.figure(figsize=(7, 5))
    for c in range(best_k):
        m = df["cluster"] == c
        plt.scatter(pcs[m, 0], pcs[m, 1], label=f"Cluster {c}", alpha=0.8)
    plt.xlabel("PC1")
    plt.ylabel("PC2")
    plt.title("Customer Clusters (PCA 2D projection)")
    plt.legend()
    plt.tight_layout()
    plt.savefig("cluster_pca_plot.png", dpi=120)
    plt.show()


if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
