import joblib
import pandas as pd
from pathlib import Path
m=joblib.load(Path(__file__).parent/'gym_churn_model.joblib')
X=pd.DataFrame([[30,0,1,1200],[30,6,24,1200]],columns=['age','visits_per_week','months_active','monthly_fee_inr'])
a,b=m.predict_proba(X)[:,1]; print(a,b); assert a>.60; assert b<.20
print('Both tests passed')
