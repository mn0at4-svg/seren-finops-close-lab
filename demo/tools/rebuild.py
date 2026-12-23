"""Recreate the CSV tables exclusively from the published AUREL STEP 8 Hotfix 1 archive.
Use a NEW output directory. Never append a second run, scrape a folder or ingest live billing.
"""
from __future__ import annotations
from collections import defaultdict
import argparse, csv, hashlib, io, zipfile
from pathlib import Path
ARCHIVE='a64806a740d0bf760c71e8a974fd93f1d2d25293b7683156f5ac9bc1a512c43c'
E='SYNTHETIC_ONLY'
FACT='Evidence Provider Scope AccountAlias MonthStart Currency PeriodCoverage FocusRows Scale Billed Effective EffectiveMinusBilled StandardCost Credits CreditBasis Reference ReferenceType BilledMinusReference Reconciliation BilledCoverage'
STATUS='Evidence Provider Scope AccountAlias MonthStart PeriodCoverage DataState FocusRows Groups GroupBasis CurrencyGroups ControlType Reconciliation ObservedUTC AgeHoursAtBuild ExportStartUTC ExportEndUTC Alert'
FHEAD=FACT+' BilledMinor EffectiveMinor EffectiveMinusBilledMinor CreditsMinor ReferenceMinor BilledMinusReferenceMinor'
DHEAD='Evidence MonthStart Currency Department Scale FocusRows BilledMinor EffectiveMinor BudgetMinor BilledMinusBudgetMinor BudgetStatus'
PHEAD='Evidence MonthStart Currency Scale FocusRows BilledMinor EffectiveMinor CreditsMinor ReferenceMinor BilledMinusReferenceMinor BudgetMinor BilledMinusBudgetMinor UnallocatedMinor ProviderGroups MatchedGroups'
HEADS={'FactMonthly':FHEAD,'SourceStatus':STATUS,'DepartmentReview':DHEAD,'Portfolio':PHEAD}
def need(cond,msg):
    if not cond:raise ValueError(msg)
