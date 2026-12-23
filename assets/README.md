# SEREN | Dashboard gallery

[Repository overview](../README.md) · [日本語の概要](../README.ja.md) · [Executive PDF](../docs/case-study/SEREN_Case_Study_EN.pdf) · [日本語PDF](../docs/case-study/SEREN_Case_Study_JA.pdf)

All examples are synthetic. Open any image at full size to read the figures. Views 01–04 come directly from the included offline demo. Views 05–08 are separate portfolio screenshots with their own dates and assumptions.

すべて架空の事例です。01〜04は同梱デモを実際に表示した画面です。05〜08は、時期や条件がそれぞれ異なる関連プロジェクトの画面です。

## 01 · Coverage before savings

[日本語画面](screenshots/01-missing-ja.png) · In the extracted repository, open `index.html` and restore the missing delivery. The dots count 144 groups across 36 months. The trend compares November with October in USD only.

![143 of 144 expected groups match. The missing Azure delivery reverses the reported direction of spending.](screenshots/01-missing-en.png)

## 02 · Month-end questions

[日本語画面](screenshots/02-overview-ja.png) · Open the dashboard and choose December 2026. Select any bar to explore another month. The four cards show different metrics, so they cannot be summed.

![December USD budget variance of 25,580.41, loaded AI cost of 3.58 per successful task, 24 supplier exceptions and 11.67% EBITDA margin.](screenshots/02-overview-en.png)

## 03 · December USD

[日本語画面](screenshots/03-usd-ja.png) · In cloud detail compare the three invoice groups, then review the departmental variance. The $3,803.94 awaiting allocation already counts toward billed cost.

![Three invoice checks match and USD spend is 10.23% over budget. Corporate has the largest positive variance.](screenshots/03-usd-en.png)

## 04 · December JPY

[日本語画面](screenshots/04-jpy-ja.png) · Switch to JPY without changing the month. The yen budget and actuals refer to a separate account.

![JPY cost of 820,200 against a 900,000 budget, with 79,800 remaining.](screenshots/04-jpy-en.png)

## 05 · Power BI | Financial reconciliation

The **selected period is August 2025**, as shown in the slicer and table. The design subtitle refers to the FY2026 scenario. The upper check compares ledger cloud expense with effective cost. Only the first rows of the original-currency control table are visible here.

画面の選択月は2025年8月です。上段は台帳と実効コストの照合、下段は通貨別の請求照合の一部です。

![Power BI screenshot for August 2025. Ledger expense and effective cloud cost are both 247,727.86 USD.](screenshots/05-power-bi.png)

## 06 · SEREN AI FinOps | Explorer

This independent scenario models 30,000 tasks a month. An additional five seconds per task costs $1,875 at $45 an hour, enough to outweigh the largest illustrated fee reduction. Prices and timing are example inputs.

モデル料金と確認時間の感度分析です。画面の料金・時間は比較用の仮定です。

![Explorer compares three model choices and plots the effect of extra review time.](screenshots/06-ai-finops.png)

## 07 · SEREN Operational Intelligence

1,058 wins divided by 1,529 valid quotes yields a 69.2% conversion rate. An eligibility rule changes that denominator. The demand chart describes historical patterns.

有効見積1,529件を母数として、受注1,058件の比率を計算しています。需要のグラフは過去の傾向です。

![Manufacturing dashboard with quote conversion by category and monthly demand history.](screenshots/07-operations.png)

## 08 · SEREN AI Data Analyst Studio

The local analysis interface shows an example question about EBITDA margin. The question is an investigation prompt and supplies no evidence of a financial cause.

利益率の変化を調べるための質問画面です。分析結果や原因の確定を示す画面ではありません。

![Local analysis interface with a suggested question about falling margin and rising revenue.](screenshots/08-analyst.png)

The gallery contains screenshots. The offline reports run independently of the original desktop or server applications.
