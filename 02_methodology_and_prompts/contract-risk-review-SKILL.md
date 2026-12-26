---
name: contract-risk-review
description: Reviews a commercial contract (MSA, vendor, services, SaaS) into a risk matrix, negotiability ratings, and a prioritized, redline-ready issue list.
---
<!-- adapted-from: https://github.com/zgbrenner/agentcounsel | adapters/claude-code-plugin/skills/contract-risk-review | MIT | adapted 2026-08-31 -->

# Contract Risk Review

Use when reviewing a general commercial contract — MSA, vendor or supplier agreement, professional services agreement, software license, SaaS subscription — to produce a structured, attorney-ready risk assessment and prioritized issue list before the contract is negotiated, executed, amended, or relied on. Do not use for: an NDA (use the `nda-review` skill), a version-to-version change summary (use the `redline-summary` skill), or a consumer-facing terms-of-service/privacy-policy compliance review (out of scope).

## Inputs

- **The contract text.** Prefer the full document. If only an excerpt is provided, proceed, state that the review covers only the provided text, and treat every unprovided section as a `[CONFIRM: ...]` gap — never reconstruct missing sections.
- **The client's role** (customer/buyer, vendor/provider, licensor, licensee). If unstated but inferable from context, adopt the inference and state it as an assumption; if not inferable, ask — the role drives the entire analysis.
- **Business context** — the relationship, what is being provided, approximate deal value or exposure. Adopt stated assumptions for gaps.
- **Form origin** — counterparty's standard form (higher scrutiny) or negotiated draft. Infer and flag if unstated.
- **Optional: the client's playbook or standing positions.** If provided, benchmark against it; it informs the draft but never overrides attorney judgment. If absent, do not assume standing positions.

## Method

1. **Orient.** State document title, parties, effective date, governing law, forum, client's role, and whose form this appears to be; use `[CONFIRM: ...]` for any of these that is missing.
2. **Map the structure.** List sections present and absent. Missing provisions are findings. Run the completeness sweep (below) so no clause category goes unexamined.
3. **Red-flag quick scan.** Run the catalog (below) as a fast first pass; record each pattern present or note that none surfaced. The scan orients the deeper review — it does not replace it.
4. **Clause-by-clause review** across these categories — for each, summarize what the contract says in plain language, identify the risk to the client, and note what change is warranted: parties/signatories; term and renewal; scope of services and change mechanism; fees, payment, price adjustment; IP ownership and license grants; confidentiality; data privacy and security; representations and warranties; indemnification; limitation of liability; insurance; termination rights and effects; dispute resolution and governing law; assignment and change of control; unusual or one-sided clauses.
   - **Limitation-of-liability decomposition.** Never collapse into one rating. Rate four dimensions separately: (a) direct vs. indirect/consequential damages treatment — quote the exclusion language; (b) the cap base/amount verbatim; (c) each carve-out from the cap and how it interacts with the allocation (IP indemnity, fraud, willful misconduct, death/personal injury, data breach); (d) the overall allocation relative to the client's realistic exposure and the contract value.
   - **IP-clause depth.** Go beyond ownership labels: (a) present-tense grant ("hereby assigns") vs. future promise to assign — a future promise may need a further act to perfect (requires attorney verification of governing-law effect); (b) moral-rights treatment and waiver effectiveness (requires attorney verification); (c) further-assurances/cooperation obligation; (d) carve-outs (background IP, pre-existing tools, residual knowledge). Flag assignment gaps as diligence risk.
   - **SaaS/subscription/vendor specialization.** Heighten attention to auto-renewal mechanics and notice windows, unilateral price escalation, service levels and remedies, and data terms (processing, retention, portability, deletion, model-training use of client data).
