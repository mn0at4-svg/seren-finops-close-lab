# 143 matched. 144 expected.

**Atsushi Mano, MBA · SEREN Co., Ltd.**  
This FinOps case uses 36 months of synthetic data for AUREL Engineering Group, a fictional manufacturer.

[Read the four-page case (PDF)](SEREN_Case_Study_EN.pdf) · [Try the live demo](https://mn0at4-svg.github.io/seren-finops-close-lab/) · [日本語版PDF](SEREN_Case_Study_JA.pdf) · [日本語デモ](https://mn0at4-svg.github.io/seren-finops-close-lab/#ja)

## Would you lower the forecast?

**Hold the proposed cut.** I removed 991 Azure charge lines while keeping the invoice register intact. Every remaining pair matched. The missing charges accounted for **36.37% of November’s USD bill** once restored.

| November 2026 | Groups matched across 36 months | USD billed in November | Change from October |
| --- | ---: | ---: | ---: |
| One Azure file missing | 143 of 144 | $157,234.74 | −35.87% |
| All charges restored | 144 of 144 | $247,117.38 | +0.78% |

The count covers both currencies. The trend compares November with October’s USD bill of **&#36;245,199.92**. The missing **&#36;89,882.64** measures a deliberate omission in the test. The exercise makes no claim of realized savings.

## Who should explain the December variance?

All three USD invoices matched. [December’s cloud detail](https://mn0at4-svg.github.io/seren-finops-close-lab/demo/SEREN_AUREL_9E.html#2026-12-en) shows spending **10.23% over budget**. Ask Corporate, Procurement and Support for a breakdown by service. Together they account for 75.4% of the excess across the five departments over budget, before offsets.

| December 2026 | USD |
| --- | ---: |
| Five departments over budget | +$77,752.33 |
| Three departments under budget | −$55,975.86 |
| Net department variance | +$21,776.47 |
| Unallocated charges already in the bill | +$3,803.94 |
| **Total billed less budget** | **+&#36;25,580.41** |

Assign unallocated charges once. Allocating them leaves the company total unchanged. Review the ¥79,800 underspend separately in JPY.

## What I built

I designed the invoice and budget controls, implemented the [SQL checks](../../replay/audit.sql) and [Python replay](../../replay/review.py), and built the [management dashboard](https://mn0at4-svg.github.io/seren-finops-close-lab/demo/START.html). I also prepared [four Power Query templates and 11 Power BI measures](../../demo/connectors/). The [reproduction guide](../../README.md#reproduce-the-controls-offline) uses Python 3.10+ and SQLite to run the checks locally.

The replay covers 113,840 charge lines, 144 invoice groups and 324 budgets. The AI, purchasing and profitability views use [monthly summaries](../../demo/README.md). The browser shows two fixed November outcomes and opens the complete dashboard. The Python replay recalculates both outcomes from the inputs.

## 日本語要約

**11月の費用見通しの引き下げを保留します。** 架空の製造業AUREL社の合成データを使い、請求台帳を残したままAzureの明細991行を除外しました。36か月・2通貨で照合できた143組の金額はすべて一致しましたが、請求台帳には144組ありました。

欠けていた89,882.64ドルは、復元後の11月の米ドル建て請求額の36.37%に相当します。明細を戻すと、前月比は35.87%減から0.78%増に転じました。実際のコスト削減額を示す事例ではありません。

**12月は予算超過の要因を確認します。** 米ドル建ての請求3組がすべて一致しても、予算を25,580.41ドル超過しました。予算を超えた5部門の超過額は合計77,752.33ドルです。その75.4%を占めるコーポレート・購買・サポートの3部門に、サービス別の内訳を確認します。未配賦の3,803.94ドルは請求総額に含まれています。円建ての予算差額は別に評価します。

[12月のクラウド明細](https://mn0at4-svg.github.io/seren-finops-close-lab/demo/SEREN_AUREL_9E.html#2026-12-ja) · [日本語で再現手順を読む](../../README.ja.md#手元で再現する) · [画面集](../../assets/README.md)
