import numpy as np
import pandas as pd
from pathlib import Path
np.random.seed(42)
p=Path(__file__).parent
pd.DataFrame({'student_id':[f'S{i:03}' for i in range(1,151)],'batch':np.random.choice(['Morning','Evening','Weekend'],150),'subject':np.random.choice(['Maths','Science','English'],150),'marks':np.random.normal(62,15,150).clip(0,100).astype(int),'attendance_pct':np.random.randint(50,101,150),'fees_paid':np.random.choice(['Yes','No'],150,p=[.8,.2])}).to_csv(p/'coaching_marks.csv',index=False)
pd.DataFrame({'a':range(5),'b':range(5)}).to_csv(p/'wrong_file.csv',index=False)