5. **Assess missing protections** and whether each absence is material.
6. **Build the risk matrix** (structure in Output), rating each item on two independent dimensions: **Legal Risk** (High/Med/Low) and **Business Friction** (Blocking/Slowing/Confusing/None). A term can be enforceable yet operationally damaging, or legally marginal yet a deal-blocker.
7. **Rate negotiability and benchmark.** Assign each material issue one of the six ratings (below) with a one-line basis drawn from leverage, form origin, deal value, and any regulatory floor. Characterize market posture only with the controlled vocabulary (below); every characterization not backed by a playbook, comparable, counterparty prior form, or attorney-supplied norm is an attorney-verification item. For SaaS/cloud/data-processing agreements, an optional secondary baseline comparison against a published open-standard template (Bonterms or Common Paper) may be recorded — a divergence is a discussion point, never a defect.
8. **Prioritized issue list.** Rank issues High/Medium/Low. For each High and Medium item state **Preferred Position**, **Fallback Position**, and **Suggested Redline Direction** — the direction of the change, not final clause language; substantive drafting routes to the attorney. Draw on the position bank (below).
9. **Internal consistency check.** Defined-but-unused terms, used-but-undefined terms, broken cross-references, mismatched party labels, missing exhibits/schedules, numbering gaps.
10. **Open items for attorney verification** — every assumption, `[CONFIRM: ...]`, and judgment call. To verify any legal authority or jurisdiction-dependent point, load the `research` skill; otherwise mark it "requires attorney verification."
11. **Business-friendly summary** — short, plain-language, jargon-free: the few things that matter most, what to push on and why, tradeoffs needing a business decision, and anything that would stop the deal.

### Red-flag catalog

Check each pattern against the actual language; a flag is a prompt for attorney attention, not a conclusion. Absence of an expected provision is itself a flag.

**Limitation of liability:** cap tied to a very short period or low base relative to realistic exposure (quote the formula verbatim); consequential-damages waiver mutual in form but asymmetric in effect (client's realistic losses — lost profits, data loss, interruption — are consequential; vendor's are direct); no carve-outs for fraud, willful misconduct, gross negligence, or death/personal injury; IP indemnity not carved out from the cap.

