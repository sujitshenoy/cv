# CRM Platform Selection Framework: Salesforce vs HubSpot vs Zoho CRM

A neutral framework for a mid-size B2B company (≈150 sales and marketing users) selecting a CRM for the next three years. It structures the decision around workflow fit, total cost, adoption, ecosystem and vendor risk, so stakeholders can score options consistently and see how the result shifts with their priorities.

## Items

| Item | What it is |
|---|---|
| Salesforce Sales Cloud | Enterprise CRM platform with a large app marketplace and extensive configurability. |
| HubSpot Sales Hub | CRM bundled with a marketing automation suite, sold in tiered hubs. |
| Zoho CRM | CRM within a broader suite of Zoho business applications. |

## Comparison type

Direct substitutes: all three are full CRM platforms serving the same job.

Packaging differs (editions, hubs, suites), so compare against a normalised requirement set and seat count rather than list editions.

## Decision question

> Which CRM gives our sales and marketing teams the best workflow fit at an acceptable 3-year cost and risk?

## Audiences

- **CRO / Sales leadership**: forecast accuracy; rep productivity
- **CFO / Procurement**: 3-year TCO; contract flexibility
- **IT / Security**: integrations; compliance; admin load
- **Marketing ops**: attribution; lifecycle alignment

## Scope

**Time horizon:** 3 years

**Assumptions**
- 150 users in year 1, 220 by year 3
- Existing ERP and support desk remain
- EU data residency required

**In scope**
- Sales and marketing CRM functions
- Implementation and run costs

**Out of scope**
- Customer service modules
- Data migration tooling choice

## Dimensions & criteria

### Fit & Functionality (23%)

How well each CRM supports the sales and marketing workflows the organisation actually runs.

#### Core sales workflow coverage (15%, quantitative)

- **Definition:** Share of the top 20 must-have sales use cases (lead routing, pipeline stages, quoting, forecasting) supported natively.
- **Why it matters:** Gaps become custom builds or manual workarounds.
- **How to measure:** Score a use-case checklist in a scripted demo; % supported natively.
- **Sources:** Scripted vendor demo, Product docs, Trial sandbox
- **Rubric:** 1 = <50% native · 3 = 70–85% native · 5 = ≥95% native

#### Marketing–sales alignment (8%, qualitative)

- **Definition:** Ability to share one contact record, attribution and lifecycle stage across marketing and sales.
- **Why it matters:** Misaligned data drives lead leakage and reporting disputes.
- **How to measure:** Run the lead-to-opportunity journey end-to-end in a trial and log handoff breaks.
- **Sources:** Trial sandbox, Reference customers
- **Rubric:** 1 = Separate tools, manual sync · 3 = Native sync with gaps · 5 = Single record, closed-loop attribution

#### Data residency compliance (0%, binary · **Deal-breaker**)

- **Definition:** Can customer data be hosted in the required region with a signed DPA.
- **Why it matters:** Non-compliance blocks the purchase outright.
- **How to measure:** Confirm hosting region options and DPA terms in writing.
- **Sources:** Vendor security pack, Legal review
- **Rubric:** 1 = Not available · 3 = — · 5 = Available and contractually guaranteed

### Total Cost of Ownership (22%)

Full three-year cost, not just licence price.

#### 3-year licence cost (12%, quantitative)

- **Definition:** Licence spend for the projected seat count over 3 years, including required add-ons and editions.
- **Why it matters:** Edition and add-on gating often doubles list price.
- **How to measure:** Build a 3-year model from written quotes at year-1 and year-3 headcount.
- **Sources:** Written quotes, Pricing pages
- **Rubric:** 1 = Top of quoted range +25% · 3 = Within median of quotes · 5 = Lowest quote, price-locked

#### Implementation & admin cost (10%, quantitative)

- **Definition:** Partner fees, internal admin FTE and training needed to launch and run the system.
- **Why it matters:** Hidden services cost frequently exceeds licence cost.
- **How to measure:** Partner SOW estimates plus internal FTE estimate × loaded salary.
- **Sources:** Implementation partner SOWs, Peer interviews
- **Rubric:** 1 = >1.5 FTE ongoing + large SOW · 3 = ~0.5–1 FTE · 5 = <0.5 FTE, minimal SOW

### Usability & Adoption (15%)

Likelihood that reps and managers actually use the system daily.

#### Rep task efficiency (10%, quantitative)

- **Definition:** Time and clicks for a rep to log a call, update a deal and create a follow-up.
- **Why it matters:** Low adoption kills data quality and ROI.
- **How to measure:** Timed task test with 5 reps per platform; median seconds.
- **Sources:** Usability test, Trial sandbox
- **Rubric:** 1 = >90s per task set · 3 = 45–60s · 5 = <30s

