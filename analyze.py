"""Build an aggregate audit from a privately supplied law.csv file."""
import sys
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix

cols = ['pass_bar','race1','gender','lsat','ugpa','fulltime','fam_inc','tier']
df = pd.read_csv(sys.argv[1], usecols=cols).dropna()
df = df[df.gender.isin(['female','male'])].copy()
df['pass_bar'] = pd.to_numeric(df.pass_bar, errors='coerce')
df = df.dropna().copy()
df['race_group'] = df.race1.str.lower().eq('white').map({True:'White',False:'Non-White'})
X = df[['race_group','gender','lsat','ugpa','fulltime','fam_inc','tier']]
y = df.pass_bar.astype(int)
train,test,yt,yv = train_test_split(X,y,test_size=.25,stratify=y,random_state=42)
prep = ColumnTransformer([('cat',OneHotEncoder(handle_unknown='ignore'),['race_group','gender']),
                          ('num',StandardScaler(),list(X.columns[2:]))])
model = make_pipeline(prep, LogisticRegression(max_iter=2000,random_state=42))
pred = model.fit(train,yt).predict(test)
rows = []
for dim in ['race_group','gender']:
    for label in sorted(test[dim].unique()):
        mask = test[dim].eq(label)
        tn,fp,fn,tp = confusion_matrix(yv[mask],pred[mask],labels=[0,1]).ravel()
        rows.append([dim,label,int(tn),int(fp),int(fn),int(tp)])
audit = pd.DataFrame(rows,columns=['Dimension','Cohort','TN','FP','FN','TP'])
assert audit.groupby('Dimension').sum(numeric_only=True).sum(axis=1).eq(len(test)).all()
print(len(df),len(test),audit,sep='\n')
audit.to_csv(Path(__file__).with_name('audit.csv'),index=False)
