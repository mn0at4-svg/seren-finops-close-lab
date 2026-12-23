# SEREN FinOps Close Lab

**[Try the live demo](https://mn0at4-svg.github.io/seren-finops-close-lab/)** · [Executive case study (PDF)](docs/case-study/SEREN_Case_Study_EN.pdf) · [Architecture](#system-architecture) · [SQL](replay/audit.sql) · [日本語](README.ja.md)

**Every invoice we could check matched the charges. Would you lower the forecast?**

In November 2026, cloud spending in USD appeared to fall **35.87%**. One Azure file was missing. Restoring its 991 charge lines put spending **0.78% above October**. The apparent savings came entirely from missing data.

I built this case for AUREL Engineering Group, a fictional manufacturer, using **113,840 synthetic charges across 36 months**. I designed the invoice checks in Python and SQL, built the dashboard and prepared Power Query and DAX examples for finance teams. All amounts are illustrative.

[![Try the missing-file experiment. Only 143 of 144 expected invoice groups have matching charges.](assets/screenshots/01-missing-en.png)](https://mn0at4-svg.github.io/seren-finops-close-lab/)

## Find the missing charges

1. [Open the demo](https://mn0at4-svg.github.io/seren-finops-close-lab/) and find the empty circle. Each dot represents one expected invoice group across the 36 months and both currencies. The dollar figure covers November 2026 alone.
2. Select **Restore delivery** to bring back **&#36;89,882.64** in Azure charges. Compare the result with October’s **&#36;245,199.92**.
3. Select **Omit 991 lines** to see why the original comparison still reported a perfect match.

| November 2026 | Pairs that agree | Expected groups matched | November USD | Change from October |
| --- | ---: | ---: | ---: | ---: |
| File missing | 143 / 143 | 143 / 144 | $157,234.74 | −35.87% |
| File restored | 144 / 144 | 144 / 144 | $247,117.38 | +0.78% |

An inner join drops any invoice without matching charges. That makes the missing group invisible before the amounts are compared. My [SQL checks](replay/audit.sql) start with the invoice register, flag missing or unequal amounts and check the other direction for unexpected charges.

**Forecast decision.** Hold the savings claim until all expected groups are accounted for. With the file restored, November spending rose by **&#36;1,917.46**.

## Who owns the December overrun?

[Open the dashboard](https://mn0at4-svg.github.io/seren-finops-close-lab/demo/START.html), select **2026-12** and choose **Open cloud detail**. This report always opens with the complete data. Switch between USD and JPY to see each currency against its own budget.

[![Open the dashboard to explore cloud spend, AI task costs, supplier invoices and profitability.](assets/screenshots/02-overview-en.png)](https://mn0at4-svg.github.io/seren-finops-close-lab/demo/START.html)

All three USD invoice groups agree with the charges. Spending still exceeds the USD budget by **&#36;25,580.41**.

- Ask Corporate to explain its **&#36;22,194.33** overrun. After offsets from other departments, the net departmental variance is **&#36;21,776.47**.
- Assign the remaining **&#36;3,803.94** to an owner. It already counts toward total spend, so allocating it should leave the total unchanged.
- Review the **¥79,800** underspend separately. The cloud report keeps USD and JPY in their original currencies.

[Browse all dashboard screenshots](assets/README.md) · [Read the executive case study](docs/case-study/SEREN_Case_Study_EN.pdf)

## System architecture

The browser illustrates the two outcomes. The Python replay calculates them from the charge lines. A separate verifier compares the packaged CSV summaries with the data embedded in the reports.

[![Three paths through the system. Replay the missing data in SQLite, verify the snapshot and import cloud views into Power BI or Excel.](docs/architecture/system-en.png)](docs/architecture/system-en.png)

[Editable diagram (SVG)](docs/architecture/system-en.svg) · [Data definitions](demo/README.md) · [BI templates](demo/connectors/) · [Replay inputs](replay/input/)

| Control | How it works |
| --- | --- |
| Invoice coverage | Compare each month, currency, provider and account with the invoice register. |
| Budget integrity | Aggregate charges by month, currency and department before joining to a single departmental budget. |
| Amount precision | Store USD in cents and JPY in whole yen. Compare each group before summing differences. |

For **Power BI or Excel**, copy each of the four Power Query templates into a separate blank query. Set the folder path to your local `demo/data` in the editor. Joining these views on month alone can duplicate costs and budgets. The [Power BI examples](demo/connectors/Measures.dax.txt) include 11 DAX measures.

## Reproduce the controls offline

Choose **Code → Download ZIP** on GitHub and extract the archive. Open `index.html` for the browser demo. To run the checks, use Python 3.10 or later from the repository root. Both scripts use only the standard library.

```powershell
py -3 -I .\demo\tools\verify.py
py -3 -I .\replay\review.py
```

On macOS or Linux, run `python3 -I demo/tools/verify.py` and `python3 -I replay/review.py`.

- The [snapshot verifier](demo/tools/verify.py) checks file digests, compares the CSV and report data and recomputes cloud totals in SQLite. Look for `SQLITE PASS`.
- The [replay](replay/review.py) loads 113,840 charge lines, 144 invoices and 324 budgets into memory. It checks three summary tables, removes one group, reports the expected `HOLD` and rolls back the change. The final line starts with `PASS`. The input files stay unchanged.

## Scope and authorship

The case uses simulated AWS, Azure and Google Cloud entries from January 2024 through December 2026. The AI, purchasing and profitability views use monthly summaries. The browser reports use embedded data and stay unchanged if you edit a CSV. The public release excludes live cloud connections, actual invoices, private Power BI files and application servers.

The optional `demo/tools/rebuild.py` utility requires the original scenario archive. Everything needed for the browser demo and both checks above is included.

**Atsushi Mano, MBA** · Founder & CEO, SEREN Co., Ltd.
