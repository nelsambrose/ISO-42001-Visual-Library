# ISO 42001 Reference Card: Clause 6, Planning

---

## Purpose

Clause 6 is where the organisation plans how the AIMS will address AI-related risk, opportunity, objectives and change.

The clause connects the organisation's context from Clause 4 and leadership direction from Clause 5 to practical risk-based governance. It asks the organisation to decide what could go wrong, what needs to go right, what objectives it will pursue, and how changes to the AIMS will be controlled.

---

## Sub-clauses

### 6.1 Actions to address risks and opportunities

The organisation must plan actions to address risks and opportunities relevant to the AIMS.

This includes risks and opportunities arising from the organisation's context, interested party requirements, AI policy and intended outcomes of the AIMS.

Clause 6.1 has four closely linked parts:
- **6.1.1 General.** Plan actions to address risks and opportunities, and plan how to evaluate whether those actions work.
- **6.1.2 AI risk assessment.** Define and apply an AI risk assessment process.
- **6.1.3 AI risk treatment.** Define and apply an AI risk treatment process, including Annex A control selection and the Statement of Applicability.
- **6.1.4 AI system impact assessment.** Define and apply a process for assessing the consequences of AI systems for individuals, groups and societies.

**The organisation should plan how to:**
- Identify AI-related risks and opportunities
- Assess their significance
- Decide appropriate treatment actions
- Integrate those actions into AIMS processes
- Evaluate whether the actions are effective

**AI-related risks may include:**
- Harmful or discriminatory outcomes
- Inaccurate, unreliable or unsafe AI outputs
- Insufficient human oversight
- Poor data quality or inappropriate data use
- Lack of transparency or explainability
- Security vulnerabilities or misuse
- Regulatory non-compliance
- Reputational damage
- Excessive dependence on third-party AI systems

**AI-related opportunities may include:**
- Better customer outcomes
- Improved operational efficiency
- More consistent decision support
- Improved monitoring and assurance
- Better documentation and traceability
- Increased trust with customers, regulators and partners

Risk planning should be proportionate. A low-impact internal productivity tool does not need the same level of control as an AI system affecting access to employment, credit, health, safety or essential services.

---

### 6.1.2 AI risk assessment

The organisation must define and establish an AI risk assessment process.

The process should set out how AI risks are identified, analysed and evaluated, and how the results are used. It should be consistent with the organisation's context, interested parties, and the intended use of in-scope AI systems. Assessment criteria and the method for deciding which risks need treatment should be documented. Results should be retained as documented information and repeated at planned intervals or when significant change occurs.

AI risk assessment looks at risks related to the organisation's AI activities. It is related to, but not the same as, the AI system impact assessment in 6.1.4.

---

### 6.1.3 AI risk treatment

The organisation must define and apply an AI risk treatment process.

This includes selecting treatment options, determining the controls needed, comparing those controls with Annex A so that no necessary control is overlooked, considering Annex A controls that are relevant to the chosen treatment, and considering the implementation guidance in Annex B.

The organisation must produce a **Statement of Applicability**. This is a required output of AI risk treatment, not an optional extra. The Statement of Applicability records the necessary controls, the justification for including them, and the justification for excluding any Annex A controls.

---

### 6.1.4 AI system impact assessment

The organisation must define a process for assessing the potential consequences for individuals, groups of individuals and societies that can result from the development, provision or use of AI systems.

The results of AI system impact assessments should be documented and used to inform the AI risk assessment. Impact assessment looks outward at consequences for people and society. Risk assessment looks at risks to the organisation's ability to achieve intended outcomes and to manage AI responsibly. Treating them as the same exercise is a common source of audit findings.

---

### 6.1 and Annex A control selection

Planning must include determining which controls are needed to treat risks and meet requirements.

Annex A provides normative controls. The organisation must consider these controls and document whether each control is applicable or not in the Statement of Applicability.

**Good control selection explains:**
- Which Annex A controls are applicable
- Why selected controls are needed
- Why excluded controls are not applicable
- How selected controls are implemented
- How implementation effectiveness is checked

The Statement of Applicability must be traceable to the risk assessment, interested party requirements, legal obligations and operational AI use cases.

---

### 6.2 AI objectives and planning to achieve them

