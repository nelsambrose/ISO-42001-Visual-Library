# Principle-01 Fairness

> One of six teaching themes selected by the author. ISO/IEC 42001 does not prescribe this set of six principles.

## Brief explanation

Fairness in AI means that systems should treat people equitably and avoid producing biased or discriminatory outcomes. It requires organisations to consider how AI decisions may affect different groups and to take active steps to identify and reduce unfair bias throughout the AI lifecycle.

## Where it fits

Fairness supports responsible AI governance by ensuring that AI systems do not cause disproportionate harm or disadvantage. It underpins the human-centred values expected of a well-governed AI Management System.

## Practical use

- Define what fairness means in the context of each AI system before deployment
- Assess training data for potential sources of bias
- Test AI outputs across different demographic groups
- Document fairness criteria in AI system design records
- Review fairness considerations as part of regular performance evaluation

## Evidence examples

- Bias assessment reports completed during AI system development
- Fairness criteria documented in AI system design or scoping records
- Test results showing performance across different groups
- Records of fairness-related incidents and actions taken
- Policies referencing fairness as a design requirement

## How this relates to ISO/IEC 42001

This illustrative mapping connects C.2.5 (fairness) in informative Annex C with Annex A controls A.5.4 and A.7.4. Compare outcomes across affected groups and check whether data quality helps explain any differences. Select controls through the organisation’s risk treatment process.

## Example: AI fairness in a lending decision

A regional lender uses a model to recommend whether a personal-loan application should go to a human underwriter or be declined automatically. The model was trained on five years of past decisions. Those records include postcode, employment type and repayment history, but they also reflect earlier underwriting habits that were never written down as policy.

Before launch, the product owner writes a short fairness statement. It says the lender will not use protected characteristics as inputs, will compare approval and decline rates across age bands and regions, and will send any case near the decision threshold to a person. The data team then checks whether postcode is acting as a stand-in for neighbourhoods that historically received fewer loans. They find that applicants from two districts are declined more often even when income and repayment history are similar.

The team does not treat that gap as proof of unlawful discrimination on its own. They treat it as a signal that needs investigation. They retrain without postcode, add a review queue for borderline scores, and keep a monthly table of outcomes by group. The AI system impact assessment records who could be harmed by a wrong decline, including people who need the loan for essential costs. The risk assessment records the chance that biased history will be repeated at scale.

After three months, the outcome table shows the district gap has narrowed, but applicants with irregular income still wait longer for a decision. The owner opens a corrective action, updates the fairness statement, and tells underwriters that a slow review is itself a fairness issue if it falls mainly on one group. An auditor can follow the thread from the written fairness choice, to the test results, to the later change. That is more useful than a policy sentence that says the lender “treats customers fairly”.

The same habit applies when the lender later adds a new data source, such as open-banking feeds. Fairness is checked again before that change, because a new input can recreate a gap that the earlier retrain had reduced. The owner keeps the old outcome table, the new test, and the decision to proceed or wait. Fairness is then a repeated check tied to real decisions, rather than a one-off workshop held before the first launch.

This example is a teaching illustration. It is not a required ISO 42001 method and not legal advice on lending or equality law.

## Audit questions

- What fairness criteria were agreed for this system, and where are they recorded?
- Which groups were compared in testing, and what happened when a material gap appeared?
- How do impact assessment results change the way borderline or adverse decisions are reviewed?
