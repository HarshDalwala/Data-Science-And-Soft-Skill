import sys, joblib, numpy as np
from pathlib import Path
from tensorflow import keras
p=Path(__file__).resolve().parent
x=np.array(sys.argv[1:],dtype=float).reshape(-1,8)
m=keras.models.load_model(p/'best_housing.keras',compile=False)
print(m.predict(joblib.load(p/'housing_scaler.joblib').transform(x),verbose=0).ravel())