The organisation must establish AI objectives at relevant functions and levels.

AI objectives translate policy commitments into measurable direction. They should be consistent with the AI policy, relevant to the AIMS, measurable where practicable, monitored, communicated and updated as needed.

**Examples of AI objectives:**
- Complete AI system inventory coverage for all in-scope business units
- Conduct AI risk assessments before deployment for all in-scope systems
- Establish defined approval gates for high-impact AI systems
- Complete role-based AI governance awareness training
- Monitor post-deployment performance and incidents for critical AI systems
- Reduce unresolved AI governance findings within a defined timeframe

**Planning should define:**

| Planning question | What to document |
|---|---|
| What will be done? | The objective and related activities |
| What resources are needed? | People, tools, budget and information |
| Who is responsible? | Accountable owners and supporting roles |
| When will it be completed? | Milestones and review points |
| How will results be evaluated? | Measures, evidence and success criteria |

Objectives should be meaningful. Audit evidence is stronger when objectives are tied to real governance outcomes rather than generic statements such as "use AI responsibly".

---

### 6.3 Planning of changes

Changes to the AIMS must be planned.

AI governance changes can introduce new risks if they are rushed, unclear or poorly communicated. Clause 6.3 requires changes to be made in a controlled way.

**Examples of changes that may need planning:**
- Expanding the AIMS scope to new AI systems or business units
- Changing AI approval processes or governance forums
- Introducing a new AI risk assessment methodology
- Changing control ownership
- Moving from internally developed AI to third-party AI services
- Adopting generative AI tools across the organisation
- Changing monitoring, incident or escalation processes

**Change planning should consider:**
- The purpose of the change
- Potential consequences
- Resource needs
- Impacts on roles and responsibilities
- Impacts on documented information
- Communication and training needs
- How effectiveness will be checked after implementation

---

## Example: planning AI risk treatment for a loan-decision tool

A lender plans to use a model to recommend personal-loan decisions. Clause 6 work starts before the tool is switched on. The team records the intended use, the people who could be harmed by a wrong decline, and the opportunities, such as more consistent files for underwriters. The AI risk assessment looks at risks to the organisation’s objectives: unfair outcomes, weak supplier evidence, staff treating the score as final, and a data feed that can fail quietly. The AI system impact assessment looks outward, at applicants who may lose access to credit or wait longer for a human review.

Risk treatment then selects controls. The Statement of Applicability includes data quality, human oversight of adverse recommendations, supplier duties and incident logging, and it explains why a control that does not fit this use is excluded. An AI objective is set in measurable form: every in-scope loan product has a current risk assessment and a named owner before the next release. Planning of changes covers the later decision to add open-banking data, because that change alters both privacy risk and the impact on applicants.

This example is a teaching illustration, not a required method and not legal or certification advice.

## Common audit questions

- How does the organisation identify and assess AI-related risks and opportunities?
- Where is the AI risk assessment process for 6.1.2, and when was it last applied?
- How does AI risk treatment in 6.1.3 select and justify controls?
- Where is the AI system impact assessment process for 6.1.4, and how do its results feed risk assessment?
- How are Annex A controls selected, justified and documented?
- Where is the Statement of Applicability, and how is it kept current?
- What AI objectives have been set, and how are they measured?
- How are changes to the AIMS planned and controlled?
- Can risk treatment actions be traced through to operational controls?

---

## Connections to other clauses

| Clause 6 output | Used by |
|---|---|
| Risks and opportunities | Clause 8 (operation), Annex A control selection |
| AI risk assessment results | Clause 6.1.3 (risk treatment), Clause 8 (operation) |
| AI system impact assessment results | Clause 6.1.2 (risk assessment), Annex A.5 |
| Risk treatment actions | Clause 8 (operational control), Clause 9 (monitoring and audit) |
| Statement of Applicability | Required certification audit evidence |
| AI objectives | Clause 9 (performance evaluation), Clause 10 (improvement) |
| Change plans | Clause 7 (support), Clause 8 (operation), Clause 10 (improvement) |

---

## Key message

Clause 6 is the AIMS planning engine. It turns context, leadership direction and policy commitments into risk-based actions, objectives and controlled change.

---

*Reference catalogue entry. Use this as source material for matching funny and professional infographic cards.*
