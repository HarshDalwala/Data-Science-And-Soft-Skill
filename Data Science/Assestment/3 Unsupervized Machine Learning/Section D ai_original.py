"""Section D - Step 1: AI-generated K-Means customer segmentation (original version)"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

# 1. Create sample customer data (3 natural groups)
rng = np.random.default_rng(0)
data = pd.DataFrame({
    "monthly_orders": np.concatenate([rng.normal(m, 2, 60) for m in (8, 18, 30)]).round(),
    "avg_spend": np.concatenate([rng.normal(s, 40, 60) for s in (250, 450, 700)]),
    "avg_rating": np.concatenate([rng.normal(r, 0.25, 60) for r in (3.6, 4.2, 4.7)]).clip(1, 5),
})

# 2. Scale features
X = StandardScaler().fit_transform(data)

# 3. Elbow method
ks = range(2, 10)
inertias = [KMeans(n_clusters=k, n_init=10, random_state=42).fit(X).inertia_ for k in ks]
plt.plot(list(ks), inertias, marker="o")
plt.xlabel("Number of clusters (k)")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.show()

# 4. Final model (k chosen from the elbow plot)
optimal_k = 3
km = KMeans(n_clusters=optimal_k, n_init=10, random_state=42).fit(X)
data["cluster"] = km.labels_

# 5. Centroids and counts
centroids = pd.DataFrame(km.cluster_centers_, columns=["monthly_orders", "avg_spend", "avg_rating"])
for c in range(optimal_k):
    print(f"Cluster {c}: {(km.labels_ == c).sum()} customers")
    print(centroids.loc[c].round(2).to_string(), "\n")

# 6. PCA visualisation
pcs = PCA(n_components=2).fit_transform(X)
for c in range(optimal_k):
    m = km.labels_ == c
    plt.scatter(pcs[m, 0], pcs[m, 1], label=f"Cluster {c}")
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("Clusters in PCA space")
plt.legend()
plt.show()
