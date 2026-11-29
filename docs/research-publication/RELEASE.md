Five synthetic merchant studies follow each application from the funding decision through daily sales, repayments and monitoring.

## Explore a decision

Open the decision workbench to follow merchant 749’s $17,700 request, compare the lender’s two decisions and see why day 91 triggered an alert. Use the finder to explore any merchant in any of the five studies. [Open the decision workbench](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/)

## Read the original research

The paper *When repayment follows sales* explains how this product works and introduces the five campaigns. The Local GUI equipment-repair example follows one advance from a daily sale to its final collection. [Read the original research paper](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/archive/index.html)

## Open a saved workbook

Use the saved Tableau workbook (`.twbx`) in Tableau Desktop or Tableau Desktop Public Edition. Use the saved Power BI report (`.pbix`) in Power BI Desktop on Windows.

| Study | Tableau Public | Tableau workbook | Power BI report |
| --- | --- | ---: | ---: |
| 750 · Local DBeaver | [View](https://public.tableau.com/app/profile/andrew.goad/viz/MSBF-750-Local-DBeaver/RiskDecisionScenarioReview) | [0.35 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-750-Local-DBeaver.twbx) | [26.33 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-750-Local-DBeaver.pbix) |
| 750 · Local GUI | [View](https://public.tableau.com/app/profile/andrew.goad/viz/MSBF-750-Local-GUI/RiskDecisionScenarioReview) | [0.36 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-750-Local-GUI.twbx) | [28.06 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-750-Local-GUI.pbix) |
| 750 · AWS GUI | [View](https://public.tableau.com/app/profile/andrew.goad/viz/MSBF-750-AWS-GUI/RiskDecisionScenarioReview) | [0.35 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-750-AWS-GUI.twbx) | [27.75 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-750-AWS-GUI.pbix) |
| 2,500 · AWS PowerShell | [View](https://public.tableau.com/app/profile/andrew.goad/viz/MSBF-2500-AWS-PowerShell/RiskDecisionScenarioReview) | [0.94 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-2500-AWS-PowerShell.twbx) | [90.45 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-2500-AWS-PowerShell.pbix) |
| 25,000 · AWS GUI | [View](https://public.tableau.com/app/profile/andrew.goad/viz/MSBF-25000-AWS-GUI/RiskDecisionScenarioReview) | [7.91 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-25000-AWS-GUI.twbx) | [879.66 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF-25000-AWS-GUI.pbix) |

## Run a new Windows experiment

**Start with the corrected A3 Windows quick start.** Section 1 of `START_HERE.md` inside the operator ZIP contains obsolete A2 and A1 filenames. The separate guide verifies the A3 ZIP and its checksum, checks all 1,836 extracted files, and returns you to section 2 for setup.

[Download the A3 quick start](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF_RC21_A3_Windows_Quick_Start.md) · [Download the A3 operator ZIP](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF_Portable_Windows_RC21_A3.zip) · [Download its checksum](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF_Portable_Windows_RC21_A3.zip.sha256)

The **RC21 A3 Windows operator** opens the campaign GUI for a new reference and challenger. GitHub’s automatic source archives contain the repository snapshot. Choose the named operator ZIP below for the runnable package. The article covers prerequisites, package verification, setup, parameters, monitoring and opening the resulting reports. [Inline Windows instructions](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#750b/experiment)

## Verify a download

From the download folder, run `Get-FileHash -LiteralPath '.\YOUR-FILENAME' -Algorithm SHA256` with your filename. Compare the output to its entry in the appropriate checksum file. [Ten workbook checksums](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/SHA256SUMS.txt) · [Windows operator checksum](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF_Portable_Windows_RC21_A3.zip.sha256)


### Source archive revision

The automatic source archive uses the privacy-reviewed research revision `837a6b24729d5fd583a759d8e946e06a07353ce7`. The original audited research revision was `0a30e5d67fe1599a98c60607c3e358ec0f25c4e2`. The analytical workbooks and Windows operator retain their published checksums. The current decision workbench is published from main.
