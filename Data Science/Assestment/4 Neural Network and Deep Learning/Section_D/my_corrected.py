# Section D - MY CORRECTED VERSION (edit this yourself, without AI)
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib.pyplot as plt, tensorflow as tf

rng = np.random.default_rng(1)
X = rng.uniform([100, 1, 5], [2000, 20, 45], (1000, 3)).astype("float32")  # value, distance, prep time
score = X[:, 0] / 2000 + X[:, 1] / 20 + X[:, 2] / 45
y = tf.keras.utils.to_categorical(np.digitize(score, [1.2, 1.8]), 3)
mean, std = X.mean(axis=0), X.std(axis=0)
Xs = (X - mean) / std

model = tf.keras.Sequential([
    tf.keras.Input(shape=(3,)),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(16, activation="relu"),
    tf.keras.layers.Dense(3, activation="softmax")])
model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])
h = model.fit(Xs[:800], y[:800], epochs=20, validation_split=0.2, verbose=0)
for i, acc in enumerate(h.history["accuracy"], 1):
    print(f"Epoch {i}: training accuracy {acc:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, key, title in zip(axes, ["loss", "val_loss"], ["Training loss", "Validation loss"]):
    ax.plot(h.history[key]); ax.set_title(title); ax.set_xlabel("Epoch"); ax.set_ylabel("Loss")
plt.tight_layout(); plt.savefig("loss_curves.png"); plt.show()

model.save("food_priority_model.keras")
loaded = tf.keras.models.load_model("food_priority_model.keras")
p = loaded.predict(Xs[800:801], verbose=0)[0]
print("Predicted:", ["Low", "Medium", "High"][p.argmax()], p.round(3))
