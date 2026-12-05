# Could a merchant afford a smaller advance?

A business repays a sales-based advance with a share of daily sales. The simulator’s original Baseline rules authorized offers for only 44 of 750 synthetic businesses. Andrew Goad asked ChatGPT to explain one decline. He later challenged an early warning and the way a research paper compared repayment. [Check the original Baseline counts](release_change_control/module_2_g3_v2_1/registers/02_DATA_BEFORE_AFTER_RECONCILIATION.csv)

## August 28, 2026 · Why was merchant 000003 turned down?

> “Do you agree with the currently accepted routing rules?”

ChatGPT traced the decline to the rules in force and suggested testing whether a smaller advance could pass. Andrew supplied the counteroffer logic from his Credit Decisioning Strategy Simulator and directed the team to search for affordable terms when the requested advance was too large. [Selected leadership context](https://andrew-goad.github.io/portfolio/ai-evidence.html#hitl); the complete exchange and follow-up are excluded from this edition and preserved in private evidence.

The revised engine tested 6,519 combinations of financing terms, up from 557. Both versions evaluated the same 750 applications in two scenarios, for 1,500 decisions per version. For 000003, the Baseline search produced a $42,500 counteroffer requiring review. Under stress, the engine still declined the application for insufficient evidence. [Compare the decision rules](release_change_control/module_2_g3_v2_1/reports/01_EXECUTIVE_CHANGE_BRIEF.md) · [Merchant 000003 trace in the strategy ZIP, 31 MB](../successor_candidates/m2-g3-v2.1-r26-integration/source/inputs/PHASE2C_R4_STRATEGY.zip)

## September 1, 2026 · When is a slow payment cause for concern?

> “is it possible that we are starting the 14 day timer too early after funding.”

ChatGPT traced the clock to the first expected payment. It proposed measuring collections against the amount owed divided by the agreed repayment period. Andrew approved the change and kept daily observation and separate alerts for missed payments. A pace warning now needed three consecutive eligible days below threshold. Day 23 was the earliest watch and day 32 the earliest more serious status based on pace alone. [Selected leadership context](https://andrew-goad.github.io/portfolio/ai-evidence.html#hitl) · [Read the approved rule](../successor_candidates/m2-g3-v2.1-r26-integration/source/docs/60_R26_APPROVED_POLICY_RECORD.md)

Among the same 103 funded Baseline accounts, the daily peak flagged for action fell from 41 on day 14 to 20 on day 33. These counts exclude accounts on watch. In both runs, 99 had paid off by day 120 and four remained severely behind. [Compare the daily peaks](release_change_control/module_2_g3_v2_1/registers/07_MONITORING_PEAK_RECONCILIATION.csv) · [Check day 120](release_change_control/module_2_g3_v2_1/registers/08_MONITORING_ENDPOINT_RECONCILIATION.csv)

## November 22–26, 2026 · Which merchants does the payoff rate describe?

> “What is merchant sales based financing?”

Andrew wanted the paper to begin with that question. ChatGPT proposed tracing a decision to the underlying files. After two reviews, Andrew relayed ChatGPT’s combined brief to the build team. The paper opens with one equipment-repair merchant’s payment before presenting a separate study of 25,000 businesses. [Follow the equipment-repair payment](../README.md#one-equipment-repair-in-the-750-local-gui-study)

| Paid off by day 120 in the 25,000 study | Baseline | Recession Energy |
| --- | ---: | ---: |
| All businesses funded in each scenario | 3,161 / 3,337 (94.73%) | 962 / 1,005 (95.72%) |
| Same businesses funded in both scenarios | 969 / 1,005 (96.42%) | 962 / 1,005 (95.72%) |

The stress portfolio had the higher payoff rate. Comparing the same businesses reverses the ordering. Even within that matched group, 61 received different advance amounts. [Check how the groups were counted](../research-site/evidence/STUDY_SOURCES.md#choose-the-right-denominator) · [Inspect the funded merchant rows](../research-site/evidence/funded_paths_25000.csv)

**Source note.** The quotations are Andrew’s selected words. Complete August, September and November working exchanges and later handoffs are excluded from this edition and preserved in private evidence. The selected public narrative and curated guide do not reproduce the complete conversation record. Technical acceptance and recorded results remain supported by the linked rule and output records.
