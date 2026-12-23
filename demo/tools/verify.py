"""Offline, read-only AUREL control check. Python 3.10+ with no additional packages."""
from collections import Counter
from contextlib import closing
import csv, hashlib, json, re, sqlite3, sys
from decimal import Decimal
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
COLS={'FactMonthly':144,'SourceStatus':144,'Portfolio':72,'DepartmentReview':360}
def require(flag,message):
    if not flag:raise ValueError(message)
def amount(r,k):
    v=r[k]
    require(re.fullmatch(r'-?(?:0|[1-9][0-9]{0,11})',v),'Missing or invalid integer in '+k)
    return int(v)
def verify(root=ROOT,hashes=True):
    db=sqlite3.connect(':memory:')
    with closing(db):
        db.executescript('''
        create table f(m text,c text,pr text,a text,n integer,b integer,e integer,cr integer,i integer,primary key(m,c,pr,a));
        create table d(m text,c text,dep text,n integer,b integer,e integer,bd integer,primary key(m,c,dep));
        create table s(m text,pr text,a text,n integer,primary key(m,pr,a));
        create table p(m text,c text,n integer,b integer,e integer,cr integer,i integer,bd integer,un integer,pr integer,primary key(m,c));
        ''')
        dash=(root/'SEREN_AUREL_9E.html').read_text(encoding='utf8')
        packed=json.loads(dash.split('const data=',1)[1].split(';',1)[0])
        seen={'p':[],'v':[],'d':[]}
        for name,count in COLS.items():
            with (root/'data'/(name+'.csv')).open(encoding='utf-8-sig',newline='') as fp:
                records=list(csv.DictReader(fp,strict=True))
            require(len(records)==count,'Unexpected row count in '+name)
            for r in records:
                require(r['Evidence']=='SYNTHETIC_ONLY' and None not in r and None not in r.values(),'Evidence or column boundary')
                m=r['MonthStart']
                require(re.fullmatch('202[456]-(0[1-9]|1[0-2])-01',m),'Invalid month')
                n=amount(r,'FocusRows')
                require(n>0,'Missing detail')
                if name=='SourceStatus':
                    require((r['DataState'],r['ControlType'],r['Reconciliation'],r['Alert'])==('LOADED_SCENARIO','INVOICE','MATCHED_IN_SCOPE','NONE'),'Source state')
                    require(r['Groups']==r['CurrencyGroups']=='1' and not r['ObservedUTC'],'Status grouping')
                    db.execute('insert into s values(?,?,?,?)',(m,r['Provider'],r['AccountAlias'],n))
                    continue
                c=r['Currency'];x=amount(r,'Scale')
                require((c,x) in [('USD',2),('JPY',0)],'Currency scale')
                b,e=[amount(r,k+'Minor') for k in ('Billed','Effective')]
                feature=dict(m=m[:7],c=c,b=b,e=e,n=n)
                if name!='DepartmentReview':
                    i,cr,delta=[amount(r,k+'Minor') for k in ('Reference','Credits','BilledMinusReference')]
                    require(b==i and delta==0,'Invoice difference')
                    feature.update(i=i,cr=cr)
                if name=='FactMonthly':
                    require(r['ReferenceType']=='INVOICE' and r['Reconciliation']=='MATCHED_IN_SCOPE' and r['Scope']=='AUREL','Control type')
                    require(amount(r,'EffectiveMinusBilledMinor')==e-b and not r['StandardCost'] and r['CreditBasis']=='CREDIT_LINES_INCLUDED','Cost basis')
                    for k in ['Billed','Effective','Credits','Reference','BilledMinusReference','EffectiveMinusBilled']:
                        require(Decimal(r[k])*10**x==amount(r,k+'Minor'),'Amount conversion')
                    pr,a=r['Provider'],r['AccountAlias']
                    require((pr,c,a) in [('GCP','JPY','AUREL-JP')]+[(v,'USD','AUREL-GLOBAL') for v in ('GCP','AWS','Azure')],'Account scope')
                    db.execute('insert into f values(?,?,?,?,?,?,?,?,?)',(m,c,pr,a,n,b,e,cr,i))
                    seen['v'].append(dict(feature,k=pr))
                elif name=='DepartmentReview':
                    dep=r['Department'];bd=None
                    if dep=='UNALLOCATED':
                        require(r['BudgetMinor']==r['BilledMinusBudgetMinor']=='' and r['BudgetStatus']=='UNALLOCATED','Unassigned amount')
                    else:
                        bd=amount(r,'BudgetMinor')
                        require(amount(r,'BilledMinusBudgetMinor')==b-bd and r['BudgetStatus']==('OVER' if b>bd else 'UNDER' if b<bd else 'ON_BUDGET'),'Department variance')
                    db.execute('insert into d values(?,?,?,?,?,?,?)',(m,c,dep,n,b,e,bd))
                    seen['d'].append(dict(feature,bud=bd,k=dep))
                else:
                    bd=amount(r,'BudgetMinor');un=amount(r,'UnallocatedMinor');pr=amount(r,'ProviderGroups')
                    require(pr==amount(r,'MatchedGroups') and b-bd==amount(r,'BilledMinusBudgetMinor'),'Portfolio variance')
                    db.execute('insert into p values(?,?,?,?,?,?,?,?,?,?)',(m,c,n,b,e,cr,i,bd,un,pr))
                    seen['p'].append(dict(feature,bud=bd,u=un,a=pr,z=pr))
        require(seen==packed,'Dashboard data differs from the CSV tables')
        def q(sql):return db.execute(sql).fetchall()
        require(q('select m,c,sum(n),sum(b),sum(e),sum(cr),sum(i),count(*) from f group by m,c order by 1,2')==
                q('select m,c,n,b,e,cr,i,pr from p order by 1,2'),'Provider rollup')
        require(q("select m,c,sum(n),sum(b),sum(e),sum(bd),sum(case when dep='UNALLOCATED' then b else 0 end) from d group by m,c order by 1,2")==
                q('select m,c,n,b,e,bd,un from p order by 1,2'),'Budget or department rollup')
        require(q('select m,pr,a,n from s order by 1,2,3')==q('select m,pr,a,n from f order by 1,2,3'),'Source coverage')
        require(q('select count(bd),count(distinct m) from d')==[(324,36)],'Budget count')
        require(q('select c,sum(n),sum(b),sum(e),sum(bd),sum(cr),sum(un) from p group by c order by c')==
            [('JPY',3600,30291600,30291600,32400000,0,0),('USD',110240,903587130,903587130,798000000,-1350000,13836751)],'Baseline')
        view=(root/'START.html').read_text(encoding='utf8')
        embedded=json.loads(view.split('const dataset=',1)[1].split(';',1)[0])
        with (root/'data/ServiceEvidence.csv').open(encoding="utf-8-sig",newline="") as f:
            summary=list(csv.DictReader(f,strict=True))
        require(len(summary)==len(embedded)==36,"Service month count")
        usd={x['m']:x for x in seen['p'] if x['c']=='USD'}
        for i,r in enumerate(summary):
            m=r['Month']
            require(m==f"{2024+i//12}-{i%12+1:02d}" and r["Evidence"]=="SYNTHETIC_ONLY","Service scope")
            row={k:(v if k in ("Month","Evidence") else amount(r,k)) for k,v in r.items()}
            require(embedded[i]==row,"Service display mismatch")
            require((row["BilledCents"],row["BudgetCents"],row["UnallocatedCents"])==(usd[m]["b"],usd[m]["bud"],usd[m]["u"]),"Service cloud link")
            require(row["Successful"]>0 and row["RevenueCents"]>0 and 0<=row["ReviewRequired"]+row["InsufficientEvidence"]<=row["APInvoices"],"Service counts")
        if hashes:
            listing=json.loads((root/'checksums.json').read_text(encoding='utf8'))
            require(set(listing)=={k.relative_to(root).as_posix() for k in root.rglob('*') if k.is_file() and k!=root/'checksums.json' and not k.name.startswith('.') and '__pycache__' not in k.parts},'Digest inventory')
            for k,h in listing.items():
                require(hashlib.sha256((root/k).read_bytes()).hexdigest()==h,'File checksum differs for '+k)
        print('4 WORKFLOWS / 36 MONTHS / DISPLAY INPUTS AND CLOUD LINK PASS')
        print('SYNTHETIC_ONLY / DETAIL ROWS 113840 / CONTROLS 144 / MONTH-CURRENCY GROUPS 72')
        print('BUDGETS 324 / UNALLOCATED GROUPS 36 / DASHBOARD VS CSV PASS / SQLITE PASS')
if __name__=='__main__':
    try:verify()
    except (ValueError,KeyError,sqlite3.Error,OSError,ArithmeticError,IndexError,csv.Error) as e:
        print('STOP:',type(e).__name__,e);sys.exit(2)
