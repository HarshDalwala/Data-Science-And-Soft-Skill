# Section B - Task 3: Order Demand Classification Network (also saves model for Task 4)
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
import json
import numpy as np, pandas as pd, matplotlib.pyplot as plt, tensorflow as tf
from sklearn.model_selection import train_test_split
from tensorflow.keras import layers
from tensorflow.keras.utils import to_categorical

tf.keras.utils.set_random_seed(42)
rng = np.random.default_rng(42)
n = 3000
hour, day, temp = rng.integers(0, 24, n), rng.integers(0, 7, n), rng.uniform(10, 45, n)
# Demand rises at lunch/dinner, on weekends and in hot weather
score = (2.5 * np.isin(hour, [12, 13, 14, 19, 20, 21]) + 1.2 * (day >= 5)
         + 0.04 * (temp - 10) + rng.normal(0, 0.3, n))
label = np.digitize(score, np.quantile(score, [0.4, 0.75]))  # 0 Low, 1 Medium, 2 High
pd.DataFrame({"hour_of_day": hour, "day_of_week": day, "temperature_celsius": temp.round(1),
              "demand": label}).to_csv("demand_data.csv", index=False)

X = np.column_stack([hour, day, temp]).astype("float32")
y = to_categorical(label, 3)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=label)

norm = layers.Normalization()  # scaling is saved inside the model
norm.adapt(X_train)
model = tf.keras.Sequential([
    tf.keras.Input(shape=(3,)), norm,
    layers.Dense(64, activation="relu"), layers.Dropout(0.3),
    layers.Dense(32, activation="relu"), layers.Dropout(0.3),
    layers.Dense(3, activation="softmax")])
model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])
history = model.fit(X_train, y_train, epochs=30, validation_split=0.2, verbose=2)

print(f"Final test accuracy: {model.evaluate(X_test, y_test, verbose=0)[1]:.4f}")
model.save("demand_model.keras")
with open("history.json", "w") as f:
    json.dump(history.history, f)

plt.plot(history.history["accuracy"], label="Training")
plt.plot(history.history["val_accuracy"], label="Validation")
plt.xlabel("Epoch"); plt.ylabel("Accuracy"); plt.title("Training vs Validation Accuracy")
plt.legend(); plt.savefig("accuracy_plot.png"); plt.show()
