# ISO 42001 and the EU AI Act

> This guide is a study aid. It is not legal advice, not a conformity assessment, and not a substitute for the official ISO/IEC 42001 standard or the official text of the EU AI Act.

## Why this comparison matters

ISO/IEC 42001:2023 is a management-system standard. It describes how an organisation can govern the AI systems it develops, provides or uses. The EU AI Act is European Union law. It sets legal duties for certain AI systems and models placed on the EU market or used in the EU.

The two are related, and they are not the same. A certificate against ISO 42001 does not prove that an organisation complies with the EU AI Act. Following the Act does not, by itself, create a certified AI management system. Many organisations use the standard as a practical way to organise work that the Act also cares about: risk, data, documentation, human oversight, logging and responsibility.

This page explains that relationship in plain English. For legal duties, dates and definitions, use the official EU sources and qualified advice.

## Two different instruments

ISO 42001 asks an organisation to understand its context, set an AI policy, assess AI risks and impacts, select controls, operate them, check whether they work, and improve. Annex A is a reference set of controls. The organisation selects controls through risk treatment and records the choices in a Statement of Applicability.

The EU AI Act uses a risk-based legal structure. Some AI practices are prohibited. Some systems are classed as high-risk and attract detailed duties. Some systems have transparency duties, for example when people need to know they are dealing with AI or with AI-generated content. Many everyday tools sit outside those heavier categories. Separate rules apply to general-purpose AI models.

ISO 42001 can apply to any organisation that develops, provides or uses AI, including organisations outside the EU. The AI Act applies according to its own scope rules, which can reach providers and deployers connected with the EU market even when the organisation is based elsewhere. Scope is a legal question. Do not assume that “we use ISO 42001” or “we are not an EU company” settles it.

## Risk in the Act, and risk in Clause 6

The Act’s categories are legal classifications. High-risk status depends on the Act’s lists and conditions, including certain safety components of regulated products and certain uses in areas such as employment, education, essential services, biometrics and law enforcement. A system is not high-risk merely because it feels important to the business. A system is not low-risk merely because the organisation has a short ISO risk register.

Clause 6 of ISO 42001 asks a different question: what AI risks and opportunities matter in this organisation’s context, and what treatment is needed? An organisation can, and often should, treat a system carefully even when the Act would not class it as high-risk. The reverse is also true. If the Act classes a system as high-risk, a light ISO assessment does not remove the legal duties that apply to that class.

A useful study habit is to keep two records side by side. One record asks: how does the Act classify this system, and which legal duties follow? The other asks: what does our AI management system require, based on risk, impact, policy and interested parties? Where the answers overlap, one set of evidence may support both. Where they differ, the stricter applicable duty still has to be met.

## What high-risk duties usually involve

When high-risk obligations apply, the Act expects more than a policy statement. In general terms, providers and, where relevant, deployers need a risk-management approach, attention to data quality, technical documentation, record-keeping or logging, information for users, human oversight, and attention to accuracy, robustness and cybersecurity. Conformity assessment, registration and post-market monitoring can also apply, depending on the system and the organisation’s role.

ISO 42001 does not copy those articles. It does give an organisation a place to run similar disciplines. Clause 6 covers risk assessment, risk treatment and impact assessment. Clause 7 covers competence, communication and documented information. Clause 8 covers operational control. Annex A includes controls on data, the AI life cycle, information for interested parties, use of AI systems, and supplier relationships. An auditor of the management system will ask whether those processes operate. A market-surveillance authority will ask whether the legal requirements for that system are met. The evidence may overlap. The questions are not identical.

## Human oversight, transparency and documentation

Human oversight is a clear meeting point. The Act expects high-risk systems to be designed so that people can oversee them, including the ability to disregard, override or reverse output where that is relevant. ISO 42001 does not use the Act’s wording, but Clause 6 and Annex A push organisations to decide where human review is needed and to keep evidence that the review is real. A named reviewer who cannot see the reasons for a recommendation, or who cannot stop the system, is weak evidence under either lens.

Transparency also meets in the middle, with different audiences. The Act has specific disclosure rules for certain systems and content. ISO 42001 Annex A includes information for interested parties, such as users and others affected by the system. A study exercise is to list each audience and ask what they need to know, what the law requires, and what the management system has promised.

