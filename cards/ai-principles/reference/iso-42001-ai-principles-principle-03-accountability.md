# Principle-03 Accountability

> One of six teaching themes selected by the author. ISO/IEC 42001 does not prescribe this set of six principles.

## Brief explanation

Accountability means that there are clear lines of responsibility for AI systems and their outcomes. Organisations should be able to identify who is responsible for each AI system at every stage of its lifecycle, from design and deployment through to decommissioning.

## Where it fits

Accountability underpins the governance structure of an AI Management System. It ensures that decisions about AI are made by identifiable people or roles, and that responsibility does not become diffuse or unassigned across teams.

## Practical use

- Assign named owners for each AI system across its lifecycle
- Define roles and responsibilities for AI governance in policy documents
- Establish escalation paths when AI systems cause harm or produce unexpected outputs
- Include accountability requirements in supplier and third-party agreements
- Review ownership assignments as part of regular AI system audits

## Evidence examples

- AI system ownership register with named responsible parties
- Role descriptions or policies defining AI accountability
- Incident records showing how responsibility was exercised when issues arose
- Meeting minutes or governance records showing accountability in practice
- Supplier contracts with defined AI accountability clauses

## How this relates to ISO/IEC 42001

This illustrative mapping connects C.2.1 (accountability) in informative Annex C with Annex A controls A.3.2 and A.10.2. Name the decision owner and agree who acts when a supplier is involved. Select controls through the organisation’s risk treatment process.

## Example: AI accountability in a lending decision

A lender buys a credit-scoring service and connects it to the loan origination system. When a customer complains that a decline was unfair, three teams answer. The vendor says the bank configured the threshold. The data team says it only maintains the interface. The retail credit manager says underwriters “follow the system”. Nobody can name the person who owns the decision.

The organisation then writes a one-page ownership record for this system. The retail credit manager is accountable for lending outcomes. The model-risk lead owns validation and the decision to keep the model in use. The supplier manager owns the contract, service levels and the duty to obtain logs and incident notices. Underwriters remain accountable for the cases they approve or overturn. The record also says who can suspend automated declines if the complaint rate jumps.

A later incident tests the arrangement. The vendor changes a feature without a clear release note. Several self-employed applicants are scored as if they had no income. The model-risk lead suspends automated declines the same day, the supplier manager demands the change record, and the retail credit manager writes to affected applicants. The incident log shows times, decisions and owners. A vague statement that “the AI team is looking into it” would not have shown accountability.

Accountability also covers the end of the system. When the lender later replaces the vendor, the same owners decide how scores, explanations and complaint files will be retained, and who confirms that the old interface can no longer decline an application. An auditor can interview the named people and compare their answers with the ownership record. If the answers diverge, the control is not operating, even if a RACI chart exists in a slide deck.

Accountability is also tested in ordinary weeks, not only in incidents. The monthly governance pack lists overdue reviews, open complaints and supplier changes, each with an owner and a date. If an item has no owner, it is treated as a gap rather than as shared work. New joiners who can affect lending decisions are told which system they own or support before they are given access. That routine is what makes the named owners real when something later goes wrong.

This example is a teaching illustration. It is not a required ISO 42001 method and not legal advice on outsourcing or consumer credit.

## Audit questions

- Who is accountable for outcomes from this AI system, and can that person describe the decision path?
- When a supplier changes the model or data feed, who must act, and where is that duty written down?
- Can a recent incident be traced to named owners, actions and retained evidence?
