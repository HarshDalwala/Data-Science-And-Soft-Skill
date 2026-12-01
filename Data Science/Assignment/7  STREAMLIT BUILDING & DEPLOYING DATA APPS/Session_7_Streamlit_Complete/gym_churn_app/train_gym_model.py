import numpy as np
import pandas as pd
import joblib
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_score,recall_score,f1_score,confusion_matrix
np.random.seed(42)
n=600
X=pd.DataFrame({'age':np.random.randint(18,61,n),'visits_per_week':np.random.randint(0,8,n),'months_active':np.random.randint(1,37,n),'monthly_fee_inr':np.random.choice([800,1200,1800],n)})
p=1/(1+np.exp(-(2.5-.9*X.visits_per_week-.04*X.months_active)))
y=(np.random.rand(n)<p).astype(int)
a,b,c,d=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
model=LogisticRegression(max_iter=1000).fit(a,c); pred=model.predict(b)
print('Precision',precision_score(d,pred),'Recall',recall_score(d,pred),'F1',f1_score(d,pred)); print(confusion_matrix(d,pred))
path=Path(__file__).parent
X.assign(churned=y).to_csv(path/'gym_members.csv',index=False);joblib.dump(model,path/'gym_churn_model.joblib')
