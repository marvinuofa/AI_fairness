# Power BI supplies dataset with the six audit.csv columns.
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import pandas as pd
local = 'dataset' not in globals()
if local:
    dataset = pd.read_csv('audit.csv')
d = dataset.copy()
d = d[d.Dimension == ('race_group' if 'race_group' in d.Dimension.values else 'gender')]
d = d.sort_values('Cohort')
if len(d) != 2:
    raise ValueError('Choose a single Dimension and leave both cohorts visible.')
tn,fp,fn,tp = d[['TN','FP','FN','TP']].sum()
n = tn+fp+fn+tp
fig = plt.figure(figsize=(14,7.875),dpi=110,facecolor='#f2f5f7')
ax = fig.add_axes([0,0,1,1])
ax.set(xlim=(0,1400),ylim=(787.5,0))
ax.axis('off')
ink,grey,teal,red = '#102f45','#486072','#007869','#b64427'
def label(x,y,s,size=12,c=ink,b=False,align='left'):
    ax.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',va='center',ha=align)
def box(x,y,w,h,c='white'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=11',ec='none',fc=c))
label(44,39,'MODEL AUDIT    /    BAR EXAM OUTCOMES',11,teal,True)
label(1356,39,f'LOGISTIC REGRESSION     /     {n:,} TEST RECORDS',10,grey,True,'right')
label(42,90,f'The model identified only {tn} of {tn+fp} students who failed',26,ink,True)
for i,(name,val,note) in enumerate([
    ('Model accuracy',(tp+tn)/n,f'{tp+tn:,} correct predictions'),
    ('Always predict pass',(tp+fn)/n,f'{tp+fn:,} correct predictions'),
    ('Recall for failures',tn/(tn+fp),f'{fp} failures predicted as passes'),
    ('Recall for passes',tp/(tp+fn),f'{fn} passes predicted as failures')]):
    x=44+i*332
    box(x,140,316,141)
    label(x+19,168,name,12,grey,True)
    label(x+17,213,f'{val:.2%}',25,red if i==2 else ink,True)
    label(x+19,255,note,10,grey)
box(44,302,625,393);box(688,302,668,393)
label(66,338,'Predictions by actual outcome',16,ink,True)
label(66,375,'Each row shows the number of students.',11,grey)
for x,t in [(371,'Predicted pass'),(555,'Predicted fail')]:label(x,428,t,11,grey,True,'center')
for y,title,a,b in [(486,'Actually passed',tp,fn),(577,'Actually failed',fp,tn)]:
    label(68,y,title,12,ink,True)
    for x,v,ok in [(371,a,y==486),(555,b,y==577)]:
        box(x-87,y-39,174,78,'#dff4ef' if ok else '#ffede4')
        label(x,y,f'{v:,}',21,teal if ok else red,True,'center')
label(67,660,'Green cells are correct predictions. Orange cells are errors.',10,grey)
label(712,338,'Fairness gaps by '+('race' if d.Dimension.iloc[0]=='race_group' else 'gender'),16,ink,True)
label(712,375,'Absolute differences in percentage points (pp)',11,grey)
rates=[('Predicted pass rate',(d.TP+d.FP)/d[['TN','FP','FN','TP']].sum(axis=1)),
       ('True positive rate',d.TP/(d.TP+d.FN)),('False positive rate',d.FP/(d.FP+d.TN))]
for j,(title,r) in enumerate(rates):
    y=422+j*83
    gap=abs(r.iloc[1]-r.iloc[0])*100
    label(712,y,title,12,ink,True)
    label(1329,y,f'{gap:.2f} pp',13,ink,True,'right')
    ax.barh(y+22,615,left=713,height=9,color='#e7edf1')
    ax.barh(y+22,615*gap/6,left=713,height=9,color=red if j==2 else teal)
    label(713,y+45,'     /     '.join(f'{g.capitalize() if g.islower() else g}  {v:.2%}' for g,v in zip(d.Cohort,r)),10,grey)
label(44,735,'Pass is the positive class. A false positive means the model predicted a pass for someone who failed.',12,ink,True)
label(44,766,'Held-out test set   •   Rates use actual outcomes within each group. Observed gaps alone do not establish discrimination.',10,grey)
if local:
    fig.savefig('dashboard.png',dpi=140)
plt.show()
