import numpy as np
import pandas as pd
import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error,r2_score
np.random.seed(42)
n=1000
X=pd.DataFrame({'age_years':np.random.randint(1,13,n),'km_driven':np.random.randint(2000,90001,n),'engine_cc':np.random.randint(100,351,n),'owners':np.random.randint(1,4,n)})
y=90000+280*X.engine_cc-4500*X.age_years-.35*X.km_driven-3000*(X.owners-1)+np.random.normal(0,4000,n)
a,b,c,d=train_test_split(X,y,test_size=.2,random_state=42)
model=RandomForestRegressor(n_estimators=100,max_depth=8,random_state=42).fit(a,c)
print('MAE:',mean_absolute_error(d,model.predict(b)),'R2:',r2_score(d,model.predict(b)))
p=Path(__file__).parent
X.assign(price_inr=y).to_csv(p/'two_wheeler_listings.csv',index=False)
joblib.dump(model,p/'two_wheeler_model.pkl')
for row in [[3,15000,150,1],[8,60000,125,2]]: print(row,model.predict(pd.DataFrame([row],columns=X.columns))[0])
