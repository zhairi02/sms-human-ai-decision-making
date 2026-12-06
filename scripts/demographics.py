from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'data/processed'
d=pd.read_csv(p/'provisional_extraction.csv').fillna('')
raw=pd.read_csv(ROOT/'data/raw/openalex_S2.csv',low_memory=False).fillna('').set_index('Work ID')
v=d[['Study ID','OpenAlex ID','DOI']].copy()
v['Venue']=v['OpenAlex ID'].map(raw.Source); v['Type']=v['OpenAlex ID'].map(raw.Type)
for sid,venue in {'P26':'npj Digital Medicine','P27':'JAMA','P28':'British Journal of Psychology'}.items():
    v.loc[v['Study ID']==sid,['Venue','Type']]=[venue,'article']
v.to_csv(p/'publication_venues.csv',index=False)
ct=pd.crosstab(d.Domain,d['Factor group']).reindex(index=['Healthcare','Justice','Child protection','Identity verification','Defence'],columns=['Output presentation / verification','Advice reliability / errors','AI assistance / workflow'],fill_value=0)
ct.to_csv(p/'domain_factor_counts.csv')
print(ct.to_string()); print(v.Venue.value_counts().to_string()); print(v.Type.value_counts().to_string())
# Multi-label descriptive counts from the extracted metric labels, not full-text coding.
patterns = {
    'Accuracy / performance': r'accuracy|performance|precision|recall|estimation error|mean absolute difference|dice similarity',
    'Behavioural reliance / decision changes': r'reliance|acceptance|adoption|switch|response change|override|susceptibility',
    'Trust': r'\btrust\b',
    'Confidence': r'\bconfidence\b',
    'Time': r'\btime\b',
}
metrics = pd.DataFrame({'Metric family': list(patterns), 'Studies': [d.Metrics.str.contains(pattern,case=False,regex=True).sum() for pattern in patterns.values()]})
metrics.to_csv(p/'metric_family_counts.csv',index=False)
print(metrics.to_string(index=False))
