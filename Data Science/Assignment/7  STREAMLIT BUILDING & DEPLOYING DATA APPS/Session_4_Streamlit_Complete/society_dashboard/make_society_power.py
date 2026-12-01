import numpy as np
import pandas as pd
from pathlib import Path
np.random.seed(42)
rows=[]
for month in pd.date_range('2024-01-01',periods=24,freq='MS'):
    for block,base in zip('ABCD',[1800,2100,2400,2600]):
        units=round(base+300*(4<=month.month<=6)+np.random.normal(0,80))
        rows.append([month,block,units,units*7.5])
pd.DataFrame(rows,columns=['month','block','units_kwh','bill_inr']).to_csv(Path(__file__).parent/'society_power.csv',index=False)
