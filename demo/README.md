# AUREL Engineering Group | FinOps Close Lab

**Synthetic data only.** AUREL is a fictional company. The archive contains 36 scenario months from January 2024 through December 2026. It runs locally without cloud accounts, logins or network access.

Open `START.html` locally. Pick a month to review the same fictional company from four perspectives. Follow **Open cloud detail** for the budget and invoice checks. Switch the detail between USD and JPY, with each currency kept separate. Choose 日本語 for Japanese.

## Four questions for the December review

| Decision | December 2026 evidence | Action |
| --- | --- | --- |
| Power BI / FinOps Close Lab | USD invoices tie. Spend exceeds budget by $25,580.41. | Ask Corporate to explain the main overrun and assign unallocated charges once. |
| SEREN AI FinOps | A successful task costs $0.54 in AI charges and $3.58 including review. | Measure the effect of review time before promising cash savings. |
| Operational Intelligence | Of 720 supplier invoices, 16 need review and 8 lack evidence. | Check receiving records before treating an exception as a loss. |
| AI Data Analyst Studio | EBITDA is $3,209,963.50 on $27,500,000 in revenue, a margin of 11.67%. | Use the ledger for profitability. It already contains review labor and cloud expense. |

The page summarizes results from the four workflows. The download contains the offline reports, summarized synthetic data, checks and BI import examples. It excludes application servers and source transaction ledgers.


## Why can a reconciled month still be over budget?

In the December 2026 USD scenario, the three cloud invoices agree with the charge data. Costs exceed budget by **$25,580.41**. Corporate has the largest departmental overrun at **$22,194.33**, while Engineering comes in **$29,660.50** under budget. Another **$3,803.94** is awaiting allocation. That amount already counts toward the company total. Assigning an owner changes department reporting and leaves total spend unchanged.

| December 2026 | USD | JPY |
| --- | ---: | ---: |
| Billed | 275,580.41 | 820,200 |
| Invoice amount | 275,580.41 | 820,200 |
| Billed less invoice | 0.00 | 0 |
| Effective | 285,580.41 | 820,200 |
| Credit lines already included | −1,500.00 | 0 |
| Budget | 250,000.00 | 900,000 |
| Billed less budget | +25,580.41 | −79,800 |
| Unallocated, included in billed | 3,803.94 | 0 |

Azure accounts for the $10,000 difference between effective and billed cost that month. The invoice check uses billed cost. A credit already reflected in billed cost must only count once.

## Data contract

Each CSV is an independent view. The four cloud views have separate Power Query examples. Keep these tables separate. Joining on the month alone duplicates costs and budgets.

| File in data/ | Row key | Rows | Purpose |
| --- | --- | ---: | --- |
| ServiceEvidence.csv | Month | 36 | Monthly USD management measures across four workflows |
| Portfolio.csv | MonthStart, Currency | 72 | Portfolio results, control counts and signed budget variance |
| FactMonthly.csv | MonthStart, Currency, Provider, AccountAlias | 144 | Invoice checks, charge counts and effective cost |
| DepartmentReview.csv | MonthStart, Currency, Department | 360 | 324 unique departmental budgets and 36 rows for unallocated charges |
| SourceStatus.csv | MonthStart, Provider, AccountAlias | 144 | Evidence type, control basis and coverage |

All records carry `SYNTHETIC_ONLY`. The source is the AUREL STEP 8 Hotfix 1 scenario. Its inputs are 113,840 charges, 144 synthetic invoice records and 324 budgets. Each department budget appears once for the applicable month and currency. No budget was assigned to a provider.

* `Minor` columns are integers. Divide by 10 raised to `Scale` for display. USD uses 2, JPY uses 0. Never add different currencies.
* A positive `BilledMinusBudgetMinor` indicates an overrun. The bridge is the sum of department variances plus unallocated charges. The unallocated row has an empty budget and variance.
* `BilledMinusReferenceMinor` is evaluated for each invoice group. The match count prevents positive and negative differences from cancelling in a grand total.
* `FactMonthly` and `SourceStatus` share field names with the local validation workflow. These files cover complete scenario months. Blank observation times are intentional because this scenario has no live data collection.
* The scenario includes nine signed credit lines. The field `StandardCost` is empty because this scenario uses an invoice as the control. `FocusRows` counts scenario charge lines.

## Reproduce the checks

From the extracted folder, run the following offline integrity check with Python 3.10 or later. It reads the shipped CSV files, checks the values embedded in the dashboard, recomputes totals with SQLite and checks the file digests. The digests detect file changes within the package and do not establish external authenticity.

```powershell
py -3 -I ".\tools\verify.py"
```

Rebuilding the four cloud CSV files optionally requires the original STEP 8 Hotfix 1 ZIP and a new destination directory. The rebuild tool only accepts the exact scenario archive identified by its SHA-256 digest. It generates CSV files. The delivered dashboard embeds a static copy of those tables.

```powershell
py -3 -I ".\tools\rebuild.py" "$HOME\Downloads\SEREN_AUREL_STEP8_PowerBI_Excel_20261215_Hotfix1.zip" ".\rebuild"
```

For Excel and Power BI, start with `START_JA.md`. The `connectors` directory contains Power Query M templates and DAX measures. The package has no dependency on a cloud provider or proprietary billing credentials.


## Measure definitions

In `ServiceEvidence.csv`, fields ending in Cents are integer USD cents. Successful counts completed AI tasks. AICents plus ReviewCents divided by Successful gives fully loaded cost in cents per successful task. ReviewRequired and InsufficientEvidence count mutually exclusive AP exceptions. EBITDA in cents equals RevenueCents less LaborCents, SubcontractCents, OtherCents and OpexCents. The scenario records depreciation separately. The ledger translates JPY cloud entries at the fixed scenario rate of 150 JPY per USD. The cloud detail retains native amounts.

The 36 monthly records come from the same synthetic case as the scenario's 360 projects, 108,000 AI batches, 25,920 AP invoices and 65,088 ledger rows. The source-side check linked 2,192 AI charge groups, 864 supplier exceptions and 360 departmental cloud allocations. The standalone verification checks the shipped summaries and their display inputs. Reproducing the original line-level work requires the underlying synthetic inputs.