#### Mobile experience (5%, qualitative)

- **Definition:** Completeness of core workflows on the mobile app.
- **Why it matters:** Field reps work primarily on mobile.
- **How to measure:** Checklist of 10 mobile tasks executed on iOS and Android.
- **Sources:** Mobile trial, App store reviews
- **Rubric:** 1 = Read-only / partial · 3 = Most tasks, some friction · 5 = All tasks, offline support

### Scalability & Ecosystem (18%)

Ability to grow with the business and connect to the existing stack.

#### Integration coverage (10%, quantitative)

- **Definition:** Native or certified connectors for the current stack (ERP, email, support desk, BI).
- **Why it matters:** Each missing integration is a build-and-maintain liability.
- **How to measure:** Map current stack; count native vs. third-party vs. custom.
- **Sources:** Marketplace listings, IT architecture review
- **Rubric:** 1 = ≥3 custom builds needed · 3 = 1–2 custom builds · 5 = All native/certified

#### Customisation ceiling (8%, qualitative)

- **Definition:** How far objects, automations and permissions can be extended without code.
- **Why it matters:** Determines whether the CRM fits in year 3, not just year 1.
- **How to measure:** Attempt 3 representative customisations in trial; log blockers.
- **Sources:** Trial sandbox, Admin documentation
- **Rubric:** 1 = Hard limits hit in trial · 3 = Possible with workarounds · 5 = All achieved declaratively

### Vendor & Risk (22%)

Confidence in the vendor relationship over the contract term.

#### Security & certifications (12%, quantitative)

- **Definition:** Relevant attestations (SOC 2 Type II, ISO 27001), SSO/MFA, audit logging.
- **Why it matters:** Required for security review sign-off.
- **How to measure:** Review security pack against internal checklist; % items met.
- **Sources:** Vendor trust centre, Security questionnaire
- **Rubric:** 1 = <70% met · 3 = 85–95% met · 5 = 100% met with evidence

#### Contract flexibility (10%, qualitative)

- **Definition:** Ability to reduce seats, exit, and cap renewal increases.
- **Why it matters:** Lock-in shifts negotiating power to the vendor.
- **How to measure:** Score draft MSA on seat flex, renewal cap, termination and data export.
- **Sources:** Draft MSA, Procurement review
- **Rubric:** 1 = Rigid, uncapped renewals · 3 = Some flex, cap ≥7% · 5 = Flexible seats, cap ≤3%, clean exit

## Weighting profiles

| Profile | For | Fit & Functionality | Total Cost of Ownership | Usability & Adoption | Scalability & Ecosystem | Vendor & Risk |
|---|---|---|---|---|---|---|
| Balanced | Default cross-functional view | 23 | 22 | 15 | 18 | 22 |
| Cost-sensitive | Finance-led or budget-constrained buyers | 18 | 40 | 12 | 12 | 18 |
| Scale-up | Fast-growing orgs expecting heavy customisation | 25 | 12 | 13 | 32 | 18 |
| Risk-averse | Regulated industries | 20 | 15 | 10 | 15 | 40 |

## Scoring method

1. Apply deal-breaker gates first; any item failing a gate is excluded.
2. Score each criterion 1–5 using its rubric, recording the evidence for every score.
3. Multiply scores by criterion weights and sum to a 100-point-normalised total.
4. Re-total under each weighting profile to show how priorities change the ranking.
5. Sensitivity check: vary each dimension weight ±10 points; flag any rank change.
6. Tie-break on the highest-weighted dimension, then on reference-customer feedback.

## Data collection checklist

- [ ] Agree the top-20 use-case list with sales and marketing leads
- [ ] Request written quotes at year-1 and year-3 seat counts
- [ ] Run scripted demos using the same script for every vendor
- [ ] Set up trial sandboxes and run timed rep tasks
- [ ] Collect security packs and draft MSAs
- [ ] Interview 2 reference customers of similar size per vendor

## Pitfalls & biases

- Comparing list prices instead of quoted, edition-matched 3-year cost
- Letting vendor-led demos replace a common script
- Over-weighting features nobody will use in year 1
- Anchoring on the incumbent or the evaluator's past tool
- Ignoring internal admin capacity when scoring customisation

## Output template

| Dimension | Criterion | Weight % | Salesforce score | Salesforce evidence | HubSpot score | HubSpot evidence | Zoho score | Zoho evidence |
|---|---|---|---|---|---|---|---|---|
