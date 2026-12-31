# Principle-02 Transparency

> One of six teaching themes selected by the author. ISO/IEC 42001 does not prescribe this set of six principles.

## Brief explanation

Transparency means being open about how AI systems work, what data they use, and how decisions are reached. Organisations should be able to explain AI behaviour in terms that are meaningful to the people affected by it, even when the underlying models are complex.

## Where it fits

Transparency supports responsible AI governance by building trust with stakeholders and enabling effective oversight. It is a core expectation within an AI Management System where accountability and explainability are required.

## Practical use

- Document the purpose, inputs, and outputs of each AI system
- Provide plain-language explanations of how AI decisions are made
- Disclose when individuals are interacting with or affected by an AI system
- Maintain records of model versions, training data sources, and known limitations
- Include transparency requirements in AI procurement and supplier agreements

## Evidence examples

- AI system documentation describing decision logic at an appropriate level
- User-facing notices or disclosures about AI use
- Model cards or factsheets for deployed AI systems
- Audit trails showing when and how AI decisions were made
- Supplier contracts including transparency obligations

## How this relates to ISO/IEC 42001

This illustrative mapping connects C.2.11 (transparency and explainability) in informative Annex C with Annex A controls A.8.2 and A.6.2.7. Explain the system’s limits to users and keep technical information for those who need more detail. Select controls through the organisation’s risk treatment process.

## Example: AI transparency in a lending decision

A lender uses a scoring model to support personal-loan decisions. An applicant is declined and asks why. The call-centre script currently says only that “the application did not meet our criteria”. That answer hides three separate facts: a model produced a score, a policy threshold turned the score into a recommendation, and an underwriter accepted the recommendation without adding a reason.

The governance lead asks for a transparency pack that different readers can actually use. Applicants receive a plain-language notice before they apply. It says a model helps assess the application, lists the main kinds of information used, such as income, existing commitments and repayment history, and explains that a person can review the outcome. The notice does not dump model weights. It does say what the applicant can do next, including how to ask for a human review and how to correct inaccurate data.

Underwriters receive a different view. For each case they see the score, the threshold, the three factors that most influenced the recommendation, and a warning when the application sits outside the range the model was tested on. The technical owner keeps the fuller record: model version, training-data window, known limits, and the date of the last validation. Supplier documents are checked so the lender can still explain a bought-in model.

When the declined applicant asks again, staff can say that the recommendation was driven mainly by a high level of existing credit commitments, that the model version is recorded, and that a named underwriter will review the file within five working days. The complaint log stores that explanation. A later sample of notices is checked against the live model, because a transparency statement that describes last year’s system is not transparency.

Transparency also covers the people who never apply. A public product page says that a model helps assess applications and points to the fuller notice. Marketing copy does not claim that decisions are “entirely human” when a score routinely shapes the outcome. When the threshold changes, the notice, the underwriter screen and the model record are updated together. A reader should not have to guess which of those three descriptions is current.

This example is a teaching illustration. It is not a required ISO 42001 method and not legal advice on consumer credit or automated decisions.

## Audit questions

- Can an affected person find out that AI was used and what they can do next?
- Do staff who act on the output have an explanation that matches the live system?
- Where are model version, limits and user notices kept, and when were they last checked against each other?
