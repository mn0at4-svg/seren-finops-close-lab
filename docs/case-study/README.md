# Would you lower the forecast?

**Atsushi Mano, MBA · SEREN Co., Ltd.**  
AUREL Engineering Group is a fictional manufacturer. All amounts are simulated.

[English executive brief · 4 pages](SEREN_Case_Study_EN.pdf) · [日本語版 · 全4ページ](SEREN_Case_Study_JA.pdf) · [Dashboard gallery](../../assets/README.md)

## Recommendation

Hold the proposed forecast reduction. A month can appear cheaper simply because a billing delivery is missing. I tested this by temporarily removing 991 Azure lines while retaining all 144 expected invoice amounts across the three-year scenario.

| Decision point | Evidence | Next action |
| --- | --- | --- |
| Are all expected charges present? | All 143 paired amounts matched. The separate register required one more group worth $89,882.64. | Recover that group and rerun the check. |
| Did USD spending fall? | The November total rose from an incomplete $157,234.74 to $247,117.38 against $245,199.92 in October. | Replace the apparent 35.87% decrease with a 0.78% increase. |
| Can December spending be explained? | Three matching USD invoices coexist with a $25,580.41 overrun. | Ask Corporate for the driver and allocate $3,803.94 already included in billed cost. |

Run [the Python replay](../../replay/review.py) from the [repository instructions](../../README.md). The [SQL views](../../replay/audit.sql) keep the expected group when detail is absent and also flag unexpected groups. A successful test confirms that the control caught the omission. It does not authorize a payment or establish realized savings.

## 日本語要約

11月の削減判断は保留します。予定した144組のうち、届いた143組はすべて一致していました。欠けていたAzureの991行を戻すと、米ドル建ての費用は前月比35.87%減から0.78%増に逆転します。

12月はドル建て3組が一致しても、予算を25,580.41ドル超過しています。コーポレート部門に超過要因を確認し、未配賦の3,803.94ドルを重複させずに振り分けます。合成データを対象にした検証であり、実際の削減実績や支払承認を示すものではありません。