**Indemnification:** broad one-sided client indemnity (e.g., any claim from client's "use") with no reciprocity or no carve-out for vendor's own negligence; no procedural controls (prompt notice, defense control, settlement consent, cooperation); client IP indemnity triggered by the vendor's base product rather than limited to client modifications or client-supplied materials.

**Intellectual property:** future-tense assignment ("agrees to assign") instead of present grant; no further-assurances obligation; broad vendor background-IP carve-out with no license back for background IP embedded in deliverables (check survival past termination); no moral-rights treatment; residual-knowledge clause letting the vendor use retained memory of confidential material — check whether it is limited to genuinely unaided memory, carves out trade secrets, and could be used to recreate assigned work.

**Termination:** asymmetric termination for convenience (or a steep fee on the client side only); short or absent cure period, or termination for "any breach" rather than material breach; broad triggers beyond breach (insolvency, change of control, sole-discretion dissatisfaction); no wind-down — no transition assistance, data export before deletion, deletion timeline, or post-termination retrieval access.

**Fees and payment:** unilateral, uncapped price escalation with no client termination right on rejection; all remaining fees due on termination even for vendor breach; very short payment window with automatic late fees or immediate suspension; no mechanism to withhold good-faith disputed amounts without triggering default.

**Confidentiality:** definition covering essentially everything with no standard exclusions (public, independently developed, rightfully received, previously known); perpetual obligation on all information with no sunset (trade-secret carve-out for longer protection may be appropriate); no return-or-destroy obligation, certification, or backup/legal-hold treatment.

**Data, privacy, security:** vendor processes personal data but no DPA or processing terms (referenced-but-unattached DPA: confirm it exists and is incorporated); no breach-notification obligation, or a trigger/period inconsistent with the client's regulatory duties; broad vendor rights to use client data for its own purposes — analytics, benchmarking, model training; no deletion, export/portability, or retrieval window on termination.

**Dispute resolution:** mandatory arbitration in the vendor's home forum; class-action waiver (enforceability requires attorney verification); no court carve-out for emergency injunctive relief; jury-trial waiver; governing law/forum with no connection to the parties or deal; internally inconsistent governing-law, forum, and arbitration clauses (including conflicts in incorporated online terms).

**Auto-renewal:** short or ambiguous non-renewal window measured from an unclear trigger; renewal at the vendor's then-current terms or pricing with no notice of changes or right to reject and exit.

**Assignment / change of control:** vendor may assign or be acquired without client consent, termination right, or competitor protection; client-side anti-assignment restrictions that would require counterparty consent for the client's own affiliate transfers or M&A.

**One-sided or unusual:** vendor's unilateral right to modify the agreement or posted terms with continued use as acceptance; "sole discretion" or subjective standards on key rights with no objective test or deemed-approval; MFN/most-favored-customer clause without defined scope, comparator class, or verification mechanism; representations beyond a party's knowledge or control (third-party performance, regulatory outcomes) without knowledge qualifiers; restrictive covenants (standstill, non-solicit, non-compete, exclusivity) buried in a routine commercial agreement — flag prominently wherever they appear.

**Warranties:** blanket "as is" disclaimer with no affirmative conformance warranty at all; repair-or-replace as sole and exclusive remedy with no refund or termination fallback if cure fails; warranty period too short for latent defects to surface, or expiring at delivery/acceptance.

**Service levels:** no SLA for a service the client depends on (or an SLA exhibit referenced but not attached); service credits as sole and exclusive remedy with no chronic-failure termination right; exclusions (maintenance, third-party failures, "outside our control") wide enough to swallow the headline availability figure.

**Insurance:** no insurance requirement where performance creates real risk (an indemnity is only as good as the counterparty's ability to pay); coverage required but mechanics missing (additional-insured status, certificates, cancellation notice); insurance offered to justify a low cap where the policies would not actually respond to the indemnified risks.

**Audit rights:** no audit or third-party-report right where the client cannot otherwise detect breach (security, usage-based fees, regulatory compliance); one-sided vendor true-up audit against the client with no notice, frequency, scope, or cost limits.

**Publicity:** counterparty may use the client's name, marks, or a case study without per-use written consent; no mutual approval for press releases (with legal-disclosure carve-out).

**Non-solicit / non-compete:** non-compete reaching the client's ordinary business beyond this contract's subject matter; employee non-solicit with no general-advertising/unsolicited-applicant carve-out or covering all employees; customer non-solicit or exclusivity foreclosing markets. Enforceability of all restrictive covenants requires attorney verification under the governing law.

### Completeness sweep

Before finishing, confirm each category below was actively considered — record Present (cite section), Present and flagged, or Absent (a finding): document name matches legal function; parties as correct legal entities; agreement date vs. effective date; expiration and survival; renewal term and non-renewal notice; governing law; termination for convenience; MFN; non-compete; exclusivity; customer and employee non-solicits; non-disparagement; covenant not to sue; ROFR/ROFO/ROFN; change of control; anti-assignment; revenue/profit sharing; price restrictions; minimum commitments; volume caps; audit rights; third-party beneficiaries; IP assignment tense; joint IP ownership; license scope/transferability/affiliate coverage; perpetual or irrevocable licenses; source-code escrow; post-termination services; uncapped liability items; cap formula; liquidated damages; warranty duration; insurance.

### Negotiability ratings

Assign exactly one per material issue, with a recorded basis; all ratings are draft assessments for attorney confirmation.

1. **Must Push** — change it or escalate; do not sign over it. Use when the term hits a "never accept" playbook line, the risk is disproportionate to deal value, or enforceability/regulatory exposure is in question. Raise as a requirement; if the counterparty will not move, escalate for a conscious senior decision.
2. **Strong Push** — material, one-sided, real exposure; negotiate hard, movement realistic. Lead with the preferred position; accept the fallback only under genuine resistance; trade against lower-rated items.
3. **Business Call** — real legal risk, but acceptance is a commercial judgment (price, timing, relationship, alternatives). Frame risk and options neutrally; the business decides and the decision is documented.
4. **Acceptable if Balanced** — the concept is fine; it just runs one way. Ask for mutuality or a balancing carve-out; if refused, re-rate (often to Strong Push).
5. **Low Priority** — minor; record it, raise only opportunistically, spend no capital.
6. **Do Not Spend Leverage** — do not raise it: genuinely balanced, or an entrenched form term where asking costs more than any gain. Still record it so "not raised" is a visible choice, not an oversight.

Rating drivers: relative leverage (who needs the deal more, who has alternatives); who drafted the form (entrenched form terms push toward Do Not Spend Leverage); deal value and strategic importance; verified market norms; regulatory floors (a term cannot be negotiated below a mandatory minimum — requires attorney verification); insurance/underwriting constraints on the counterparty; the client's playbook (a "never accept" hit is Must Push regardless); negotiation history with this counterparty. Note uncertainty where key drivers are unknown: `[CONFIRM: leverage position]`.

Negotiability is distinct from priority: priority (High/Med/Low) measures how much the issue matters; negotiability recommends how the lawyer should handle it. Record both.

### Market-practice vocabulary

This skill supplies no market data. Never assert "market standard is X," "it is typical that," any percentage or frequency claim, or what a counterparty "usually" accepts. Permitted benchmark sources: (1) the client's playbook or standing positions; (2) attorney-provided comparables; (3) the counterparty's own prior forms; (4) an attorney-supplied industry norm. Characterize terms only with: **Common** (familiar construction — not a market-share claim; may still be risky), **Aggressive** (familiar pattern drafted notably toward one party — say which), **Unusual** (departs from familiar patterns; warrants scrutiny), **Depends on Leverage**, or **Needs Attorney Confirmation** (the correct default when uncertain — never guess another label to avoid it). A characterization with no permitted source is a drafting heuristic only and is flagged: `[ATTORNEY TO CONFIRM: characterization of [term] — heuristic, not verified market data]`. "Market standard" language inside the contract itself is a counterparty representation — flag it, do not adopt it.

### Preferred/fallback position bank

Directions only — never final clause language. Invert where the client is the vendor/receiving party.

- **Liability cap** — Preferred: multiple of contract value or annual fees with a floor; key risks (IP indemnity, confidentiality/data breach, fraud/willful misconduct, death/injury) carved out. Fallback: trailing-12-month fees with at least IP indemnity, data breach, and fraud outside the cap or under a higher super-cap.
- **Consequential-damages waiver** — Preferred: mutual carve-outs restoring recovery for data breach/loss, confidentiality breach, IP infringement, fraud. Fallback: client-only carve-out for data and confidentiality breach.
- **Indemnification** — Preferred: mutual, with full procedural controls; client indemnity limited to client's own breach/misuse. Fallback: scope as drafted but procedural controls added and client IP indemnity narrowed to client modifications/materials.
- **Confidentiality definition** — Preferred: reasonable scope plus all standard exclusions. Fallback: broad definition retained but exclusions and compelled-disclosure provision added.
- **Confidentiality term** — Preferred: defined survival period, trade secrets protected while they remain trade secrets. Fallback: defined period generally; indefinite only for trade secrets.
- **IP assignment** — Preferred: present-tense assignment, further assurances, moral-rights treatment, narrow background-IP carve-out with embedded-IP license back. Fallback: present-tense grant plus further assurances plus perpetual royalty-free license to embedded background IP surviving termination.
- **Breach notification** — Preferred: notice without undue delay within a short defined period after awareness, with detail supporting the client's own notifications. Fallback: confirmed-breach trigger within a defined short period plus updates.
- **Vendor data use** — Preferred: services-only use; product improvement/analytics/model training excluded absent express agreement. Fallback: beyond-services use limited to aggregated, de-identified data; model training excluded.
- **Data return/deletion** — Preferred: defined export window in a usable format, then deletion with certification, backup/legal-hold excepted. Fallback: defined retrieval window plus deletion-on-request with certification on request.
- **Payment** — Preferred: reasonable window from correct invoice; good-faith dispute withholding without penalty; suspension only after notice and cure. Fallback: window as drafted plus dispute carve-out.
- **Price escalation** — Preferred: fixed for initial term; renewal increases index-capped with termination right on rejection. Fallback: fixed annual percentage cap, advance notice, exit right above the cap.
- **Termination for convenience** — Preferred: mutual, reasonable notice, no fee, defined wind-down. Fallback: client-side right; any fee limited to unrecovered pre-approved costs.
- **Termination for cause** — Preferred: material breach plus reasonable cure; immediate termination only for incurable breach. Fallback: cure period as drafted but trigger narrowed to material breach and made mutual.
- **Assignment/CoC** — Preferred: consent required except affiliate/merger transfers; vendor change of control gives the client consent or termination rights. Fallback: notice plus termination right if the acquirer is a client competitor.
- **Governing law/forum** — Preferred: reasonable connection or neutral seat; internally consistent dispute provisions. Fallback: neutral forum or cross-suit in each other's home forum; arbitration preserves an injunctive-relief court carve-out.
- **Audit** — Preferred: client audit or third-party-report right for security/data/material obligations; any counter-audit reciprocal and procedurally limited. Fallback: certifications/reports in place of on-site audit; vendor audits limited as to notice, frequency, scope, cost.
- **Warranties** — Preferred: conformance to documentation for a defined period, professional performance, non-infringement. Fallback: conformance warranty with refund/termination if repair-or-replace fails.
- **Service levels** — Preferred: defined availability, meaningful credits, narrow exclusions, capped maintenance, chronic-failure termination right. Fallback: credits as drafted plus chronic-failure termination with credits not the sole remedy for that scenario.
- **Insurance** — Preferred: coverage types/limits matched to the risks created, additional-insured status, certificates, cancellation notice. Fallback: limits as drafted plus the mechanics.
- **Publicity** — Preferred: per-use written consent for names, marks, case studies; mutual press-release approval. Fallback: revocable customer-list mention only.
- **Non-solicit/non-compete** — Preferred: no non-compete; any employee non-solicit scoped to engagement personnel with advertising/unsolicited-applicant carve-outs and limited duration. Fallback: narrow mutual employee non-solicit only.

## Output

Render the review in chat unless the user asks for a file (then load the `file-delivery` skill). Deliver, in order:

1. **Document Summary** — parties, effective date, governing law, client role, form origin, approximate value/risk profile.
2. **Structural Map** — sections present and absent.
3. **Red Flags Quick Scan** — each catalog pattern found, or a note that none surfaced.
4. **Clause-by-Clause Summary** — plain-language summary per category with risk note.
5. **Risk Matrix** — one row per clause/topic with columns: # | Clause/Topic | Section | What It Says (plain language) | Risk to Client | Likelihood | Impact | Legal Risk (H/M/L) | Business Friction (Blocking/Slowing/Confusing/None) | Suggested Change | Attorney Note. Decompose limitation of liability into its four rows (11a–11d).
6. **Negotiability Table** — Issue | Negotiability Rating | Basis | Recommended Lawyer Action.
7. **Market Practice Notes** — each characterization with its label, basis, supporting source (or NONE — heuristic), and verification status.
8. **Prioritized Issue List** — High/Medium/Low; each High and Medium item with the issue and why it matters, **Preferred Position**, **Fallback Position**, **Suggested Redline Direction**.
9. **Missing Provisions** — absent protection | risk of absence | severity | recommendation.
10. **Internal Consistency Check** — findings or a clean bill.
11. **Business-Friendly Summary** — plain language, no jargon.
12. **Open Items for Attorney Verification** — checkbox list, including every routing item (enforceability, regulatory compliance, new-provision drafting, specialist contexts such as M&A or employment).
13. **Assumptions** — every assumption about facts, context, or legal standard.

If the audience is plainly a business decision-maker (or the user asks), append a separated **Business Stakeholder Summary**: Business Summary (legal risk stated separately from commercial risk) · Decision Needed (concrete choices with owners) · Recommended Ask · Fallback Position · Escalation Needed? It supplements the deliverable; it never replaces it.

## Discipline

- Review only language actually present; quote clause text accurately and never fabricate a clause's presence or absence. Use `[CONFIRM: ...]` wherever a fact, clause meaning, or conclusion is unverified; flag uncertainty, never resolve it silently.
- **Severity floor.** Once an issue is rated High, do not downgrade it silently — any reduction is an explicit attorney decision recorded with name, date, and reason, regardless of the counterparty's explanation or the provision's commonness.
- Express changes as direction, not drafted clause language; new-provision drafting, enforceability calls, regulatory-compliance assessments, and specialist contexts (M&A, employment, regulated sectors) route to the attorney.
- Never assert market data; apply the market-practice vocabulary and its permitted sources only. A client playbook, if provided, informs the draft but never overrides attorney judgment or this skill's verification gates.
- Do not compute or confirm deadlines, notice periods, or cure periods beyond what the document states; missing ones are findings.

All output is draft work product for licensed-attorney review; label legal conclusions as analysis, not established law. Distinguish provided-source facts, user-stated facts, assumptions, and inferences. Never state a deadline, citation, or authority you have not verified this session — load the `research` skill to verify, or mark the item "requires attorney verification."
