-- One invoice group per month, currency, provider and fictional account.
CREATE VIEW actual AS
SELECT m,c,p,a,COUNT(*) AS lines,SUM(billed) AS billed,SUM(effective) AS effective,
       SUM(CASE WHEN category='Credit' THEN billed ELSE 0 END) AS credits
FROM charges GROUP BY m,c,p,a;

-- A deliberate inner join illustrates survivorship bias when a group disappears.
CREATE VIEW paired AS
SELECT m,c,p,a,expected,billed FROM invoices JOIN actual USING(m,c,p,a);

-- The expected list retains missing groups. A second pass flags unexpected ones.
CREATE VIEW exceptions AS
SELECT m,c,p,a,expected,billed,
       CASE WHEN billed IS NULL THEN 'MISSING' ELSE 'DIFFERENCE' END AS issue
FROM invoices LEFT JOIN actual USING(m,c,p,a)
WHERE billed IS NULL OR expected<>billed
UNION ALL
SELECT m,c,p,a,expected,billed,'UNEXPECTED'
FROM actual LEFT JOIN invoices USING(m,c,p,a) WHERE expected IS NULL;

-- Sum each department before joining budgets. Unassigned spend has no budget.
CREATE VIEW dept AS
WITH spend AS (
 SELECT m,c,d,COUNT(*) AS lines,SUM(billed) AS billed,SUM(effective) AS effective
 FROM charges GROUP BY m,c,d
)
SELECT m,c,d,lines,billed,effective,budget,billed-budget AS variance
FROM spend LEFT JOIN budgets USING(m,c,d);
