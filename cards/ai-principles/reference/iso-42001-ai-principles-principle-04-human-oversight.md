# Principle-04 Human Oversight

> One of six teaching themes selected by the author. ISO/IEC 42001 does not prescribe this set of six principles.

## Brief explanation

Human oversight means that people retain meaningful control over AI systems and the decisions they influence. Organisations should design AI systems so that humans can intervene, correct, or override outputs, particularly in high-stakes contexts.

## Where it fits

Human oversight is central to responsible AI governance. It ensures that AI systems remain tools that support human judgement rather than replacing it without adequate safeguards, which is a key expectation within an AI Management System.

## Practical use

- Define the level of human review required for different categories of AI decision
- Build override and intervention mechanisms into AI system design
- Train staff on when and how to intervene in AI-assisted processes
- Document human oversight requirements in AI system specifications
- Monitor whether human oversight controls are being applied in practice

## Evidence examples

- AI system design records specifying oversight and intervention points
- Training records showing staff awareness of override procedures
- Logs of human review or intervention activity
- Policies defining human-in-the-loop requirements by risk level
- Audit findings confirming oversight controls are operating effectively

## How this relates to ISO/IEC 42001

This illustrative mapping connects C.2.1 (accountability) and C.2.9 (safety) in informative Annex C with Annex A controls A.9.2 and A.9.4. Human oversight is a way to support these objectives. Specify who can stop an unsafe use and when to escalate. Select controls through the organisation’s risk treatment process.

## Example: human oversight in a lending decision

A lender lets the origination system decline low-score applications automatically and send higher-score applications to an underwriter. On paper, every decline can be appealed. In practice, underwriters see two hundred files a day, the appeal queue is staffed by the same team, and the screen shows the score in large type with no space for a different reason. Oversight exists as a slogan, not as a workable control.

The credit committee changes the design. Automatic decline is limited to cases that match a narrow, tested rule, such as an incomplete application. Every other adverse recommendation goes to a person who can see the main factors, the model’s stated limits, and any vulnerability flag. The underwriter can uphold, overturn or ask for more information. The system will not close the case until a reason is recorded. A supervisor samples overturned and upheld cases each week.

Training uses real files, including a case where the model treated a recent job change as instability even though the applicant had a signed contract. Staff practise stopping the automated path when the input data looks wrong. The procedure also names who can switch the model off: the duty manager, without waiting for a monthly forum. After go-live, monitoring checks how often humans overturn the model, how long reviews take, and whether reviewers simply click accept.

One month later, the overturn rate for a particular product falls close to zero while complaints rise. That pattern suggests reviewers are not really looking. The owner pauses automatic routing for that product, retrains the team, and restores the path only when sample reviews show genuine challenge. Human oversight is judged by whether a person can understand, question and stop the system, not by whether a human name appears somewhere in the process.

Oversight also has a time limit. If the review queue grows so long that staff rubber-stamp files to clear it, the owner reduces automated volume or adds trained reviewers. The procedure says that a backlog is a reason to slow the system, not a reason to skip the review. Appeals are handled by someone who can see the original recommendation and the later human decision, so a second person can tell whether the first review was genuine.

This example is a teaching illustration. It is not a required ISO 42001 method and not legal advice on solely automated decisions.

## Audit questions

- Which decisions can the system take without a person, and who approved that limit?
- Do reviewers have the time, information and authority to overturn an AI recommendation?
- What evidence shows that overrides, escalations and the stop switch have been used or tested?