def cash(n,x):
    return ('-' if n<0 else '')+str(abs(n)//10**x)+(('.'+str(abs(n)%100).zfill(2)) if x else '')
def build(path,dst):
    need(hashlib.sha256(path.read_bytes()).hexdigest()==ARCHIVE,'Expected AUREL STEP 8 Hotfix 1 archive')
    need(not dst.exists(),'Choose a new destination')
    vendors=defaultdict(lambda:[0]*6)
    depts=defaultdict(lambda:[0]*3)
    budget={}; controls={}; reference={}
    ids=set(); invoices=set()
    with zipfile.ZipFile(path) as z:
        def table(name):
            return csv.DictReader(io.StringIO(z.read('SEREN_AUREL_STEP8/data/'+name+'.csv').decode('utf-8-sig')))
        for r in table('FactCloudCost'):
            p,a,ref=r['ChargeRef'].split('|')
            need(r['Evidence']==E and p==r['Provider'] and r['ChargeRef'] not in ids and ref,'Detail key')
            ids.add(r['ChargeRef'])
            m,c=r['MonthStart'],r['Currency']
            b,e=int(r['BilledMinor']),int(r['EffectiveMinor'])
            v=vendors[m,c,p,a];v[0]+=1;v[1]+=b;v[2]+=e;v[3]+=b if r['ChargeCategory']=='Credit' else 0
            v[4]+=int(b!=0);v[5]+=int(r['ChargeCategory']=='Credit')
            d=depts[m,c,r['Department']];d[0]+=1;d[1]+=b;d[2]+=e
        for r in table('FactInvoiceControl'):
            k=(r['MonthStart'],r['Currency'],r['Provider'],r['Account'])
            need(k not in controls and r['InvoiceId'] and r['InvoiceId'] not in invoices,'Invoice uniqueness')
            invoices.add(r['InvoiceId']);controls[k]=int(r['InvoiceMinor'])
        for r in table('FactBudget'):
            k=(r['MonthStart'],r['Currency'],r['Department'])
            need(k not in budget and r['Evidence']==E and k[2]!='UNALLOCATED','Budget uniqueness')
            budget[k]=int(r['BudgetMinor'])
        for r in table('ReferenceMonthly'):
            k=(r['month']+'-01',r['currency'])
            need(k not in reference,'Month key')
            reference[k]=[int(r[f+'_minor']) for f in ['billed','effective','unallocated','budget','variance']]
    need(len(ids)==113840 and len(invoices)==144 and len(budget)==324 and len(reference)==72,'Baseline')
    need(controls.keys()==vendors.keys() and set(budget)=={k for k in depts if k[2]!='UNALLOCATED'},'Complete keys')
    result={name:[] for name in HEADS}
    pool=defaultdict(lambda:[0]*7); sources=defaultdict(lambda:[0,0])
    for k in sorted(vendors):
        m,c,p,a=k;n,b,e,cr,nz,cn=vendors[k];i=controls[k]
        x={'USD':2,'JPY':0}[c]
        need(b==i,'Billed vs invoice')
        result['FactMonthly'].append([E,p,'AUREL',a,m,c,'SCENARIO_MONTH',n,x,cash(b,x),cash(e,x),cash(e-b,x),'',cash(cr,x),
                'CREDIT_LINES_INCLUDED',cash(i,x),'INVOICE',cash(b-i,x),'MATCHED_IN_SCOPE','NONZERO_GROUP' if nz else 'ALL_GROUPS_ZERO',
                b,e,e-b,cr,i,b-i])
        a1=pool[m,c]
        for j,v in enumerate([n,b,e,cr,i,1,int(b==i)]):a1[j]+=v
        sources[m,p,a][0]+=n;sources[m,p,a][1]+=1
    for (m,p,a),(n,count) in sorted(sources.items()):
        result['SourceStatus'].append([E,p,'AUREL',a,m,'SCENARIO_MONTH','LOADED_SCENARIO',n,count,'MONTH_CURRENCY',count,
                                       'INVOICE','MATCHED_IN_SCOPE','','','','','NONE'])
    check_dep=defaultdict(lambda:[0]*5)
    for (m,c,d),(n,b,e) in sorted(depts.items()):
        x=2 if c=='USD' else 0
        j=budget.get((m,c,d))
        flag='UNALLOCATED' if j is None else ('OVER' if b>j else 'ON_BUDGET' if j==b else 'UNDER')
        result['DepartmentReview'].append([E,m,c,d,x,n,b,e,j,b-j if j is not None else None,flag])
        for a,v in enumerate([n,b,e,0 if j is None else j,b if d=='UNALLOCATED' else 0]):check_dep[m,c][a]+=v
    need(set(reference)==set(pool)==set(check_dep),'Portfolio key')
    for (m,c),(n,b,e,cr,i,num,matched) in sorted(pool.items()):
        dn,db,de,j,u=check_dep[m,c]
        need((n,b,e)==(dn,db,de) and reference[m,c]==[b,e,u,j,b-j],'ReferenceMonthly')
        result['Portfolio'].append([E,m,c,2 if c=='USD' else 0,n,b,e,cr,i,b-i,j,b-j,u,num,matched])
    dst.mkdir(parents=True)
    for name,rows in result.items():
        heads=HEADS[name].split()
        need(all(len(x)==len(heads) for x in rows),'Schema')
        with (dst/(name+'.csv')).open('x',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f);w.writerow(heads);w.writerows(rows)
        print(name,len(rows))
    print('DETAIL',len(ids),'BUDGETS',len(budget),'CREDIT_LINES',sum(v[5] for v in vendors.values()))
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('archive',type=Path);a.add_argument('output',type=Path)
    ns=a.parse_args();build(ns.archive,ns.output)
