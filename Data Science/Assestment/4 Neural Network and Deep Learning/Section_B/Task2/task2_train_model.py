# Creates delivery_model.pkl for Task 2 (synthetic data)
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
import joblib, numpy as np
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(42)
n = 1000
X = np.column_stack([rng.uniform(1, 50, n), rng.uniform(100, 3000, n), rng.integers(0, 4, n)])
extra = np.array([0, 3, 8, 5])[X[:, 2].astype(int)]  # evening is slowest
y = 12 + 1.7 * X[:, 0] + 0.002 * X[:, 1] + extra + rng.normal(0, 3, n)
joblib.dump(LinearRegression().fit(X, y), "delivery_model.pkl")
print("Saved delivery_model.pkl")
