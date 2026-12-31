# Principle-05 Privacy

> One of six teaching themes selected by the author. ISO/IEC 42001 does not prescribe this set of six principles.

## Brief explanation

Privacy in AI means protecting personal data throughout the AI lifecycle, from data collection and model training through to deployment and decommissioning. Organisations should apply data minimisation, purpose limitation, and appropriate safeguards when personal data is used in AI systems.

## Where it fits

Privacy supports responsible AI governance by ensuring that AI systems respect individuals' rights and comply with relevant data protection obligations. It is closely linked to the data governance requirements within an AI Management System.

## Practical use

- Conduct privacy impact assessments before deploying AI systems that process personal data
- Apply data minimisation principles when selecting training datasets
- Define and enforce purpose limitation for personal data used in AI
- Implement technical safeguards such as anonymisation or pseudonymisation where appropriate
- Review privacy controls as part of AI system lifecycle management

## Evidence examples

- Privacy impact assessments completed for AI systems handling personal data
- Data governance policies referencing AI-specific privacy requirements
- Records of data minimisation decisions during AI system design
- Evidence of anonymisation or pseudonymisation techniques applied
- Supplier data processing agreements covering AI use of personal data

## How this relates to ISO/IEC 42001

This illustrative mapping connects C.2.7 (privacy) in informative Annex C with Annex A controls A.5.4 and A.7.3. Consider the impact of using personal information and record how the data was obtained and selected. Select controls through the organisation’s risk treatment process.

## Example: AI privacy in a lending decision

A lender wants to improve a loan model by adding open-banking transaction feeds and notes from previous customer calls. The project brief says the extra data will “make decisions more accurate”. It does not say which fields are needed, how long they will be kept, or whether call notes contain health information that applicants never expected to be used for credit scoring.

The privacy review starts with purpose. The lending decision needs income stability, existing commitments and signs of repayment difficulty. It does not need merchant names from grocery shops, location traces, or free-text notes about a customer’s family circumstances. The data set is cut back to derived features, such as income regularity, rather than raw transaction descriptions. Call notes are excluded unless a separate, documented purpose and a lawful basis are agreed. The impact assessment records the risk that detailed spending data could reveal health, religion or relationships.

Access is limited to the model team and the underwriters who need a summary, not the raw feed. The supplier contract bars the vendor from reusing the bank’s customer data to train a general model. Retention is tied to the lending purpose and the complaint window, not to an open-ended “keep it in case the model needs retraining” rule. A deletion job is tested on a sample of closed applications.

After launch, a customer asks what data was used. Staff can show the categories, the source, and the fact that raw transactions are not displayed to branch staff. A later check finds that a test environment still holds a full extract of live feeds. That copy is deleted, the test process is changed, and the incident is logged. Privacy for this system is the set of choices about collection, use, sharing and deletion, supported by records. A privacy notice on the website is only the public face of those choices.

The same limits apply when the model is retrained. Only the approved features are exported, the extract is logged, and the copy is deleted when the training run ends. Staff cannot download a wider feed “just for analysis” without a new review. If a customer asks for access or deletion, the owner can find the derived features and the decision record without searching personal drives. Privacy then survives contact with everyday operations, including testing, retraining and customer requests.

This example is a teaching illustration. It is not a required ISO 42001 method and not legal advice on data protection.

## Audit questions

- Which personal data does this AI system use, and why is each category needed for the stated purpose?
- Where could sensitive information be inferred, and what limits stop that data from being collected or reused?
- How are supplier use, retention, access and deletion evidenced for live data and test copies?