Documentation is the third meeting point. ISO 42001 requires documented information to run and prove the management system. The Act requires technical documentation for high-risk systems and records that support traceability. Keep the distinction: management-system documents show that governance processes exist and operate. Product or system technical files show how a particular AI system meets applicable product rules. One folder labelled “AI compliance” is not enough if nobody can tell which document answers which question.

## Timelines, kept general

The EU AI Act entered into force in August 2024 and applies in stages. Prohibited practices and AI-literacy duties started to apply earlier than the main body of the Act. Rules for general-purpose AI models followed. Transparency rules and wider enforcement then applied. Obligations for high-risk systems have later application dates, and those dates have already been amended once. Further official changes are possible.

Because the timetable is staged and has moved, this guide does not treat any single date as a substitute for the current official text. If a date matters to a live project, check the consolidated Act and the European Commission’s current timeline, then take advice for the specific system and role.

## Example: a CV-screening tool and a meeting-notes tool

A European recruiter uses two AI tools. The first ranks job applicants. The second drafts internal meeting notes.

The meeting-notes tool may raise privacy, accuracy and confidentiality issues. The organisation still inventories it, sets acceptable-use rules, and tells staff not to treat the draft as a formal record. Under the Act, it may fall outside the high-risk lists. ISO 42001 still expects proportionate governance, because the organisation uses AI and the output can be wrong.

The CV-screening tool is different. Employment-related AI can fall within the Act’s high-risk uses, depending on the facts and the current legal classification. The recruiter cannot stop at “we have an AI policy”. It needs to determine the Act classification with advice, identify whether it is a provider, a deployer, or both, and meet the duties that apply on the relevant date. Inside the management system, Clause 6 records the AI risk and the impact on applicants. Risk treatment selects controls for data, human review of adverse rankings, supplier information, logging and incident handling. The Statement of Applicability explains those choices. Staff who reject a candidate can see why the tool ranked the person as it did, and they can override the ranking.

The same organisation therefore uses ISO 42001 for both tools, at different depths, and uses the Act to decide which legal regime applies. Mixing the two questions is the common mistake: treating every tool as high-risk, or treating an ISO certificate as if it answered the legal classification.

## What ISO 42001 does not do

ISO 42001 does not classify a system under the EU AI Act. It does not replace a conformity assessment, a CE marking duty, registration, or a fundamental-rights assessment where the Act requires one. It does not authorise a prohibited practice. It does not decide whether the organisation is a provider, deployer, importer or distributor.

What it can do is make the surrounding management system inspectable. Leadership, scope, risk, impact, suppliers, competence, operation, audit and improvement become visible. That is useful preparation. It is not a legal safe harbour.

## Study questions

- For one AI system in scope, what is the ISO 42001 risk and impact picture, and what is the separate EU AI Act classification question?
- Which documents show management-system control, and which documents would be needed if high-risk product duties applied?
- Where human oversight or user information is promised, can a person actually understand, challenge and stop the system?
- If an official application date changes, which inventory, owner and review process would catch the change?

## Related guides

- [ISO 42001 Clause 6: Planning](https://nelsambrose.github.io/ISO-42001-Visual-Library/topics/clause-06-planning.html)
- [ISO 42001 Annex A.5: Assessing Impacts of AI Systems](https://nelsambrose.github.io/ISO-42001-Visual-Library/topics/annex-a-05-assessing-impacts-of-ai-systems.html)
- [ISO 42001 Annex A.8: Information for Interested Parties](https://nelsambrose.github.io/ISO-42001-Visual-Library/topics/annex-a-08-information-for-interested-parties.html)
- [ISO 42001 Annex A.9: Use of AI Systems](https://nelsambrose.github.io/ISO-42001-Visual-Library/topics/annex-a-09-use-of-ai-systems.html)
- [Human oversight in AI and ISO 42001](https://nelsambrose.github.io/ISO-42001-Visual-Library/topics/ai-theme-human-oversight.html)

*Reference catalogue entry. Use this as source material for the EU AI Act study guide.*
