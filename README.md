# SEREN FinOps Close Lab

[日本語](README.ja.md) · [Executive case study (PDF)](docs/case-study/SEREN_Case_Study_EN.pdf) · [Screenshots](assets/README.md) · [SQL](replay/audit.sql)

**Would you lower the forecast if every invoice you could match agreed with the bill?** In November 2026, USD cloud spend appeared to fall by 35.87%. One missing Azure delivery explained the entire decline. Restoring it put spending **0.78% above October**.

I built this exercise to show how a finance team can challenge a convincing number before acting on it. It uses 36 months of synthetic data for AUREL Engineering Group, a fictional manufacturer. All amounts and decisions are illustrative.

![The missing-delivery experiment shows 143 of 144 groups, with November spending apparently down 35.87%.](assets/screenshots/01-missing-en.png)

## Try it in a browser

1. Choose **Code → Download ZIP** on GitHub, extract the archive and open `index.html` in a browser. The GitHub file viewer shows the HTML source. If the owner enables GitHub Pages, the site opens the same example.
2. Choose **Restore delivery**. The 991 missing lines account for **$89,882.64**. The dot grid counts expected groups across all 36 months and both currencies. The dollars below it cover November 2026 only.
3. Select **Open dashboard**. The separate report uses the complete snapshot. Choose December 2026, then **Open cloud detail**. Switch between USD and JPY to see who owns each variance.

The front page illustrates the two fixed outcomes. The Python replay below calculates them directly from the synthetic inputs.

## What changed the decision?

| November 2026 scenario | Matching pairs | Expected groups matched | USD billed | Change vs. October |
| --- | ---: | ---: | ---: | ---: |
| One delivery omitted | 143 / 143 | 143 / 144 | $157,234.74 | −35.87% |
| Delivery restored | 144 / 144 | 144 / 144 | $247,117.38 | +0.78% |

October was **$245,199.92**. A join that keeps only pairs loses the missing group before the comparison starts. I used an invoice register to define the expected population, then checked for missing, unexpected and unequal groups. The working recommendation is to hold the savings claim until coverage is complete.

**December asks a different question.** All three USD invoice groups match, yet billed cost exceeds budget by **$25,580.41**. Net department variance is $21,776.47. The other $3,803.94 is unallocated and already included in the total. Start with Corporate's $22,194.33 overrun. Keep JPY separate.

[![December management overview with cloud, AI, supplier and profitability measures.](assets/screenshots/02-overview-en.png)](assets/screenshots/02-overview-en.png)

## Reproduce the controls

Python 3.10+ with its standard library. Run from the repository root. Both commands work offline.

```powershell
py -3 -I .\demo\tools\verify.py
py -3 -I .\replay\review.py
```

On macOS or Linux use `python3 -I demo/tools/verify.py` and `python3 -I replay/review.py`.

- [Snapshot verifier](demo/tools/verify.py) checks the packaged file digests, compares CSV and HTML data, and recomputes cloud totals in SQLite. Look for `SQLITE PASS`.
- [Replay](replay/review.py) loads 113,840 charge lines, 144 invoice amounts and 324 budgets into an in-memory database. It compares the intact data with three shipped summaries, omits one group, detects the exception, rolls back and repeats the checks. The final line starts with `PASS`. No source files change.
- [SQL views](replay/audit.sql) expose the difference between a paired match and complete coverage. The replay key is month, currency, provider and account. Budgets are aggregated separately by month, currency and department. Currency values use integer minor units.

## System architecture

![Three local paths for the SQLite replay, offline report checks and optional Power BI or Excel import.](docs/architecture/system-en.png)

[Editable SVG](docs/architecture/system-en.svg) · [Data definitions](demo/README.md) · [BI templates](demo/connectors/) · [Replay inputs](replay/input/)

For Excel or Power BI, copy each Power Query template into a blank query. Change the example directory to your local `demo/data` directory in the **editor**. Keep the four views separate. Joining on month alone can multiply costs and budgets. The Power BI examples include 11 DAX measures. The browser reports contain static copies of the data. They do not refresh when a CSV changes.

## Scope and authorship

I designed the control logic, scenario, reporting views and management questions for this portfolio. The cloud example uses simulated AWS, Azure and Google Cloud entries. The replay inputs retain only the fields needed for the exercise, with generated line numbers. The separate AI, purchasing and profitability views use monthly summaries. Full application servers, original transaction systems, signed invoices and private Power BI workbooks are outside this release.

The optional legacy rebuild utility under `demo/tools` requires the original scenario archive. The two commands above and the browser demo are self-contained. No API keys, cloud access or paid services are needed.

**Atsushi Mano, MBA** · Founder & CEO, SEREN Co., Ltd.
