# SEREN FinOps Close Lab | Dashboard gallery

**[Open the gallery](https://mn0at4-svg.github.io/seren-finops-close-lab/assets/)** · [日本語ギャラリー](https://mn0at4-svg.github.io/seren-finops-close-lab/assets/#ja) · [Executive case study](../docs/case-study/SEREN_Case_Study_EN.pdf) · [日本語版PDF](../docs/case-study/SEREN_Case_Study_JA.pdf)

**Would you lower the forecast if every invoice you could match agreed with the charges?** Start with the missing file, then restore it. The answer changes with a single delivery.

All figures are synthetic. Views 01–04 come from the AUREL Engineering Group demo. Views 05–08 are screenshots of separate portfolio projects with their own assumptions.

すべて合成データです。01〜04は架空の製造会社を題材にしたデモです。05〜08はそれぞれ独立したプロジェクトの画面で、対象期間や前提が異なります。

## 01 · One missing file reversed the trend

| One Azure file missing | All 991 lines restored |
| --- | --- |
| [![143 of 144 expected groups matched when one Azure file was missing.](screenshots/01-missing-en.png)](screenshots/01-missing-en.png) | [![All 144 groups matched after the file was restored.](screenshots/01-restored-en.png)](screenshots/01-restored-en.png) |
| November USD **157,234.74** · **−35.87%** | November USD **247,117.38** · **+0.78%** |
| [欠落時の日本語画面](screenshots/01-missing-ja.png) | [復元後の日本語画面](screenshots/01-restored-ja.png) |

All 143 available pairs agreed. The invoice register called for 144 groups across 36 months and both currencies. Restoring **&#36;89,882.64** in missing charges put November 2026 spending **&#36;1,917.46 above October** in USD. I would hold the proposed forecast cut.

照合できた143組は全件一致しました。ところが、請求台帳が示す予定数は36か月・2通貨で144組です。Azureの明細を戻すと、11月の米ドル建て費用は前月比で増加に転じます。

[Run the experiment](https://mn0at4-svg.github.io/seren-finops-close-lab/) · [日本語で試す](https://mn0at4-svg.github.io/seren-finops-close-lab/#ja) · [Review the SQL](../replay/audit.sql)

## 02 · What needs attention at month-end?

[Open the dashboard](https://mn0at4-svg.github.io/seren-finops-close-lab/demo/START.html) · [日本語画面](screenshots/02-overview-ja.png)

Select December 2026. The dashboard always uses the complete data. The first card shows the cloud budget variance. The others track AI cost per successful task, supplier invoices under review and EBITDA margin.

ダッシュボードは復元後のデータを使います。右上で日本語に切り替え、2026年12月を選びます。4つの指標はそれぞれ単位も判断の目的も異なります。

![December 2026 dashboard with a USD 25,580.41 budget overrun, USD 3.58 per successful AI task, 24 of 720 invoices to review and an 11.67% EBITDA margin.](screenshots/02-overview-en.png)

## 03 · USD reconciliation and budget ownership

[Inspect December in USD](https://mn0at4-svg.github.io/seren-finops-close-lab/demo/SEREN_AUREL_9E.html#2026-12-en) · [日本語画面](screenshots/03-usd-ja.png)

All three invoice groups matched. Start with Corporate’s **&#36;22,194.33** overrun. The **&#36;3,803.94** awaiting allocation already counts toward total spend.

米ドル建ての請求は3組とも一致。まずCorporate部門に予算超過の理由を確認します。未配賦分は総額に含まれているため、配賦時の二重計上に注意します。

![Three invoice groups agree. USD costs exceed budget by 10.23%. Corporate has the largest positive variance.](screenshots/03-usd-en.png)

## 04 · JPY stays separate

[Open December detail and choose JPY](https://mn0at4-svg.github.io/seren-finops-close-lab/demo/SEREN_AUREL_9E.html#2026-12-en) · [日本語画面](screenshots/04-jpy-ja.png)

The yen account has **¥79,800** left in its budget. Keep its variance separate from the dollar overrun.

月を変えずに「JPY」を選択します。円建ての予算90万円に対して請求額は820,200円です。米ドル建ての超過額とは別に評価します。

![December JPY billed cost of 820,200 against a budget of 900,000.](screenshots/04-jpy-en.png)

## 05 · Power BI | Ledger and invoice checks

The slicer selects **August 2025**. FY2026 in the subtitle labels the scenario. Compare effective cost with the ledger, then check invoices against billed costs in the original currencies. The lower table shows only the first invoice rows.

選択月は2025年8月です。上段では台帳と実効コストを照合し、下段では請求通貨ごとに請求書と明細を照合します。下段は一部の行のみ表示しています。

![Power BI screenshot with ledger expense and effective cloud cost both at USD 247,727.86.](screenshots/05-power-bi.png)

## 06 · SEREN AI FinOps | What do five seconds cost?

At 30,000 tasks per month, five extra seconds of review per task add 41 hours and 40 minutes. At an assumed hourly cost of USD 45, that is **USD 1,875** in extra review work.

月3万件の確認作業が1件あたり5秒増えると、時給45ドルの仮定で月1,875ドルの追加コストになります。料金と作業時間は試算用の値です。

![Explorer compares the effects of review time on the monthly cost of three model choices.](screenshots/06-ai-finops.png)

## 07 · SEREN Operational Intelligence | Which quotes count?

The win rate is **69.2%**. Excluding 100 valid but unsuccessful quotes would raise it to 74.0% with no additional orders.

有効見積1,529件のうち受注は1,058件です。失注した見積100件を集計から外すだけで、見かけの受注率は74.0%になります。

![Manufacturing dashboard showing 1,058 wins from 1,529 valid quotes, category performance and historical demand.](screenshots/07-operations.png)

## 08 · SEREN AI Data Analyst Studio | A question for the analyst

Revenue grew and EBITDA margin fell in the example question. I would align the periods, compare cost ratios and reconcile the amounts with the ledger before drawing a conclusion.

ローカル分析ツールの質問例です。利益率が低下した原因を判断するには、比較期間をそろえ、費用の構成と台帳を確認します。

![An analyst interface with a suggested question about rising revenue and falling EBITDA margin. No analysis result is shown.](screenshots/08-analyst.png)

[Project overview](../README.md) · [日本語の概要](../README.ja.md) · [Browse all eight views](https://mn0at4-svg.github.io/seren-finops-close-lab/assets/)

Atsushi Mano, MBA · SEREN Co., Ltd.
