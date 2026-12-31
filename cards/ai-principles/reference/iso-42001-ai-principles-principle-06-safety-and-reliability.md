# Principle-06 Safety and Reliability

> One of six teaching themes selected by the author. ISO/IEC 42001 does not prescribe this set of six principles.

## Brief explanation

Safety and reliability mean that AI systems should perform as intended, remain stable under varied conditions, and not cause unintended harm. Organisations should test AI systems thoroughly, monitor their behaviour in production, and have processes in place to respond when systems fail or behave unexpectedly.

## Where it fits

Safety and reliability are foundational to an AI Management System. They ensure that AI systems can be trusted to operate within defined boundaries and that risks of harm are identified and managed across the full system lifecycle.

## Practical use

- Define safety and reliability requirements as part of AI system specifications
- Conduct thorough testing before deployment, including edge cases and failure scenarios
- Monitor AI system performance continuously in production
- Establish incident response processes for AI-related failures or unexpected outputs
- Review safety and reliability controls as part of regular performance evaluation

## Evidence examples

- Test plans and results covering safety and reliability scenarios
- Production monitoring reports with performance metrics
- Incident records for AI system failures and corrective actions taken
- AI system specifications including defined safety thresholds
- Management review records addressing AI system reliability

## How this relates to ISO/IEC 42001

This illustrative mapping connects C.2.9 (safety) and C.2.8 (robustness) in informative Annex C with Annex A controls A.6.2.4 and A.6.2.6. Test performance under changing conditions and monitor the system in use. Robustness is one aspect of reliability. Select controls through the organisation’s risk treatment process.

## Example: AI safety and reliability in a lending decision

A lender deploys a model that recommends loan affordability. In testing, the model performed well on last year’s applications. Two months after launch, a change in how overtime pay is recorded in the HR feed causes many applicants to appear to have lower income. The model does not crash. It keeps producing scores, and the origination system keeps declining people. A silent failure is more dangerous here than an outage, because staff trust a number that is no longer based on the intended input.

The reliability plan treats that risk as a design issue. Before release, testers check ordinary cases, missing fields, extreme incomes, and a sudden change in the format of the income feed. They record the expected behaviour: if a required field is missing or outside the trained range, the case must leave the automated path and go to a person. The acceptance criteria include a maximum decline rate change after a known data incident. Production monitoring then watches input completeness, score distribution, decline rate and complaint volume, not only server uptime.

When the overtime defect appears, the decline rate jumps within a day. The duty manager follows the incident procedure, switches off automated declines, and restores the previous rule set. Affected applications are reopened. The root-cause review finds that the interface test used a frozen sample and never checked the live HR feed after a payroll change. The corrective action adds a contract test on that feed and a daily comparison between expected and received fields.

Reliability also covers recovery. The team rehearses the fallback once a quarter: who notices, who stops the model, how customers are told, and how decisions made during the fault are reviewed. A system that is accurate on a quiet test set but cannot fail safely in production is not reliable enough for lending. Safety here means preventing avoidable harm when the world, the data or the model behaves differently from the day of approval.

Change control is part of the same reliability picture. A vendor patch, a new product threshold or a payroll-system upgrade is treated as a reason to re-check the model, not as routine maintenance that can skip testing. The release record names the version, the tests run, the person who accepted the residual risk, and the monitoring that will watch the first days in production. If those first days show an unexpected shift, the fallback is already agreed, so staff do not invent a response while applications are still being declined.

This example is a teaching illustration. It is not a required ISO 42001 method and not legal advice on creditworthiness assessments.

## Audit questions

- What happens when inputs are missing, late or outside the range used in testing?
- Which production measures would reveal a silent failure, and who reviews them?
- When was the fallback or stop procedure last tested, and were affected decisions identified and corrected?
