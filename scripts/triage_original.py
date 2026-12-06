import csv,re,collections,pathlib,sys
base=pathlib.Path(__file__).resolve().parents[1]
out=base/'data/processed'
read=lambda path:list(csv.DictReader(open(path,encoding='utf-8-sig',newline='')))
raw=read(base/'data/raw/openalex_S2.csv')
if raw and 'Abstract' not in raw[0]:
    sys.exit('This optional script requires the original S2 export including abstracts. Use build_tables.py and demographics.py for the public snapshot.')
prior=read(base/'data/processed/r2_screening_log.csv')
old={r['OpenAlex ID']:r for r in prior if r['OpenAlex ID']}
# Decisions from the additional title/abstract review (6 December 2026).
# IDs are zero-based row indices in the original S2 export; preserved alongside Work ID.
new={
343:('Provisional inclusion','Psychiatric vignette task with ratings before/after LLM assistance','Healthcare','AI assistance / workflow','Experiment / comparative evaluation','12 psychiatrists','Agreement, weighted kappa, switch rate','https://pubmed.ncbi.nlm.nih.gov/42613010/'),
431:('Provisional inclusion','Clinical decision-task comparison of three interaction protocols','Healthcare','Output presentation / verification','Experiment / comparative evaluation','96 medical residents','Accuracy, confidence, time, reliance','https://doi.org/10.3390/make8070216'),
1283:('Provisional inclusion','Simulated clinical decisions under different recommendation/explanation conditions','Healthcare','Output presentation / verification','Experiment / comparative evaluation','34 medical students','Diagnostic accuracy, exam selection, time',''),
324:('Provisional inclusion','Implemented sepsis alert evaluated through human performance and clinician interviews','Healthcare','AI assistance / workflow','Experiment / comparative evaluation','40 clinicians interviewed','Trust, workload, situation awareness, agreement','https://pubmed.ncbi.nlm.nih.gov/40694809/'),
1119:('Provisional inclusion','Randomized simulation of diagnostic copilot vs unaided consultation','Healthcare','AI assistance / workflow','Experiment / comparative evaluation','13 physicians','Top-3 diagnostic accuracy, overreliance','https://pubmed.ncbi.nlm.nih.gov/42771885/'),
1461:('Provisional inclusion','Qualitative evidence on AI timing and roles in melanoma decisions','Healthcare','AI assistance / workflow','Qualitative study','30 clinicians','Themes on timing, clinical judgment and AI roles','https://derma.jmir.org/2025/1/e63923'),
1060:('Provisional inclusion','Empirical study of AI advice correctness and time pressure in simulated defence decisions','Defence','Advice reliability / errors','Experiment / comparative evaluation','Military cadets and officers; N not recorded','Advice acceptance, moral judgment, responsibility','https://doi.org/10.1038/s41598-026-69263-2'),
712:('Provisional inclusion','Randomized comparison of unassisted and LLM-assisted pediatric decisions','Healthcare','AI assistance / workflow','Experiment / comparative evaluation','30 pediatricians (abstract repeats phrase; verify full text)','Accuracy, confidence, response change','https://doi.org/10.1186/s12911-026-03818-1'),
1478:('Provisional inclusion','Comparison of AI-supported and independent psychotherapy tasks','Healthcare','AI assistance / workflow','Experiment / comparative evaluation','13 mental health professionals','Perceived competence, autonomy, interview themes',''),
1335:('Pending','Relevant empirical diagnostic task; verify whether proceedings chapter qualifies under IC2','','','','','','https://doi.org/10.1007/978-3-032-08317-3_11'),
192:('Pending','Training study; verify formal publication version (Zenodo DOI) and decision task','','','','','',''),
1079:('Pending','Vignette-based reliance index; clarify design factor and whether AI advice was actually presented','','','','','',''),
283:('Pending','Relevant child-protection experiment; verify conference publication and date at publisher','','','','','',''),
206:('Pending','Relevant reliability experiment; publisher and OpenAlex date may differ; verify cutoff','','','','','','https://www.sciencedirect.com/science/article/pii/S2451958826004550'),
1107:('Pending','Image-classification experiment; verify whether tasks specifically represent high-stakes decisions','','','','','',''),
683:('Pending','Clinical nursing mixed-methods study; clarify whether specific AI decision workflows meet IC5','','','','','',''),
640:('Pending','Interviews on AI in cancer care; verify task-specific decision evidence beyond general adoption','','','','','',''),
1271:('Pending','Dental AI trust interviews; verify actual decision context and conference publication','','','','','',''),
974:('Pending','ECG integration interviews; verify task-specific reliance evidence and design factor','','','','','',''),
1058:('Pending','Neonatologist trust interviews; verify concrete decision-task or interface evidence','','','','','',''),
813:('Excluded','EC1: review rather than primary empirical research','','','','','',''),
1534:('Excluded','EC3/EC4: general stakeholder requirements and trust survey, no clear evaluated decision task','','','','','',''),
1:('Excluded','EC1: secondary synthesis (review)','','','','','',''),
1438:('Excluded','EC1: conceptual model based on literature, no primary empirical study in abstract','','','','','',''),
279:('Excluded','EC4: education and attitudes survey, no evaluated AI-assisted decision task or design intervention','','','','','',''),
735:('Excluded','EC1: secondary analysis of existing datasets and conceptual framework, repository DOI','','','','','',''),
463:('Excluded','EC4: general clinician attitudes survey without evaluated decision task','','','','','',''),
751:('Excluded','EC4: conference discussion abstract without empirical results','','','','','',''),
797:('Excluded','EC1: conceptual synthesis/framework without primary empirical evaluation','','','','','',''),
1173:('Excluded','EC1: ethical argument without primary empirical evaluation','','','','','',''),
}
secondary=re.compile(r'\b(?:systematic (?:literature )?review|scoping review|narrative review|umbrella review|meta-analysis|bibliometric analysis|literature review|integrative review|rapid review|mapping study|systematic mapping)\b',re.I)
patterns=[re.compile(x,re.I) for x in [r'\b(?:participants|physicians|radiologists|clinicians|judges|nurses|pharmacists|students|decision makers|decision-makers|human subjects|professionals)\b',r'\b(?:experiment\w*|randomi[sz]\w*|reader study|crossover|within.subject|between.subject|survey|interviews|vignette\w*)\b',r'\b(?:automation bias|over.?reliance|appropriate reliance|incorrect advice|trust calibration|algorithmic advice|AI advice|AI recommendations|confidence scores?)\b']]
rows=[]; new_extraction=[]
for i,r in enumerate(raw):
 w=r['Work ID']; a=r['Abstract']; t=r['Title']; stage=''; status=''; reason=''; flag=''; ref=''; score=''
 if not ('2015-01-01'<=r['Date']<='2026-11-24'): stage='Metadata';status='Excluded';reason='IC1: date outside original search window'
 elif r['Language']!='en': stage='Metadata';status='Excluded';reason='IC1: language not English'
 elif r['Type'] not in ['article','conference-paper']: stage='Metadata';status='Excluded';reason='IC2: ineligible indexed document type'
 elif w in old: stage='R2 title/abstract';status=old[w]['Status'];reason=old[w]['Reason']
 elif i in new:
  stage='R3 title/abstract'; status,reason,domain,factor,method,participants,metrics,ref=new[i]
  if status=='Provisional inclusion': new_extraction.append({'OpenAlex ID':w,'Title':t,'Author':r['Author'],'Year':r['Year'],'DOI':r['DOI'],'Source':r['Source'],'Domain':domain,'Factor group':factor,'Method group':method,'Participants':participants,'Metrics':metrics,'Evidence basis':'Exported abstract; full-text eligibility pending','External reference checked':ref})
 else:
  stage='R3 automated prioritisation';status='Not individually screened';reason='Awaiting individual review'
  if secondary.search(t): flag='Review-like title; check EC1'
  elif not a.strip(): flag='Abstract unavailable; retrieve or inspect title'
  else:
   score=sum(min(4,len(p.findall(a)))*m for p,m in zip(patterns,[1,1,2]))+2*len(re.findall(r'\b(?:trust|reliance|bias|decision|explanation|confidence)\b',t,re.I))
   flag='Higher priority' if score>=5 else 'Other title/abstract; no automatic exclusion'
 rows.append({'Export row (0-based)':i,'OpenAlex ID':w,'Title':t,'DOI':r['DOI'],'Date':r['Date'],'Language':r['Language'],'Type':r['Type'],'Stage':stage,'Status':status,'Reason':reason,'Priority flag':flag,'Priority score':score,'External reference checked':ref})
for filename,rr in [('r3_pass1_ledger.csv',rows),('r3_pass1_extraction.csv',new_extraction)]:
 with open(out/filename,'w',encoding='utf-8-sig',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=list(rr[0]));writer.writeheader();writer.writerows(rr)
print('Stage counts:',collections.Counter(r['Stage'] for r in rows))
print('R3 decisions:',collections.Counter(r['Status'] for r in rows if r['Stage']=='R3 title/abstract'))
print('Priority flags:',collections.Counter(r['Priority flag'] for r in rows if r['Stage']=='R3 automated prioritisation'))
assert sum(r['Stage']=='R3 title/abstract' for r in rows)==len(new)
