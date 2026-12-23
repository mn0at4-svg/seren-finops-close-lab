"""Reproduce the AUREL missing-delivery case. Local synthetic files, Python 3.10+."""
import csv
import gzip
import sqlite3
from contextlib import closing
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / 'demo' / 'data'
KEY = ('2026-11-01', 'USD', 'Azure', 'AUREL-GLOBAL')


def require(ok, label):
    if not ok:
        raise ValueError(label)


def rows(path):
    reader = gzip.open if path.suffix == '.gz' else open
    with reader(path, 'rt', encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            require(row.pop('Evidence') == 'SYNTHETIC_ONLY', 'Unexpected source')
            yield row


def load(db):
    db.executescript("""
        CREATE TABLE charges(m TEXT,c TEXT,p TEXT,a TEXT,id INTEGER PRIMARY KEY,
            d TEXT,category TEXT,billed INTEGER NOT NULL,effective INTEGER NOT NULL);
        CREATE TABLE invoices(m TEXT,c TEXT,p TEXT,a TEXT,expected INTEGER NOT NULL,
            PRIMARY KEY(m,c,p,a));
        CREATE TABLE budgets(m TEXT,c TEXT,d TEXT,budget INTEGER NOT NULL,
            PRIMARY KEY(m,c,d));
    """)
    for name, fields, n in [
        ('charges', 'Provider AccountAlias LineNo Department Category BilledMinor EffectiveMinor', 113840),
        ('invoices', 'Provider AccountAlias InvoiceMinor', 144),
        ('budgets', 'Department BudgetMinor', 324)
    ]:
        path = ROOT / 'input' / (name + ('.csv.gz' if name == 'charges' else '.csv'))
        keys = ['MonthStart', 'Currency', *fields.split()]
        values = (tuple(row[k] for k in keys) for row in rows(path))
        marks = ','.join('?' for _ in keys)
        db.executemany(f'INSERT INTO {name} VALUES ({marks})', values)
        require(db.execute(f'SELECT COUNT(*) FROM {name}').fetchone()[0] == n, name)
    db.executescript((ROOT / 'audit.sql').read_text(encoding='utf-8'))
    require(not db.execute('SELECT * FROM exceptions').fetchall(), 'Baseline invoice check')
    require(db.execute("SELECT COUNT(*) FROM dept WHERE budget IS NOT NULL").fetchone()[0] == 324,
            'Budget coverage')


def cross_check(db):
    def summary(name, dims, values):
        for r in rows(DATA / (name + '.csv')):
            yield tuple(r[k] for k in ('MonthStart Currency ' + dims).split()) + tuple(
                int(r[k]) if r[k] else None for k in values.split())

    def compare(sql, name, dims, values):
        actual = list(db.execute(sql + ' ORDER BY 1,2,3,4'))
        require(actual == sorted(summary(name, dims, values)), name + ' differs from input')

    compare('SELECT m,c,p,a,lines,billed,effective,credits,expected FROM actual JOIN invoices USING(m,c,p,a)',
            'FactMonthly', 'Provider AccountAlias', 'FocusRows BilledMinor EffectiveMinor CreditsMinor ReferenceMinor')
    compare('SELECT m,c,d,lines,billed,effective,budget,variance FROM dept', 'DepartmentReview', 'Department',
            'FocusRows BilledMinor EffectiveMinor BudgetMinor BilledMinusBudgetMinor')
    compare("""SELECT m,c,SUM(lines),SUM(billed),SUM(effective),SUM(budget),SUM(billed)-SUM(budget),
                      SUM(CASE WHEN d='UNALLOCATED' THEN billed ELSE 0 END)
               FROM dept GROUP BY m,c""", 'Portfolio', '',
            'FocusRows BilledMinor EffectiveMinor BudgetMinor BilledMinusBudgetMinor UnallocatedMinor')


def report(db, name):
    observed, matches = db.execute('SELECT COUNT(*),SUM(expected=billed) FROM paired').fetchone()
    total = db.execute('SELECT COUNT(*) FROM invoices').fetchone()[0]
    oct_usd, nov_usd = [db.execute("SELECT SUM(billed) FROM charges WHERE c='USD' AND m=?",
                                  (f'2026-{m}-01',)).fetchone()[0] for m in ('10', '11')]
    pct = Decimal(nov_usd - oct_usd) * 100 / oct_usd
    print(f'{name} | matched pairs {matches}/{observed} | expected groups matched {matches}/{total}')
    print(f'Oct USD {Decimal(oct_usd)/100:,.2f} | Nov USD {Decimal(nov_usd)/100:,.2f} | change {pct:+.2f}%')
    return observed, matches, total, oct_usd, nov_usd


def main():
    with closing(sqlite3.connect(':memory:')) as db:
        load(db)
        cross_check(db)
        print('AUREL | SYNTHETIC ONLY | 113840 charges | 324 budgets | 72 month-currency totals verified')
        baseline = report(db, 'INTACT')
        require(baseline == (144, 144, 144, 24519992, 24711738), 'Baseline')
        db.execute('SAVEPOINT trial')
        count = db.execute('DELETE FROM charges WHERE m=? AND c=? AND p=? AND a=?', KEY).rowcount
        require(count == 991, 'Unexpected omitted row count')
        require(report(db, 'OMITTED') == (143, 143, 144, 24519992, 15723474), 'Missing scenario')
        issues = db.execute('SELECT * FROM exceptions').fetchall()
        require(issues == [(*KEY, 8988264, None, 'MISSING')], 'Unexpected exception set')
        print('HOLD | missing Azure Nov USD 89,882.64 | 991 lines omitted in memory')
        db.execute('ROLLBACK TO trial')
        db.execute('RELEASE trial')
        require(report(db, 'RESTORED') == baseline, 'Recovery')
        require(not db.execute('SELECT * FROM exceptions').fetchall(), 'Recovery exceptions')
        cross_check(db)
        print('PASS | expected exception detected and baseline recovered | no input files changed')


if __name__ == '__main__':
    main()
