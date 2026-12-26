# UnifyApps MSA Review: Full Transcript, Turns 1–4

**Date:** 25 December 2026 (times are US Pacific)

**About this file**
- It contains your prompts, my messages, the working steps with their commands and outputs, and the full content of every delivered file.
- No saved chat log was available. Messages and commands were written out from the conversation.
- **Outputs marked "re-run"** come from running the same command again on the same files. They are shown in full, so they can be longer than what was displayed at the time.
- **Web results are partial.** Links, page status and the passages relied on are shown. The full search and page text was not saved.
- Internal reasoning, on-screen progress labels and checklist updates are not included.
- Heading levels in replies and delivered files are changed to fit this document.
- Later turns correct some earlier statements. The original wording is kept; see the table at the end.
- The review is draft work product for a licensed attorney, not legal advice.

**Contents**
- Opening message
- Turn 1: Contract review, Sections 1–6
- Turn 2: Contract review, Sections 7–13
- Turn 3: Citation audit
- Turn 4: Clause 4.5 legal check and spreadsheet
- Corrections made along the way

---

# Opening message

## User (04:41)

> claude

## Assistant

I got just "claude", so I'm not sure what you're after. Did you mean one of these?

- **Use Claude in a project:** for example, integrate Anthropic's Claude API into an app or script
- **Set up Claude tooling:** for example, install or configure Claude Code, or write a `CLAUDE.md` file
- **Learn about Claude:** for example, compare models, features or pricing
- **Check who you're talking to:** I'm Antigravity, a coding assistant from Google DeepMind

If it's something else, tell me what you'd like to build, fix or find out.

---

# Turn 1: Contract review, Sections 1–6

## User (04:44)

> /contract-risk-review
> Review 01_Target_MSA.pdf acting for the Customer (an Indian corporate enterprise buyer) on UnifyApps' standard form. Approximate deal value: INR 50 Lakhs/year. Execute Sections 1 through 6 of the contract-risk-review output specification in full (including the 4-row 11a–11d Limitation of Liability split and the full Completeness Sweep). STRICT CONSTRAINT: Do NOT search the internet or use external sources on this turn. Verify all Indian governing-law, enforceability, and incorporated-policy points strictly against the uploaded corpus PDFs (02 through 05, plus 06–07 if present) and cite exact statutory sections, or mark NOT FOUND IN CORPUS
>
> Attached files available in the workspace:
> - file:///home/antigravity/upload/80469a20-5b0b-44c8-99ab-d95ca0e417e0/the-indian-contract-act-1872.pdf
> - file:///home/antigravity/upload/80469a20-5b0b-44c8-99ab-d95ca0e417e0/dpdp.pdf
> - file:///home/antigravity/upload/80469a20-5b0b-44c8-99ab-d95ca0e417e0/msa.pdf
> - file:///home/antigravity/upload/80469a20-5b0b-44c8-99ab-d95ca0e417e0/1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf
> - file:///home/antigravity/upload/80469a20-5b0b-44c8-99ab-d95ca0e417e0/file2cr.pdf

## Assistant: reply

I've completed Sections 1 to 6 of the review, including the 11a–11d liability split and a 33-item Completeness Sweep: [unifyapps_msa_risk_review.md](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/69634c0c-baaa-4391-abce-c73e7e053754/unifyapps_msa_risk_review.md). It's a draft for a licensed attorney to check.

**My view: don't sign as drafted. The overall risk is High.** The main reasons are:

1. **Very little to claim under:** the platform is provided "as is" (cl. 6.2). An indemnity for broken promises is the only monetary remedy (cl. 8.5), but the MSA makes few promises.
2. **Low liability cap:** it is limited to fees *paid* in the previous 12 months, so about INR 50 lakh at best and possibly near zero early on. Data breach, confidentiality and IP claims are all inside the cap.
3. **Data protection gap:** as Data Fiduciary, the Customer stays responsible for its processor's handling of personal data (DPDP Act s.8(1)). The MSA has no security, breach-notice or data export terms.
4. **Terms that can change:** UnifyApps can update the SLA and other policies on its own (cl. 1.9–1.11, 2.4).
5. **Arbitration costs:** the equal split in cl. 10.3(g) conflicts with A&C Act s.31A(5), though its "except as may be determined" wording may save it. Raise it as a legal correction.

**Limits of the corpus**
- **Missing documents:** files 06–07 weren't uploaded, so the SLA, Privacy Policy and Terms of Use are marked NOT FOUND IN CORPUS. Order Form #1 is also missing, so I couldn't review fees, term or payment dates.
- **File names:** the uploads aren't numbered 01–05, so I matched them by content. The fifth file is the Copyright Act.
- **Statute versions:** the Contract Act copy is unofficial and has typing errors, so check s.28 in particular against an official text. The Arbitration Act printout is from July 2023.
- **Sources:** I did no web research. I only went online to install a PDF text reader.

**Questions for you**
1. Can you send Order Form #1 and the three policies? They could change several ratings.
2. Will the platform handle personal data? I assumed it might; if not, the data protection points become less urgent.
3. Will affiliates, customers or suppliers use the apps you build? Cl. 4.3 gives affiliates no right of use and bars using the platform to provide services to third parties, so this could be a breach from day one.

## Turn 1 delivered file: unifyapps_msa_risk_review.md

### UnifyApps MSA: Contract Risk Review (Customer Side)

> [!IMPORTANT]
> Draft work product for review by a licensed attorney. Statements about legal effect are analysis, not established law. Suggested changes give direction only, not final clause language.

**How law is cited.** Statutory points were checked only against the uploaded PDFs. "NOT FOUND IN CORPUS" means the uploaded documents do not answer the point. It does not mean that no such law exists. The corpus contains no case law analysis, so every enforceability view needs attorney confirmation.

| Short name | Uploaded file | Notes |
|---|---|---|
| MSA | `msa.pdf` | 9 pages. Taken to be "01_Target_MSA.pdf" |
| ICA | `the-indian-contract-act-1872.pdf` | Unofficial reproduction with visible typing errors. Check quotations, and s.28 in particular, against the current official text |
| A&C Act | `1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf` | Printout dated 6 July 2023. Later amendments NOT FOUND IN CORPUS |
| DPDP Act | `dpdp.pdf` | Gazette copy, 11 August 2023. Commencement notifications and Rules NOT FOUND IN CORPUS |
| Copyright Act | `file2cr.pdf` | Consolidated text including the 2012 amendments |
| Files 06–07 | Not uploaded | The SLA, Privacy Policy and Terms of Use are all NOT FOUND IN CORPUS |

---

#### 1. Document Summary

| Item | Finding |
|---|---|
| Title | Master Services Agreement |
| Vendor | Tech Uniapps (India) Services Private Limited ("UnifyApps"), Gurugram, Haryana |
| Customer | "The entity identified as 'Customer' in the Order Form #1". `[CONFIRM: legal name, registered office, signatory authority]` |
| Effective Date | Date of execution of Order Form #1. `[CONFIRM: date; Order Form not supplied]` |
| Subject matter | SaaS low-code/no-code app platform, iPaaS layer and data movement platform, plus optional Professional Services |
| Governing law | India (cl. 10.1) |
| Forum | 30-day negotiation, then a sole arbitrator seated in Gurugram (cl. 10.2–10.3). Gurugram courts have exclusive jurisdiction, subject to arbitration (cl. 10.1) |
| Client role | Customer: Indian corporate enterprise buyer (stated by user) |
| Form origin | UnifyApps' standard form (stated by user), so reviewed with higher scrutiny |
| Value | About INR 50 lakh/year (stated by user) |
| Overall risk | **High as drafted** |

**Why High.** Four features work together:

1. The Platform is provided "as is", with no performance or non-infringement warranty (cl. 6.2).
2. Indemnity is the sole monetary remedy (cl. 8.5), but it responds only to breach of promises that the MSA barely makes (cl. 7.1(a)).
3. Recovery is capped at fees *paid* in the previous 12 months, with no carve-out for data breach, confidentiality or IP (cl. 8.2).
4. UnifyApps can change the SLA and other policies on its own (cl. 1.7, 1.9–1.11, 2.4).

---

#### 2. Structural Map

##### Provisions present

| Clause | Subject | Pages |
|---|---|---|
| Recitals, 1 | Background; 14 definitions | 1–2 |
| 2 | Services, Order Forms, Change Orders, Policies, system access, data licence | 2–3 |
| 3 | Fees, taxes, suspension, interest | 3 |
| 4 | Intellectual property | 3–4 |
| 5 | Confidentiality | 4–5 |
| 6 | Representations; warranty disclaimer | 5–6 |
| 7 | Indemnification | 6 |
| 8 | Limitation of liability; exclusive remedy | 6–7 |
| 9 | Term and termination | 7 |
| 10 | Governing law and dispute resolution | 7–8 |
| 11 | Miscellaneous (11.1–11.10) | 8–9 |

##### Incorporated or referenced, but not supplied

| Document | Hook | Status |
|---|---|---|
| Order Form #1 | Preamble, cl. 2.2 | **Missing.** Fees, term, payment dates and notice address all depend on it |
| SLA | cl. 1.9, 2.4 | NOT FOUND IN CORPUS. The link's filename refers to "UnifyApps_Inc.", not the Indian contracting entity. `[CONFIRM: correct SLA and obligor]` |
| Privacy Policy | cl. 1.7, 2.4 | NOT FOUND IN CORPUS |
| Terms of Use | cl. 1.10, 2.4 | NOT FOUND IN CORPUS |
| "Any other policies and terms that may be notified" | cl. 1.11 | Open-ended; content cannot be known at signing |
| Signature page | Not in the PDF | `[CONFIRM: signature blocks sit on the Order Form cover]` |

##### Provisions absent

- Data processing terms, security standards and breach notification
- Platform performance warranty and non-infringement warranty
- Third-party IP infringement indemnity
- Indemnity claims procedure
- Insurance
- Customer audit or third-party report right
- Termination for convenience
- Refund of prepaid fees
- Data export and transition assistance
- Invoice dispute mechanism
- Subcontractor and sub-processor controls
- Change-of-control protection
- Business continuity, disaster recovery and source-code escrow
- Force majeure clause
- Express ownership of Customer data and Customer-built applications

##### Drafting defects that affect meaning

- **Used but undefined:** "Affiliates", "Agencies", "Governmental Authority", "Action", "Term".
- **Garbled retention wording** in cl. 9.4(a)(i): a stray opening quotation mark, and a retention period defined by "the contractual obligations with the Client", which are not stated anywhere in the MSA.
- **Stray wording:** "Statement Order Form" (cl. 2.3) and "Order Form or Order Form" (cl. 1.13).
- **Mixed labels:** "Customer" and "Client" are used interchangeably; cl. 8.2 says "Customer".
- **Survival gap:** cl. 9.4(b) does not name Clauses 7 or 8. The words "without limitation" help, but do not settle the point.
- **No precedence rule** between the UnifyApps Policies and the MSA. Cl. 11.5 ranks only Order Forms against the MSA.

---

#### 3. Red Flags Quick Scan

| Catalog category | Result | Finding |
|---|---|---|
| Limitation of liability | **FLAG** | Low cap on fees paid; no IP, data or confidentiality carve-out; consequential loss waiver bites mainly on Customer. Fraud, gross negligence and willful misconduct *are* carved out |
| Indemnification | **FLAG** | Customer's indemnity is wider; no third-party IP cover; no claims procedure |
| Intellectual property | **FLAG** | Broad UnifyApps IP definition; no assignment or licence-back of custom work; Customer-built apps not addressed. No residual-knowledge clause surfaced |
| Termination | **FLAG** | No convenience exit; no wind-down, export or refund. Mutual 30-day cure for material breach is balanced |
| Fees and payment | **FLAG** | Suspension without notice or cure; 1% monthly interest; no dispute mechanism. No unilateral price increase surfaced in the MSA |
| Confidentiality | **Partial** | Standard exclusions and return/destroy present. No end date; retention carve-out is unclear |
| Data, privacy, security | **FLAG** | No processing terms, security standard, breach notice, or export |
| Dispute resolution | **FLAG** | Vendor's home forum; pre-dispute cost split conflicts with A&C Act s.31A(5) |
| Auto-renewal | **None surfaced** | Extension requires mutual writing (cl. 9.1). `[CONFIRM: Order Form and Policies]` |
| Assignment / change of control | **FLAG** | UnifyApps may assign to affiliates freely; Customer may not; no change-of-control right |
| One-sided or unusual | **FLAG** | Unilateral policy changes; "sole discretion" suspension; compulsory "customer amplification activities" |
| Warranties | **FLAG** | Blanket "as is"; no conformance warranty |
| Service levels | **FLAG** | SLA not attached and changeable by vendor |
| Insurance | **FLAG** | Absent |
| Audit rights | **FLAG** | No Customer audit or report right. No vendor audit of Customer surfaced |
| Publicity | **FLAG** | Name and logo use without consent; compulsory participation |
| Non-solicit / non-compete | **None surfaced** | `[CONFIRM: Policies]` |

##### Completeness Sweep

| # | Category | Status | Reference and note |
|---|---|---|---|
| 1 | Document name matches legal function | Present | An MSA with Order Forms; in substance a SaaS subscription |
| 2 | Parties as correct legal entities | **Flagged** | Customer only by reference; SLA filename names a different entity |
| 3 | Agreement date vs. effective date | **Flagged** | Both turn on the missing Order Form #1 |
| 4 | Expiration and survival | **Flagged** | cl. 9.1, 9.4(b); Clauses 7 and 8 not listed |
| 5 | Renewal term and non-renewal notice | Present | cl. 9.1; mutual written extension only, so no non-renewal notice is needed |
| 6 | Governing law | Present | cl. 10.1; India |
| 7 | Termination for convenience | **Absent** | Finding: neither party has it |
| 8 | MFN | Absent | Commercial option for Customer; low concern |
| 9 | Non-compete | Absent | Favourable. If one appears in the Policies, see ICA s.27 |
| 10 | Exclusivity | Absent | Favourable |
| 11 | Customer and employee non-solicits | Absent | Favourable |
| 12 | Non-disparagement | Absent | Neutral |
| 13 | Covenant not to sue | Absent | But cl. 8.5 restricts monetary remedies |
| 14 | ROFR / ROFO / ROFN | Absent | Favourable |
| 15 | Change of control | **Absent** | Finding |
| 16 | Anti-assignment | **Flagged** | cl. 11.4; asymmetric |
| 17 | Revenue / profit sharing | Absent | Neutral |
| 18 | Price restrictions | **Absent** | No cap on pricing for extensions |
| 19 | Minimum commitments | Absent from MSA | `[CONFIRM: Order Form]` |
| 20 | Volume caps | Absent from MSA | `[CONFIRM: Order Form and Policies for usage limits and overage]` |
| 21 | Audit rights | **Absent** | Finding |
| 22 | Third-party beneficiaries | **Flagged** | cl. 7.1 names officers, employees and others as indemnitees without saying whether they can enforce. Third-party enforcement: NOT FOUND IN CORPUS |
| 23 | IP assignment tense | **Flagged** | cl. 4.5, "hereby assigns": present tense, but from Customer to UnifyApps |
| 24 | Joint IP ownership | Absent | Favourable if Customer ownership is clarified |
| 25 | License scope, transferability, affiliates | **Flagged** | cl. 4.3; no affiliate use right; no service for third parties |
| 26 | Perpetual or irrevocable licenses | Absent | Customer's right ends with the Term. The data licence in cl. 2.6 also ends with the term |
| 27 | Source-code escrow | **Absent** | Finding; an exportable app format may be the better request |
| 28 | Post-termination services | **Absent** | cl. 9.4(a)(ii) ends all rights "with immediate effect" |
| 29 | Uncapped liability items | **Flagged** | cl. 8.2; fraud, gross negligence and willful misconduct only |
| 30 | Cap formula | **Flagged** | cl. 8.2(i); amounts paid under the applicable Order Form in the preceding 12 months |
| 31 | Liquidated damages | Absent from MSA | SLA credits unknown. Default interest in cl. 3.3 engages ICA s.74 |
| 32 | Warranty duration | **Absent** | No performance warranty exists to have a duration |
| 33 | Insurance | **Absent** | Finding |

---

#### 4. Clause-by-Clause Summary

**Parties and signatories (Preamble, 2.2, 6.1).** Customer is identified only through Order Form #1. Both sides give authority, no-conflict and no-litigation representations.
*Risk:* the commercial terms cannot be reviewed yet.

**Term and renewal (9.1).** The MSA lasts as long as any Order Form. Extensions need mutual written agreement.
*Risk:* there is no auto-renewal trap, but also no renewal right or price protection, so Customer could lose a business-critical platform or face repricing.

**Scope and change (2.1–2.5).** Scope sits in Order Forms, and changes need written agreement. UnifyApps has no liability for Services "in any manner" if necessary system access is not provided.
*Risk:* the access exclusion is not limited to failures actually caused by missing access, and requires no notice to Customer.

**Incorporated Policies (1.7–1.11, 2.4).** Customer is "fully bound" by online policies that UnifyApps may update, plus any others it later notifies.
*Risk:* UnifyApps could reduce service levels or add obligations mid-term. Customer can argue that cl. 11.5 and 11.7 (signed or mutual written amendment) prevent this, and that altering a contract requires agreement (**ICA s.62**). UnifyApps will answer that Customer agreed to updates in advance. Validity of advance consent to unilateral changes: NOT FOUND IN CORPUS. Terms too vague to be made certain are void (**ICA s.29**).

**Fees and payment (3.1–3.3).** Fees are exclusive of taxes. On late payment, UnifyApps may at its "sole discretion" suspend and charge 1% per month.
*Risk:* a good-faith invoice dispute could shut down live applications, with none of the 30-day cure that cl. 9.2 gives before termination. Increased interest from the date of default "may be a stipulation by way of penalty", limiting recovery to reasonable compensation (**ICA s.74 and Explanation**). Withholding tax treatment: NOT FOUND IN CORPUS.

**IP ownership and licence (1.12, 4.1–4.6).** UnifyApps keeps everything it owns or develops, including Professional Services work and derivatives. Customer gets a limited right during the Term.
*Risk:*
- **Custom work.** Customer pays for it but does not own it. An author is generally first owner, and an employer owns works made under a contract of service (**Copyright Act s.17, proviso (c)**). Works created by UnifyApps' staff would therefore start with UnifyApps, and Customer needs an express assignment to own them.
- **Assignment tense.** "Hereby assigns" is a present grant, but it runs *from Customer to UnifyApps*. Assignment of future works takes effect only when the work exists (**s.18(1), proviso**).
- **Assignment formalities.** It must be signed and in writing (**s.19(1)**), and must identify the work, rights, duration, territory and consideration (**s.19(2)–(3)**). Unstated duration is deemed five years and unstated territory is presumed to be India (**s.19(5)–(6)**). Rights unused for one year lapse unless otherwise specified (**s.19(4)**). Cl. 4.5 does not identify specific works, a duration or a territory, so it may be weaker than it looks. Any assignment *to* Customer must satisfy the same rules.
- **Moral rights.** Not addressed. Authors keep attribution and integrity rights even after assignment, with a proviso for certain computer-programme adaptations (**s.57(1)**). Effect of a contractual waiver: NOT FOUND IN CORPUS.
- **Customer-built apps.** They are not expressly included in UnifyApps IP, but nothing reserves them to Customer either. "Derivatives … of such technology" invites dispute.
- **Use restrictions.** Cl. 4.4(ii) bans "enhance, supplement" on a platform whose purpose is building on top of it. Cl. 4.3 bars services "for the benefit of third parties", which could catch customer- or supplier-facing apps. The reverse-engineering ban also sits uneasily with the interoperability and observation exceptions in **s.52(1)(ab)–(ac)**. Whether a contract may override them: NOT FOUND IN CORPUS.
- **Further assurances.** Cl. 4.5 favours UnifyApps; the mutual cl. 11.2 gives Customer only general help.

**Confidentiality (5.1–5.5, 9.4(a)(i)).** Mutual, with standard exclusions and compelled-disclosure terms.
*Risk:* Customer data is not expressly named as Confidential Information. Breach by UnifyApps is subject to the ordinary cap. There is no end date, and no specific trade-secret rule.

**Data privacy and security (2.4, 2.6, 9.4(a)(i)).** The MSA contains a compliance-with-law promise, a services-only data licence and a retention carve-out.
*Risk:* where Customer decides why and how personal data is processed, it is the Data Fiduciary and UnifyApps is likely its Data Processor (**DPDP Act s.2(i), (k)**). `[CONFIRM: data types and flows]` Then:
- Customer remains responsible for its processor's processing, "irrespective of any agreement to the contrary" (**s.8(1)**).
- Engaging a processor for offering goods or services to individuals requires "a valid contract" (**s.8(2)**). The Act does not list what that contract must contain.
- Customer must protect data held by its processor (**s.8(5)**), notify the Board and affected individuals of a breach (**s.8(6)**), and cause its processor to erase data (**s.8(7)(b)**).
- The maximum penalties are INR 250 crore for security safeguard failures and INR 200 crore for breach notification failures (**s.33(1); Schedule, items 1–2**).
- Transfers to countries notified by the Government may be restricted (**s.16(1)**). The MSA does not state where data is hosted.
- Commencement is by notification (**s.1(2)**). In-force status, notice periods and prescribed forms: NOT FOUND IN CORPUS.

The MSA gives Customer no contractual tool to meet these duties. Cl. 2.6 limits use to providing the Services, which helps, but it does not expressly exclude AI training, analytics or benchmarking.

**Representations and warranties (6.1–6.2).** Corporate representations only. Everything else is "as is", expressly disclaiming non-infringement, fitness and error-free operation. Customer disclaims reliance on sales statements.
*Risk:* no promise that the product works. Consent caused by fraud or misrepresentation makes a contract voidable, but there is an exception where the truth could have been discovered with ordinary diligence for misrepresentation or fraudulent silence (**ICA ss.17–19**). Effect of a non-reliance clause: NOT FOUND IN CORPUS. Demo and RFP commitments should be written into the Order Form.

**Indemnification (7.1).** UnifyApps indemnifies for breach of its undertakings. Customer indemnifies for breach of "any provisions" *and* any of the Policies. Each indemnifies for its own fraud, gross negligence or willful misconduct.
*Risk:* a third-party infringement claim does not by itself breach any UnifyApps promise, so it may not be covered. The statutory definition covers loss caused by the promisor or by another person (**ICA s.124**), so a third-party IP indemnity fits within it. **ICA s.125** gives an indemnified party who is sued rights to damages and costs, but the MSA has no notice, defence or settlement rules.

**Limitation of liability (8.1–8.5).** See rows 11a–11d, 12 and 13 below.

**Insurance.** Absent.
*Risk:* no evidence that UnifyApps can fund a significant claim.

**Termination (9.2–9.4).** Mutual termination for uncured material breach (30 days). No convenience right. On exit, access ends immediately and all outstanding sums fall due.
*Risk:* no refund of prepaid fees, even where UnifyApps is at fault. A party who rightfully rescinds is entitled to compensation (**ICA s.75**), but cl. 8.5 is drafted to displace this. A party may also end the contract on the other's refusal to perform in entirety (**ICA s.39**). Data may be destroyed rather than returned, at the holder's choice.

**Dispute resolution (10.1–10.3).** 30-day negotiation, then a sole arbitrator in Gurugram.
*Risk and analysis:*
- Referring contract disputes to arbitration is permitted (**ICA s.28, Exception 1**), and parties may choose the place (**A&C Act s.20(1)**).
- **Cost split.** Cl. 10.3(g) splits arbitration costs equally "except as may be determined by the arbitral tribunal". An agreement making a party pay all or part of the costs "in any event" is valid only if made *after* the dispute arises (**A&C Act s.31A(5)**). The default is that the loser pays (**s.31A(2)(a)**). The tribunal exception may save the clause, but its default is vulnerable.
- **Appointment.** 14 days to agree, then the Act. Parties may set their own procedure (**s.11(2)**), with fallback appointment under **s.11(6)**. The statutory default is 30 days (**s.11(5)**), so expect argument over early applications.
- **Urgent relief.** No express carve-out, but court interim relief is available before and during arbitration (**s.9(1)**), and tribunal relief under **s.17**.
- **Conflict through Policies.** A referenced document's arbitration clause can bind if the reference makes it part of the contract (**s.7(5)**). Unseen Terms of Use could introduce a competing clause.

**Assignment and change of control (11.4).** Consent is required from both, except that UnifyApps may assign to affiliates or "group entities".
*Risk:* the contract could move to an undercapitalised or overseas affiliate. Customer has no matching right for its own restructuring.

**Unusual or one-sided clauses.**
- **Publicity (11.10):** free name and logo use, plus an unlimited duty to join "customer amplification activities", which is undefined and may be uncertain (**ICA s.29**).
- **Notices (11.6):** email counts as received when sent, which can start the 30-day cure period unnoticed.
- **Subcontracting (11.3):** UnifyApps has the "sole right" to contract and procure work, with no flow-down or consent.

---

#### 5. Risk Matrix

Likelihood and Impact are reviewer judgments based on the text, not measured data. H/M/L = High/Medium/Low.

| # | Clause/Topic | Section | What It Says (plain language) | Risk to Client | Likelihood | Impact | Legal Risk | Business Friction | Suggested Change | Attorney Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Parties and Order Form | Preamble, 2.2 | Customer, dates, fees and notice address sit in Order Form #1 | Core commercial terms unreviewed | H | H | H | Blocking | Obtain and review before signing; name the entity in full | `[CONFIRM: Order Form, signature page, authority]`. Stamp duty: NOT FOUND IN CORPUS |
| 2 | Incorporated Policies | 1.7–1.11, 2.4 | Customer bound by online policies UnifyApps may change | Obligations grow or service levels fall without consent | M | H | H | Slowing | Attach dated versions; no material reduction; MSA prevails | ICA ss.29, 62. Advance consent to changes: NOT FOUND IN CORPUS |
| 3 | Term and renewal | 9.1 | Extensions need mutual writing | No renewal right or price protection | M | M | M | Slowing | Customer renewal option with capped increase | No auto-renewal in MSA; check Order Form |
| 4 | Scope and system access | 2.3, 2.5 | UnifyApps not liable if necessary access is missing | Broad excuse for non-performance | M | M | M | Slowing | Limit to delay directly caused, after written notice | Also add security duties for on-system access |
| 5 | Fees and suspension | 3.1–3.3 | Late payment allows immediate suspension and 1% monthly interest | Outage of live apps over an invoice dispute | M | H | H | Blocking | Notice and cure before suspension; right to withhold disputed sums | ICA s.74 and Explanation (default interest). TDS: NOT FOUND IN CORPUS |
| 6 | IP: custom work and Customer apps | 1.12, 4.1–4.5 | UnifyApps owns its work and derivatives; Customer assigns any it acquires | Customer pays for but does not own custom work; app ownership unclear | M | H | H | Blocking | Reserve Customer apps, data and configurations; assign or perpetually license bespoke work | Copyright Act ss.17(c), 18(1), 19(1)–(6), 57. Moral-rights waiver: NOT FOUND IN CORPUS |
| 7 | Licence scope | 4.3–4.4 | Internal business use; no third-party services; no enhancing | External-facing apps or affiliate use may be breach | M | H | M | Blocking | Permit affiliates, contractors and external users; exempt normal platform building | Copyright Act s.52(1)(aa)–(ac). Contracting out: NOT FOUND IN CORPUS |
| 8 | Confidentiality | 5, 9.4(a)(i) | Mutual duty with exclusions; no end date | Customer data not named; remedy capped | M | M | M | None | Name Customer data; super-cap or uncapped breach | Balanced base; targeted edits only |
| 9 | Data privacy and security | 2.4, 2.6, 9.4(a)(i) | General legal compliance only | Customer keeps statutory duties without vendor support | M | H | H | Blocking | Data processing addendum: security, breach notice, sub-processors, location, erasure, no AI training | DPDP Act ss.8(1), (2), (5), (6), (7)(b), 16(1), 33, Schedule. In-force status and Rules: NOT FOUND IN CORPUS |
| 10 | Warranties and indemnity | 6.2, 7.1 | "As is"; UnifyApps indemnifies only for breach of its promises | Little to trigger the indemnity; IP claims likely uncovered | M | H | H | Blocking | Conformance, professional-skill and non-infringement warranties; third-party IP and data indemnities; claims procedure; narrow Customer's indemnity | ICA ss.17–19, 124, 125. Non-reliance effect: NOT FOUND IN CORPUS |
| **11a** | **LoL: direct vs. indirect loss** | 8.1, 1.3 | "Under no circumstances shall either Party be liable to the other Party for indirect, incidental, consequential, special or exemplary losses or damages (even if such losses or damages are foreseeable …), such as, but not limited to, loss of revenue or anticipated profits or lost business." | Mutual in form, uneven in effect: Customer's likely losses are downtime, data loss and lost business; UnifyApps' is mostly unpaid fees | H | H | **H** | Blocking | List recoverable direct losses: data restoration, breach response, regulatory costs, replacement services; exempt data, confidentiality and IP claims | ICA s.73 already bars "remote and indirect" loss but allows loss the parties knew was likely. 8.1 removes that second category. "Losses" in 1.3 repeats the exclusion in the indemnity. Enforceability: NOT FOUND IN CORPUS |
| **11b** | **LoL: cap base and amount** | 8.2(i) | "exceed the amounts paid by Customer under the applicable Order Form during the 12 (twelve) months preceding the claim" | About INR 50 lakh at best. It counts sums *paid*, not payable, so an early claim or billing in arrears could mean a cap near zero. Unclear if per claim or aggregate | H | H | **H** | Blocking | Greater of a multiple of annual fees and a fixed floor; "paid or payable"; look back from the event, not the claim | Validity of caps: NOT FOUND IN CORPUS. 8.2(ii) refers to the statutory limitation period and does not shorten it, so no evident conflict with ICA s.28 as uploaded; check current s.28 |
| **11c** | **LoL: carve-outs** | 8.2, 8.5 | "nothing in this Clause shall limit either Party's liability in respect of fraud, gross negligence or willful misconduct" | See carve-out table below. Data breach, confidentiality, IP indemnity and death/injury are **not** carved out | M | H | **H** | Blocking | Uncap IP indemnity, confidentiality and death/injury; super-cap for data breach | "This Clause" likely means all of Clause 8, because 4.6 uses the phrase for a whole clause. The carve-out would then also lift 8.1; make this express |
| **11d** | **LoL: overall allocation** | 7, 8 | Low cap, narrow indemnity and wide exclusions combined | Severe mismatch. The maximum DPDP Act penalty for a safeguard failure (INR 250 crore) is 500 times a INR 50 lakh cap. That is a statutory ceiling, not a forecast | M | H | **H** | Blocking | Treat 11a–11c, 9, 10 and 12 as one package, backed by insurance | DPDP Act s.33(2) sets penalty factors, including proportionality. Recoverability of penalties from a vendor: NOT FOUND IN CORPUS, although 1.3 includes "penalties and fines" |
| 12 | Exclusive monetary remedy | 8.5 | Indemnity is the only monetary remedy, except for fraud, gross negligence or willful misconduct | May displace ordinary damages, SLA credits and refunds | M | H | H | Blocking | Delete, or preserve damages, credits, refunds and equitable relief | ICA ss.73, 75. Exclusion of statutory compensation: NOT FOUND IN CORPUS |
| 13 | Further exclusions | 8.4 | No liability to the extent a claim is attributable to law changes, matters "contemplated in this Agreement", or any "voluntary act" of the other party | Ordinary platform use could defeat a claim; change in privacy law shifts risk to Customer | M | H | H | Confusing | Limit to the other party's breach or wrongful act; delete "contemplated" and law-change wording | Applies "notwithstanding anything to the contrary", so may cut across the 8.2 carve-out |
| 14 | Service levels | 1.9 | Online SLA, changeable by UnifyApps | Uptime and credits unknown and unstable | M | H | H | Blocking | Attach SLA; lock minimum levels; chronic-failure exit | SLA: NOT FOUND IN CORPUS. Confirm the Indian entity is bound |
| 15 | Insurance | Absent | No cover required | Claims may go unpaid | L | H | M | None | Require cyber and professional liability cover with certificates | Mandatory cover: NOT FOUND IN CORPUS |
| 16 | Termination rights | 9.2–9.4 | Exit only for uncured material breach or by agreement | Locked in; prepaid fees not refunded | M | M | M | Slowing | Convenience right after an initial period; pro-rata refund on vendor default | ICA ss.39, 75 |
| 17 | Exit and data return | 9.4(a) | Rights end at once; return *or* destroy; unclear retention | Loss of apps and data; operational stoppage | M | H | H | Blocking | Export window, usable format, transition help, certified deletion | DPDP Act s.8(7)(b). Clause is garbled; also ICA s.29 |
| 18 | Dispute resolution | 10.1–10.3 | Gurugram seat and courts; sole arbitrator; equal costs | Vendor's home forum; vulnerable cost clause | M | M | M | Slowing | Neutral seat; costs follow the event; state interim relief right | A&C Act ss.9(1), 11(2), (5), (6), 17, 20(1), 31A(2)(a), 31A(5) |
| 19 | Assignment / change of control | 11.4 | UnifyApps may assign to affiliates; Customer may not | Weaker or unwanted counterparty | L | M | M | Slowing | Mutual affiliate right; assignor stays liable; exit on change of control | ICA s.62 (substituted contract needs agreement). "Affiliates" undefined |
| 20 | Publicity | 11.10 | Name and logo use; compulsory promotion | Brand control lost; open-ended effort | H | L | L | Slowing | Prior written consent per use; delete 11.10(b) | ICA s.29 |
| 21 | Audit and subcontractors | Absent; 11.3 | No reports, audits or subcontractor controls | Customer cannot check security | M | M | M | Slowing | Annual independent security report; responsibility for subcontractors | Supports DPDP Act s.8(5) duty |
| 22 | Notices | 11.6 | Email notice effective when sent | Cure period may start unnoticed | M | M | M | Confusing | Copy to legal; no effect on bounce; formal copy for default notices | Notice address is in the missing Order Form |

##### Row 11c detail: how each carve-out interacts with the cap

| Loss type | Outside the cap? | Outside the 8.1 exclusion? | Practical result |
|---|---|---|---|
| Fraud | Yes | Likely, if "this Clause" means Clause 8 | Protected, subject to 8.4 |
| Gross negligence | Yes | Likely, same reading | Protected, but undefined and must be proved |
| Willful misconduct | Yes | Likely, same reading | Protected, but must be proved |
| Third-party IP claim | **No** | No | No express indemnity, and capped if one is implied |
| Data or security breach | **No** | No | Capped unless gross negligence or worse is shown |
| Confidentiality breach | **No** | No | Capped |
| Death or personal injury | **No** | No | Low relevance for SaaS; onsite work may matter. Statutory limit: NOT FOUND IN CORPUS |

> [!NOTE]
> **Privileged tactical point.** The cap is mutual and has no exception for Customer's fees or IP breaches. That helps Customer. Expect UnifyApps to ask for those exceptions if the cap is reopened, and settle your response first.

---

#### 6. Negotiability Table

Leverage is unknown: `[CONFIRM: leverage, alternatives, timeline, playbook]`. Ratings assume a buyer with some alternatives at this deal value.

| Issue | Negotiability Rating | Basis | Recommended Lawyer Action |
|---|---|---|---|
| Order Form and Policies not supplied (1, 2, 14) | **Must Push** | Customer cannot assess terms it has not seen | Make delivery a condition of review; attach dated versions |
| Unilateral policy changes (2) | **Must Push** | Undermines every negotiated term | Require no material reduction and MSA precedence; fallback: notice plus exit and refund |
| Data processing terms (9) | **Must Push** | Possible regulatory floor: DPDP Act s.8 | Send Customer's data addendum; escalate if refused |
| Cap base and carve-outs (11b–11d) | **Must Push** | Exposure disproportionate to deal value | Seek a multiple of fees and carve-outs. Fallback: 12 months' fees paid or payable, with IP, data and fraud outside or under a super-cap |
| Exclusive monetary remedy (12) | **Must Push** | With "as is", leaves little real remedy | Delete; fallback: preserve credits, refunds and direct damages |
| Consequential loss exclusion (11a) | **Strong Push** | Concept is familiar, effect uneven | Accept the principle; list recoverable losses |
| Third-party IP indemnity and warranties (10) | **Strong Push** | Core product risk that only the vendor controls | Lead with full set; fallback: conformance warranty plus IP indemnity |
| Customer's wider indemnity (10) | **Acceptable if Balanced** | Mutual concept drafted one way | Match scope; remove Policies trigger |
| Further exclusions (13) | **Strong Push** | "Voluntary act" could swallow the indemnity | Narrow to wrongful acts |
| Suspension (5) | **Strong Push** | Operational outage risk | Written notice, cure period, good-faith dispute exception |
| Interest at 1% per month (5) | **Low Priority** | Avoidable by paying on time | Apply to undisputed sums only; trade if needed |
| Ownership of Customer apps and custom work (6) | **Must Push** | Goes to the value Customer is buying | Secure ownership of apps and data; fallback for bespoke vendor work: perpetual licence |
| Affiliate and external use (7) | **Strong Push** | Depends on planned use, which may be breached from day one | Confirm use cases, then write them into the Order Form |
| Exit, export and transition (17) | **Strong Push** | High lock-in risk | Seek defined window; fallback: export on request before deletion |
| Termination for convenience (16) | **Business Call** | Often linked to price and committed term | Put price-versus-flexibility choice to the business |
| Refund on vendor default (16) | **Strong Push** | Customer should not fund undelivered service | Tie to cl. 9.2 termination |
| Renewal price protection (3) | **Business Call** | Commercial point | Seek capped increase in the Order Form |
| System access exclusion (4) | **Acceptable if Balanced** | Fair if tied to cause | Add causation and notice |
| Confidentiality (8) | **Acceptable if Balanced** | Mostly mutual already | Add Customer data; link remedy to the cap package |
| Insurance (15) | **Business Call** | Depends on data sensitivity and vendor finances | Ask for certificates first |
| Gurugram seat (18) | **Business Call** | Same-country forum; depends on Customer location | Raise if Customer is far away; good trading chip |
| Arbitration cost split (18) | **Strong Push** | Conflicts with A&C Act s.31A(5) | Present as a legal correction, not a concession |
| Assignment and change of control (19) | **Acceptable if Balanced** | One-way affiliate right | Ask for mutuality and continued assignor liability |
| Audit and subcontractors (21) | **Strong Push** | Needed to supervise a processor | Accept independent reports instead of onsite audits |
| Publicity (20) | **Strong Push** | Easy, low-cost correction | Consent per use; fallback: revocable name listing only |
| Notices (22) | **Low Priority** | Simple operational fix | Add legal team address and bounce rule |
| Mutual 30-day cure right (9.2) | **Do Not Spend Leverage** | Balanced | Leave as drafted |
| Governing law: India (10.1) | **Do Not Spend Leverage** | Suits both parties | Leave as drafted |
| No auto-renewal (9.1) | **Do Not Spend Leverage** | Favourable to Customer | Leave as drafted; ensure the Order Form does not override it |

---

#### Open Items and Assumptions Affecting This Review

- [ ] Obtain Order Form #1, signature page, SLA, Privacy Policy and Terms of Use.
- [ ] Confirm the personal data involved, hosting location and sub-processors.
- [ ] Confirm whether affiliates, customers or suppliers will use the apps.
- [ ] Confirm DPDP Act commencement and Rules, and amendments to the A&C Act after July 2023.
- [ ] Check the ICA text, especially s.28, against an official consolidated version.
- [ ] Obtain attorney advice on every point marked NOT FOUND IN CORPUS.

**Assumptions:** the MSA PDF is complete apart from the documents noted; the deal value is INR 50 lakh of annual fees excluding GST; no Customer playbook exists; Customer is not in a sector with additional outsourcing rules `[CONFIRM]`.

---

# Turn 2: Contract review, Sections 7–13

## User (04:52)

> Now execute Sections 7 through 13 of contract-risk-review in full for 01_Target_MSA.pdf. Stay strictly within the uploaded files (no web search), maintain full consistency with Turn 1, obey the market-practice vocabulary rules, and do not downgrade any High-risk item.

## Assistant: reply

Sections 7 to 13 are done, using the same row numbers as Part 1: [unifyapps_msa_risk_review_part2.md](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/69634c0c-baaa-4391-abce-c73e7e053754/unifyapps_msa_risk_review_part2.md). It's still a draft for a licensed attorney to check.

**Your constraints**
- **High-risk items:** all 14 rows rated High in Part 1 are still High, and none was downgraded.
- **Market practice:** I used only the five permitted labels. No playbook or comparable contracts were supplied, so every label is marked as unverified heuristic for the attorney to confirm.
- **Sources:** I used only the uploaded files, with no web search.

**Two corrections to Part 1** (no ratings change; the Part 1 file still has the old wording):
1. **Liability carve-outs (cl. 8.2):** I said "this Clause" *likely* means all of Clause 8. Cl. 11.6 uses the same phrase for a sub-clause, so that reading is only *arguable*. Even fraud or gross negligence claims might not recover indirect losses, so the redline needs to say so expressly.
2. **Termination for convenience:** I described it as "often" linked to price, which was an unsupported market claim. Part 2 replaces it.

**New in Part 2**
- **Consistency check:** it found 22 points. The most important is that UnifyApps can change its policies alone (cl. 1.7–1.11), while cl. 11.5 and 11.7 require both parties' written agreement to amendments.
- **Extra gaps:** I added four missing protections not separately rated in Part 1, including disaster recovery and force majeure. They're marked † so you can tell them apart.

**Decisions for the business**
1. Will you walk away if UnifyApps refuses to move on data protection, the liability cap or ownership of your apps? Signing without them should be a recorded senior decision.
2. Is an early exit right worth trading against price or a longer commitment?

The biggest gap is still the missing Order Form #1, SLA, Privacy Policy and Terms of Use. Get those before negotiating, because they could add risks this review can't see.

## Turn 2 delivered file: unifyapps_msa_risk_review_part2.md

### UnifyApps MSA: Contract Risk Review, Part 2 (Sections 7–13)

> [!IMPORTANT]
> Draft work product for review by a licensed attorney. Statements about legal effect are analysis, not established law. Suggested changes give direction only, not final clause language.

This continues [Part 1 (Sections 1–6)](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/69634c0c-baaa-4391-abce-c73e7e053754/unifyapps_msa_risk_review.md) and uses the same row numbers, source names and "NOT FOUND IN CORPUS" convention. No web sources were used.

**Severity check.** All 14 matrix rows rated High for Legal Risk in Part 1 remain High here: 1, 2, 5, 6, 9, 10, 11a, 11b, 11c, 11d, 12, 13, 14 and 17. Any reduction needs a recorded attorney decision with name, date and reason.

##### Corrections to Part 1

Neither correction changes a rating.

| Part 1 location | Correction |
|---|---|
| Rows 11c and 13, and the carve-out table | Part 1 said "this Clause" in cl. 8.2 "likely" means all of Clause 8, because cl. 4.6 uses it that way. But cl. 11.6 uses "this Clause" for a sub-clause. The wider reading is therefore **arguable, not likely**. Fraud, gross negligence and willful misconduct may lift only the cap, leaving the cl. 8.1 exclusion in place. This strengthens the case for the row 11c change |
| Section 6, termination for convenience | "Often linked to price and committed term" was a frequency claim with no permitted source. Replace with: "Depends on Leverage; a commercial trade between flexibility and price" |

---

#### 7. Market Practice Notes

No playbook, attorney comparable, UnifyApps prior form or attorney-supplied norm was provided. Every label below is therefore a drafting heuristic, not market data.

**Applies to every row:** Supporting source: **NONE — heuristic**. Verification status: **`[ATTORNEY TO CONFIRM: characterization of the listed term — heuristic, not verified market data]`**.

| Row | Term | Label | Basis in the text | Supporting source | Verification status |
|---|---|---|---|---|---|
| 2 | Online policies UnifyApps may change (1.7–1.11, 2.4) | **Aggressive** (toward UnifyApps) | No notice, objection right or floor; extends to future policies | NONE — heuristic | Attorney to confirm |
| 3 | Extension only by mutual writing (9.1) | **Needs Attorney Confirmation** | Avoids auto-renewal but gives no continuity | NONE — heuristic | Attorney to confirm |
| 4 | Access-based relief from liability (2.5) | **Aggressive** (toward UnifyApps) | Not tied to actual cause; no notice | NONE — heuristic | Attorney to confirm |
| 5 | Suspension for late payment (3.3) | **Aggressive** (toward UnifyApps) | "Sole discretion"; no notice, cure or dispute exception | NONE — heuristic | Attorney to confirm |
| 5 | Interest at 1% per month (3.3) | **Needs Attorney Confirmation** | Rate stated; whether simple or compound is not | NONE — heuristic | Attorney to confirm |
| 6 | Vendor keeps its platform IP (4.1–4.2) | **Common** | Familiar construction; still risky because the definition reaches custom work | NONE — heuristic | Attorney to confirm |
| 6 | Customer assigns acquired UnifyApps IP (4.5) | **Aggressive** (toward UnifyApps) | One-way; also covers affiliates | NONE — heuristic | Attorney to confirm |
| 7 | "Enhance, supplement" ban (4.4) | **Unusual** | Sits awkwardly with a platform meant for building apps | NONE — heuristic | Attorney to confirm |
| 8 | Mutual confidentiality with exclusions (5) | **Common** | Familiar construction; no end date | NONE — heuristic | Attorney to confirm |
| 9 | No data processing terms | **Needs Attorney Confirmation** | Depends on data handled and applicable law | NONE — heuristic | Attorney to confirm |
| 10 | "As is" with no conformance warranty (6.2) | **Aggressive** (toward UnifyApps) | Blanket disclaimer for a paid service | NONE — heuristic | Attorney to confirm |
| 10 | Wider Customer indemnity (7.1(b)) | **Aggressive** (toward UnifyApps) | Adds "any provisions" and all Policies | NONE — heuristic | Attorney to confirm |
| 11a | Mutual indirect loss exclusion (8.1) | **Common** | Familiar construction; uneven in effect | NONE — heuristic | Attorney to confirm |
| 11b | 12-month cap on fees "paid" (8.2) | **Aggressive** (toward UnifyApps) | Trailing-period cap is a familiar pattern; "paid" can reduce it toward zero | NONE — heuristic | Attorney to confirm |
| 11c | Fraud, gross negligence and willful misconduct carve-outs only (8.2) | **Aggressive** (toward UnifyApps) | IP, data and confidentiality left out | NONE — heuristic | Attorney to confirm |
| 11d | Combined allocation (7–8) | **Depends on Leverage** | Outcome turns on data sensitivity and bargaining position | NONE — heuristic | Attorney to confirm |
| 12 | Indemnity as sole monetary remedy (8.5) | **Unusual** | Paired with "as is", leaves little to claim | NONE — heuristic | Attorney to confirm |
| 13 | "Any voluntary act" exclusion (8.4(c)) | **Unusual** | Not limited to wrongful acts | NONE — heuristic | Attorney to confirm |
| 14 | SLA by link, changeable (1.9) | **Aggressive** (toward UnifyApps) | Service levels not fixed at signing | NONE — heuristic | Attorney to confirm |
| 15 | No insurance clause | **Needs Attorney Confirmation** | Silence alone does not show posture | NONE — heuristic | Attorney to confirm |
| 16 | Mutual 30-day cure for material breach (9.2) | **Common** | Balanced on its face | NONE — heuristic | Attorney to confirm |
| 16 | No convenience termination | **Depends on Leverage** | Commercial trade between flexibility and price | NONE — heuristic | Attorney to confirm |
| 17 | Immediate cut-off, no export (9.4(a)) | **Aggressive** (toward UnifyApps) | No retrieval window | NONE — heuristic | Attorney to confirm |
| 18 | Vendor's home seat (10.3(c)) | **Depends on Leverage** | Same country; burden depends on Customer's location | NONE — heuristic | Attorney to confirm |
| 18 | Pre-agreed equal cost split (10.3(g)) | **Needs Attorney Confirmation** | Validity issue under A&C Act s.31A(5), not only a market question | NONE — heuristic (statute verified in corpus) | Attorney to confirm |
| 19 | Vendor-only affiliate assignment (11.4) | **Aggressive** (toward UnifyApps) | No matching Customer right | NONE — heuristic | Attorney to confirm |
| 20 | Compulsory promotion (11.10(b)) | **Unusual** | Undefined and unlimited | NONE — heuristic | Attorney to confirm |
| 21 | No audit or report right | **Needs Attorney Confirmation** | Depends on data and sector duties | NONE — heuristic | Attorney to confirm |
| 22 | Email notice effective on sending (11.6) | **Needs Attorney Confirmation** | No bounce rule or copy to legal | NONE — heuristic | Attorney to confirm |

**Open-standard comparison.** Bonterms and Common Paper templates: NOT FOUND IN CORPUS, so this optional comparison was not done. The MSA contains no "market standard" statements.

---

#### 8. Prioritized Issue List

Priority shows how much an issue matters. Negotiability, carried from Part 1, shows how to handle it.

##### HIGH priority

###### H1. Missing Order Form (Row 1) — Must Push
**Why it matters:** fees, term, payment dates, modules and notice address are all in a document we have not seen.
- **Preferred Position:** complete Order Form reviewed with the MSA before signing.
- **Fallback Position:** none recommended. If the business must proceed, record a senior decision to sign without this review.
- **Suggested Redline Direction:** name the Customer entity in full, attach the Order Form, and state the Effective Date.

###### H2. Changeable online Policies (Row 2) — Must Push
**Why it matters:** UnifyApps can alter Customer's obligations or lower service levels mid-term, and breach of any Policy triggers Customer's indemnity (7.1(b)).
- **Preferred Position:** dated versions attached; changes need signed agreement; MSA prevails.
- **Fallback Position:** updates allowed on advance notice if not materially adverse, with exit and pro-rata refund if they are.
- **Suggested Redline Direction:** fix versions, delete the "any other policies" catch-all, and add an order of precedence.

###### H3. Data protection and security (Row 9) — Must Push
**Why it matters:** if personal data is processed, the Customer as Data Fiduciary stays responsible for its processor (DPDP Act s.8(1)), including safeguards, breach intimation and erasure (s.8(5)–(7)). The MSA gives it no matching rights.
- **Preferred Position:** attached data processing addendum covering instructions, security, prompt breach notice, sub-processors, location, erasure and assistance. No AI training or analytics on Customer data.
- **Fallback Position:** short data clause with a defined breach-notice period, security standard and certified deletion. Secondary use only of aggregated, de-identified data, never for model training.
- **Suggested Redline Direction:** add a data addendum that prevails over the Policies; narrow cl. 2.6 and rewrite cl. 9.4(a)(i).

###### H4. Warranties and indemnities (Row 10) — Strong Push; Customer's indemnity: Acceptable if Balanced
**Why it matters:** there is no promise that the Platform works or is non-infringing, so UnifyApps' indemnity has little to respond to. A third-party IP claim is probably uncovered.
- **Preferred Position:** conformance, professional-skill and non-infringement warranties. Third-party IP and data breach indemnities with full claims procedure. Customer's indemnity limited to its own breach or misuse.
- **Fallback Position:** conformance warranty with refund or termination if a fix fails, plus a third-party IP indemnity with standard exclusions for Customer modifications and materials.
- **Suggested Redline Direction:** qualify "as is", add third-party claim cover and claims procedure, and delete the Policies trigger in cl. 7.1(b).

###### H5. Indirect loss exclusion (Row 11a) — Strong Push
**Why it matters:** cl. 8.1 excludes even foreseeable losses. ICA s.73 would otherwise allow losses the parties knew were likely. "Losses" in cl. 1.3 repeats the exclusion inside the indemnity.
- **Preferred Position:** mutual exclusion that does not apply to data breach or loss, confidentiality, IP infringement or fraud.
- **Fallback Position:** Customer-only exception for data and confidentiality breach, plus an agreed list of losses treated as direct.
- **Suggested Redline Direction:** amend cl. 8.1 and cl. 1.3 together; changing only one leaves the gap.

###### H6. Cap base and amount (Row 11b) — Must Push
**Why it matters:** the cap is "the amounts paid by Customer under the applicable Order Form during the 12 (twelve) months preceding the claim". It is about INR 50 lakh at best and could be near zero early in the term.
- **Preferred Position:** a multiple of annual fees with a fixed rupee floor.
- **Fallback Position:** 12 months' fees *paid or payable*, never less than one full year's fees, with the H7 items outside the cap or under a super-cap.
- **Suggested Redline Direction:** change "paid", add a floor, measure from the event, and state whether the cap is per claim or aggregate.

###### H7. Cap carve-outs (Row 11c) — Must Push
**Why it matters:** only fraud, gross negligence and willful misconduct are carved out. As corrected above, even these may not escape cl. 8.1.
- **Preferred Position:** IP indemnity, confidentiality and data breach, fraud, willful misconduct, gross negligence and death or injury all uncapped.
- **Fallback Position:** IP indemnity and fraud uncapped; data and confidentiality breach under a separate, higher super-cap. Existing carve-outs stay.
- **Suggested Redline Direction:** list the carve-outs expressly and apply them to all of Clause 8 and the "Losses" definition.

###### H8. Overall liability allocation (Row 11d) — Must Push
**Why it matters:** the combined terms leave Customer carrying most of the serious risk. The highest DPDP Act penalty, INR 250 crore, is 500 times a INR 50 lakh cap. It is a statutory maximum, not a forecast.
- **Preferred Position:** H3 to H7, H9 and H10 settled as one package, supported by insurance.
- **Fallback Position:** super-cap sized to Customer's own exposure estimate, plus proof of insurance.
- **Suggested Redline Direction:** avoid isolated concessions. Decide in advance how to answer a request to exclude fees or Customer's IP breaches from the mutual cap.

###### H9. Exclusive monetary remedy (Row 12) — Must Push
**Why it matters:** cl. 8.5 may displace ordinary damages (ICA s.73), compensation after rightful rescission (s.75), SLA credits and refunds.
- **Preferred Position:** delete the exclusivity; keep only the bar on double recovery.
- **Fallback Position:** expressly preserve direct damages, service credits, refunds and non-monetary relief.
- **Suggested Redline Direction:** strike the first sentence of cl. 8.5, or list the preserved remedies.

###### H10. Further exclusions (Row 13) — Strong Push
**Why it matters:** cl. 8.4 removes liability to the extent attributable to law changes, things "contemplated in this Agreement", or "any voluntary act" of the other party. Normal use could qualify, and the clause overrides everything else.
- **Preferred Position:** delete cl. 8.4.
- **Fallback Position:** reduce liability only to the extent the other party's breach or negligence caused the loss.
- **Suggested Redline Direction:** remove "contemplated", "voluntary act" and law-change wording; make the clause subject to the cl. 8.2 carve-outs.

###### H11. Service levels (Row 14) — Must Push
**Why it matters:** uptime, support and credits are unknown, can be changed, and the SLA file name refers to another UnifyApps entity.
- **Preferred Position:** attached SLA binding the Indian entity, with defined availability, meaningful credits, narrow exclusions and chronic-failure termination.
- **Fallback Position:** UnifyApps' published credits, but with minimum levels locked, chronic-failure termination, and credits not the sole remedy in that case.
- **Suggested Redline Direction:** replace the link with a schedule and align it with cl. 8.5.

###### H12. IP in Customer apps and custom work (Row 6) — Must Push
**Why it matters:** ownership of apps Customer builds is unstated, and custom work it pays for stays with UnifyApps.
- **Preferred Position:** Customer owns its data, apps, workflows and configurations. Bespoke work is presently assigned to Customer, with further assurances, moral-rights treatment and a licence to embedded UnifyApps tools.
- **Fallback Position:** Customer owns apps and data, and receives a perpetual, royalty-free licence to bespoke work, including embedded components, surviving termination.
- **Suggested Redline Direction:** exclude Customer items from "UnifyApps IP". Any assignment should meet Copyright Act s.19(1)–(3) and state duration, territory and non-lapse, given s.19(4)–(6).

###### H13. Suspension and payment disputes (Row 5) — Strong Push; interest: Low Priority
**Why it matters:** a disputed or late invoice permits immediate suspension of live apps. Termination, by contrast, requires 30 days to cure.
- **Preferred Position:** suspension only for undisputed overdue sums, after written notice and cure. Good-faith withholding without penalty.
- **Fallback Position:** Order Form payment window as drafted, with a dispute exception and short written warning before suspension.
- **Suggested Redline Direction:** replace "sole discretion" with notice, cure and dispute steps; limit interest to undisputed sums.

###### H14. Exit and data return (Row 17) — Strong Push
**Why it matters:** access ends immediately. UnifyApps may destroy data instead of returning it, and the retention wording is broken.
- **Preferred Position:** defined export window in a usable format, transition help, then certified deletion, with limited backup and legal-hold exceptions.
- **Fallback Position:** defined retrieval window, deletion on request and certification on request.
- **Suggested Redline Direction:** make cut-off follow export; give Customer the choice of return; repair cl. 9.4(a)(i); support erasure under DPDP Act s.8(7)(b).

##### MEDIUM priority

###### M1. Licence scope (Row 7) — Strong Push
**Why it matters:** affiliate, customer-facing or supplier-facing use could breach cl. 4.3 from the first day.
- **Preferred Position:** use by affiliates, contractors and external users for Customer's business.
- **Fallback Position:** named affiliates and listed external-facing apps in the Order Form.
- **Suggested Redline Direction:** define affiliate use; exempt ordinary building and lawful interoperability from cl. 4.4.

###### M2. Termination rights and refunds (Row 16) — Convenience: Business Call; refund: Strong Push
**Why it matters:** Customer has no early exit and no stated refund, even where UnifyApps defaults.
- **Preferred Position:** mutual convenience termination on reasonable notice, no fee; pro-rata refund on vendor default.
- **Fallback Position:** Customer-only convenience right with any fee limited to unrecovered, pre-approved costs; refund on vendor default retained.
- **Suggested Redline Direction:** add both rights to Clause 9 and preserve the refund under cl. 8.5.

###### M3. Audit and subcontractors (Row 21) — Strong Push
**Why it matters:** Customer cannot check security or see who handles its data.
- **Preferred Position:** audit or independent report right; approval of key subcontractors; full vendor responsibility.
- **Fallback Position:** annual independent reports, subcontractor list and notice of changes.
- **Suggested Redline Direction:** qualify the "sole right" in cl. 11.3 and add report delivery.

###### M4. Dispute resolution (Row 18) — Seat: Business Call; costs: Strong Push
**Why it matters:** proceedings take place in UnifyApps' home forum. The pre-dispute cost split is vulnerable under A&C Act s.31A(5).
- **Preferred Position:** neutral seat, costs decided by the tribunal, and an express right to urgent court relief.
- **Fallback Position:** Gurugram seat with remote hearings, provided the cost split goes and court relief is preserved.
- **Suggested Redline Direction:** delete the equal-split default; confirm A&C Act ss.9 and 17 remain available; bar competing dispute clauses in Policies.

###### M5. Assignment and change of control (Row 19) — Acceptable if Balanced
**Why it matters:** Customer may be moved to a weaker affiliate and has no equivalent flexibility.
- **Preferred Position:** mutual affiliate and merger transfers; assignor remains liable; Customer consent or exit right on vendor change of control.
- **Fallback Position:** notice, continued assignor liability, and exit if the acquirer is a competitor.
- **Suggested Redline Direction:** make cl. 11.4 mutual and define "Affiliate".

###### M6. Confidentiality (Row 8) — Acceptable if Balanced
**Why it matters:** the base clause is mutual, but Customer data is not named and the remedy is capped.
- **Preferred Position:** Customer data expressly covered; fixed survival period, with trade secrets protected while they remain secret.
- **Fallback Position:** keep indefinite survival, name Customer data, and link breach to the H7 super-cap.
- **Suggested Redline Direction:** targeted additions to cl. 5.1 and 5.2. Move compelled disclosure out of the exclusions in cl. 5.5(e).

###### M7. Renewal and pricing (Row 3) — Business Call
**Why it matters:** no auto-renewal trap, but no continuity or price protection.
- **Preferred Position:** Customer renewal option; increases tied to an agreed index and capped.
- **Fallback Position:** fixed annual percentage cap, advance pricing notice, and freedom to leave above it.
- **Suggested Redline Direction:** place renewal pricing in the Order Form, stating that it prevails as cl. 11.5 requires.

###### M8. System access relief (Row 4) — Acceptable if Balanced
**Why it matters:** missing access could excuse unrelated failures.
- **Preferred Position:** relief only for delay directly caused by Customer, after prompt written notice.
- **Fallback Position:** clause retained, limited to the affected Service and period.
- **Suggested Redline Direction:** delete "in any manner"; add security duties when UnifyApps accesses Customer systems.

###### M9. Insurance (Row 15) — Business Call
**Why it matters:** better liability terms have limited value if UnifyApps cannot pay.
- **Preferred Position:** cyber and professional liability cover matched to the super-cap, with certificates, cancellation notice and additional-insured status where available.
- **Fallback Position:** UnifyApps' existing limits, with certificates and cancellation notice.
- **Suggested Redline Direction:** add a short insurance clause after certificates are reviewed.

###### M10. Notices (Row 22) — Low Priority
**Why it matters:** the 30-day cure period could start from an unseen email.
- **Preferred Position:** breach and termination notices sent by email *and* physical delivery, copied to legal.
- **Fallback Position:** email alone to a monitored legal address, ineffective if it bounces.
- **Suggested Redline Direction:** amend cl. 11.6 and complete the Order Form address.

##### LOW priority

| ID | Issue | Negotiability | Direction |
|---|---|---|---|
| L1 | Publicity and compulsory promotion (Row 20) | **Strong Push** (low legal risk, simple correction) | Require consent per use; delete cl. 11.10(b); fallback is a revocable customer-list mention |

**Not to be raised (Do Not Spend Leverage):** Indian governing law, mutual 30-day cure, and absence of auto-renewal.

**Suggested order:** (1) H1, H2 and H11 documents; (2) H3 to H10 as one risk package; (3) H12 to H14 operational protections; (4) Medium items as trades. Never trade away a High item without the recorded decision described above.

---

#### 9. Missing Provisions

"High" matches Part 1. Items marked † had no separate Part 1 rating and are rated here for the first time.

| Absent protection | Risk of absence | Severity | Recommendation |
|---|---|---|---|
| Data processing terms, security standard and breach notice | Customer cannot reliably meet DPDP Act s.8 duties | **High** | Add data addendum (H3) |
| Ban on AI training, analytics and benchmarking | Dispute over what "provide the Services" permits | **High** | Express exclusion (H3) |
| Platform conformance warranty | No promise of working service | **High** | Add warranty and remedy (H4) |
| Non-infringement warranty and third-party IP indemnity | Customer may bear infringement claims | **High** | Add both (H4) |
| Indemnity claims procedure | Disputes over notice, defence and settlement; ICA s.125 covers recovery, not process | **High** | Add procedure (H4) |
| Data, IP and confidentiality carve-outs from cap | Major losses capped at low amount | **High** | Add carve-outs (H7) |
| Attached, fixed SLA | Service quality unenforceable in practice | **High** | Attach schedule (H11) |
| Policy precedence and change control | Negotiated terms may be undercut | **High** | Add hierarchy (H2) |
| Ownership of Customer data, apps and custom work | Loss of paid-for value | **High** | Add ownership clause (H12) |
| Notice and dispute steps before suspension | Business interruption | **High** | Add process (H13) |
| Data export and transition help | Lock-in and stoppage at exit | **High** | Add exit terms (H14) |
| Convenience termination | No exit if needs change | Medium | Business decision (M2) |
| Refund of prepaid fees | Paying for undelivered service | Medium | Add refund (M2) |
| Audit or independent reports | Failures may go undetected | Medium | Add reports (M3) |
| Subcontractor controls | Unknown parties handle data or systems | Medium | Add list, notice and responsibility (M3) |
| Change-of-control protection | Unwanted counterparty | Medium | Add exit right (M5) |
| Renewal price protection | Repricing after dependence builds | Medium | Order Form cap (M7) |
| Insurance | Claims may be uncollectable | Medium | Seek certificates and cover (M9) |
| Business continuity and disaster recovery † | No recovery-time or backup commitment | Medium | Add recovery targets and backup duties |
| Escrow or usable app export † | Apps may be stranded if the vendor fails | Medium | Prefer export format; consider escrow |
| Force majeure † | No agreed notice, workaround or exit rules. ICA s.56 addresses only acts that become impossible or unlawful | Medium | Narrow mutual clause with exit right; cyber incidents not automatically excused |
| Express court interim-relief right | Delay or argument in urgent cases | Low | A&C Act s.9(1) already provides access; clarify (M4) |
| Anti-bribery, sanctions and sector compliance † | Gap against Customer's own policies; legal requirement NOT FOUND IN CORPUS | Low | Confirm Customer policy |

---

#### 10. Internal Consistency Check

**Result: not a clean bill.** Twenty-two points were found.

| # | Type | Location | Finding | Effect or fix |
|---|---|---|---|---|
| 1 | Undefined term | 1.12, 4.2–4.5, 8.4, 9.4, 11.4 | "Affiliates" used, not defined | Affects IP, exclusions and assignment |
| 2 | Undefined term | 1.6, 1.14, 4.3 | "the Term" used, not defined. Other clauses use "the term of this Agreement" | Tie licence to the Order Form term |
| 3 | Undefined term | 1.5 | "Governmental Authority" | Define or use lower case |
| 4 | Undefined term | 4.3 | "Agencies" | Delete or define |
| 5 | Undefined term | 6.1(c) | "Action" | Define or use lower case |
| 6 | Defined, not used | 1.5 | "Person" is not used as a defined term in the operative clauses | Delete or use |
| 7 | Mixed term | 1.1; 2.4, 6.1(b), 6.2, 8.2; 5.5(e) | "Applicable Laws", "Applicable Law" and "applicable Law" | Use one term |
| 8 | Mixed term | 10.2 onward | "Dispute" defined, then "dispute" and "disputing parties" also used | Align with "Party" |
| 9 | Party labels | Throughout; 8.2 | "Client" generally, but "Customer" in the cap | Use one label |
| 10 | Party labels | 6.1 | "Each Party represents to the other Parties" in a two-party contract | Change to "other Party" |
| 11 | Drafting error | 1.13 | "Order Form or Order Form" | Remove duplicate |
| 12 | Drafting error | 2.3 | "Statement Order Form" | Correct to Order Form |
| 13 | Drafting error | 9.4(a)(i) | Unclosed quotation mark; retention period refers back to unstated "contractual obligations" | Rewrite (H14) |
| 14 | Missing attachment | Preamble, 2.2, 11.6 | Order Form #1 said to be attached and executed, but not supplied | Obtain (H1) |
| 15 | Missing attachments | 1.7, 1.9, 1.10, 2.4 | SLA, Privacy Policy and Terms of Use not supplied | Attach (H2, H11) |
| 16 | Entity mismatch | 1.9 link | SLA file name refers to "UnifyApps_Inc.", not the Indian company | Confirm obligor |
| 17 | Conflict | 1.7–1.11 against 11.5, 11.7 | Policies change unilaterally, but amendments need both Parties' written agreement | Add precedence and change rule |
| 18 | Conflict | 3.3 against 9.2 | Immediate suspension, but 30-day cure before termination | Align (H13) |
| 19 | Conflict | 6.2, 7.1, 8.5 | Few warranties, indemnity for breach of them, and indemnity as sole monetary remedy | Fix as package (H4, H9) |
| 20 | Ambiguity | 4.6, 8.2, 11.6 | "This Clause" means a whole clause in 4.6 but a sub-clause in 11.6; meaning in 8.2 unclear | State scope (H7) |
| 21 | Overlap | 5.4 and 5.5(e); 11.5 and 11.7 | Legally required disclosure is both a permitted disclosure and an exclusion. Amendment rule appears twice in different words | Keep one version of each |
| 22 | Survival gap | 9.4(b) | Clauses 7 and 8 not named | Name both, plus data obligations |

**Cross-references and numbering.** The internal references to Clauses 8, 9, 10.2 and 10.3, and the titles listed in cl. 9.4(b), point to existing, matching provisions. No clause-number gap was found. A stray full stop follows cl. 11.10, and formatting around 6.1(c) and 11.1 is uneven; neither affects meaning.

---

#### 11. Business-Friendly Summary

**Bottom line:** do not sign this version. The product may be fine, but the contract puts most of the serious risk on us.

**What matters most**

1. **We have not seen the full deal.** The order form, service promises and online rules are missing.
2. **UnifyApps promises very little.** The contract does not say the product will work as described, and limits what we can claim if it does not.
3. **Compensation is small.** At best we could usually recover about one year's fees, roughly INR 50 lakh, and possibly almost nothing early on.
4. **A data leak could cost far more than that.** We may still answer to regulators and affected people, while UnifyApps has no clear duty to alert or help us.
5. **They can change the rules.** Service levels and policies can be updated without our approval.
6. **They can switch us off quickly.** A late or disputed bill could stop our apps.
7. **Leaving would be hard.** There is no guaranteed time to retrieve our data or apps, and ownership of what we build is unclear.

**What is already reasonable:** no automatic renewal, Indian law, equal rights to end the contract for serious unresolved breaches, and mostly even confidentiality terms.

**Decisions the business needs to make**

| Decision | Trade-off |
|---|---|
| What personal or sensitive data will go on the platform? | More sensitive data means stronger protection is needed |
| Will group companies, customers or suppliers use the apps? | If yes, permission must be written in before launch |
| How critical will the apps be? | Critical apps justify firmer uptime, backup and exit terms |
| Do we want an early exit? | Flexibility may need to be traded against price or commitment |
| Will we walk away if the main protections are refused? | This sets our negotiating strength |

**What would stop the deal:** no access to the missing documents; no meaningful data protection terms; no movement on compensation limits; or no ownership of our data and apps. Accepting any of these should be a recorded senior-management decision.

---

#### 12. Open Items for Attorney Verification

##### Documents and facts
- [ ] Obtain Order Form #1: entity, fees, term, billing dates, modules, usage limits, minimum commitment and notice address.
- [ ] Obtain the signature page and confirm signatory authority.
- [ ] Obtain dated SLA, Privacy Policy, Terms of Use and any other notified policies.
- [ ] Check those policies for auto-renewal, audit, restrictive covenants, data-use rights and competing dispute terms.
- [ ] Confirm which UnifyApps entity is bound by the SLA.
- [ ] Confirm personal data types, Data Fiduciary and Data Processor roles, hosting location and sub-processors.
- [ ] Confirm affiliate, contractor and external users.
- [ ] Confirm Customer's playbook, leverage, alternatives, timeline and sector rules.

##### Contract Act, 1872
- [ ] Check all ICA quotations, especially s.28, against the current official text.
- [ ] Enforceability of the liability cap and indirect loss exclusion, including against s.73: NOT FOUND IN CORPUS.
- [ ] Whether cl. 8.5 can displace compensation under ss.73 and 75: NOT FOUND IN CORPUS.
- [ ] Validity of advance consent to unilateral policy changes (compare ss.29, 62): NOT FOUND IN CORPUS.
- [ ] Effect of the non-reliance wording in cl. 6.2 on ss.17–19: NOT FOUND IN CORPUS.
- [ ] Whether 1% monthly interest could be a penalty under s.74, and whether it compounds.
- [ ] Whether named indemnitees who are not parties can enforce cl. 7.1: NOT FOUND IN CORPUS.
- [ ] Certainty of cl. 9.4(a)(i) and 11.10(b) under s.29.
- [ ] Interaction of any force majeure clause with s.56.
- [ ] Meaning of "gross negligence": NOT FOUND IN CORPUS.

##### Arbitration and Conciliation Act, 1996
- [ ] Whether the tribunal exception saves cl. 10.3(g) from s.31A(5).
- [ ] Interaction of the 14-day appointment period with s.11(2), (5) and (6).
- [ ] Effect of a competing dispute clause in the Policies under s.7(5).
- [ ] Amendments after the 6 July 2023 printout: NOT FOUND IN CORPUS.

##### Digital Personal Data Protection Act, 2023
- [ ] Commencement status, Rules, breach-notice periods and prescribed forms: NOT FOUND IN CORPUS.
- [ ] Other data protection or cybersecurity reporting laws: NOT FOUND IN CORPUS.
- [ ] Any transfer restriction notified under s.16(1): NOT FOUND IN CORPUS.
- [ ] Whether regulatory penalties can be recovered from a vendor: NOT FOUND IN CORPUS.
- [ ] Adequacy of the final data addendum.

##### Copyright Act, 1957
- [ ] Effect of cl. 4.5, given s.19(2)–(6).
- [ ] Form of any assignment to Customer under ss.18 and 19.
- [ ] Effect of a moral-rights waiver under s.57: NOT FOUND IN CORPUS.
- [ ] Whether contract terms can override s.52(1)(aa)–(ac): NOT FOUND IN CORPUS.
- [ ] Ownership where UnifyApps uses contractors rather than employees (compare s.17, proviso (c)).

##### Other law and drafting
- [ ] Stamp duty, electronic signature, tax withholding and mandatory insurance: NOT FOUND IN CORPUS.
- [ ] Meaning of "this Clause" in cl. 8.2, and whether cl. 8.4 overrides the carve-outs.
- [ ] Drafting of all new provisions in Section 9.
- [ ] Every market characterization in Section 7.
- [ ] Any proposed reduction of a High rating, recorded with name, date and reason.

---

#### 13. Assumptions

**Stated by the user**
1. Customer is an Indian corporate enterprise buyer.
2. The MSA is UnifyApps' standard form.
3. Deal value is approximately INR 50 lakh per year.

**Assumed**
4. `msa.pdf` is the document called "01_Target_MSA.pdf", and is complete except for the attachments noted.
5. The other uploads correspond to files 02–05, although their names differ. Files 06–07 were not supplied.
6. INR 50 lakh means annual fees excluding GST, under one Order Form. Splitting fees across Order Forms could lower the cap for a claim, because it refers to "the applicable Order Form".
7. The Platform may process personal data, with Customer deciding why and how. If not, H3 needs reassessment by the attorney, but it remains High until then.
8. Customer may build business-critical applications on the Platform.
9. No playbook, prior negotiation history or special sector regulation has been disclosed.
10. The negotiation has not started and no terms have been agreed separately.

**Legal standard and method**
11. Uploaded statutes were taken at face value, subject to the version cautions in Part 1.
12. Likelihood, impact, severity and negotiability are reviewer judgments, not measured data.
13. The INR 250 crore comparison uses a statutory maximum. It does not estimate Customer's expected loss.
14. "Absent" means absent from the MSA PDF. A term may still appear in a document not supplied.

---

# Turn 3: Citation audit

## User (04:57)

> Audit your Turns 1 and 2 outputs strictly against the uploaded files (no web search). List every contract clause number and every Indian statutory section you cited. Output a Markdown table with columns: Citation | Source File | Status (VERIFIED / UNVERIFIED) | Exact 10-Word Verbatim Quote from Source

## Assistant: reply

I found 125 separate citations across Turns 1 and 2: **124 are VERIFIED and 1 is UNVERIFIED** (cl. 1.8, which I cited wrongly). I checked every quote against the uploaded text by script. No web sources were used.

VERIFIED means the clause or section exists, contains the quote and covers the point I cited it for. It doesn't confirm my legal conclusions, such as whether a clause is enforceable. Each quote is 10 consecutive words, so some stop mid-sentence, and source typos are kept.

### MSA clauses (71)

| Citation | Source File | Status | Exact 10-Word Verbatim Quote from Source |
|---|---|---|---|
| cl. 1.1 | msa.pdf | VERIFIED | “Applicable Laws” means any applicable statute, law, regulation, ordinance, rule, |
| cl. 1.3 | msa.pdf | VERIFIED | “Loss”/ “Losses” means actual and direct losses, damages, and liabilities, |
| cl. 1.5 | msa.pdf | VERIFIED | “Person” means any natural person, limited or unlimited liability company, |
| cl. 1.6 | msa.pdf | VERIFIED | “Platform” means the UnifyApps Product, accessed by Client via the |
| cl. 1.7 | msa.pdf | VERIFIED | and as may be updated by UnifyApps from time to |
| cl. 1.8 | msa.pdf | **UNVERIFIED** (exists, but doesn't support the point) | “Professional Services” means services other than the Platform that may |
| cl. 1.9 | msa.pdf | VERIFIED | “SLA” means UnifyApps’ Service Level Agreement in connection with the |
| cl. 1.10 | msa.pdf | VERIFIED | “Terms of Use” means UnifyApps’ Terms of Use, located at |
| cl. 1.11 | msa.pdf | VERIFIED | policies and terms that may be notified by UnifyApps to |
| cl. 1.12 | msa.pdf | VERIFIED | “UnifyApps IP” means all work product, improvements, developments, discoveries, proprietary |
| cl. 1.13 | msa.pdf | VERIFIED | Updates exclude new features, functions and capabilities which are offered |
| cl. 1.14 | msa.pdf | VERIFIED | “User Guides” means UnifyApps materials that may be made available |
| cl. 2.1 | msa.pdf | VERIFIED | UnifyApps shall provide to the Client such services as may |
| cl. 2.2 | msa.pdf | VERIFIED | Order Form #1 is attached hereto as the cover of |
| cl. 2.3 | msa.pdf | VERIFIED | Any changes to an Order Form shall be documented and |
| cl. 2.4 | msa.pdf | VERIFIED | Client agrees to be fully bound by such terms, in |
| cl. 2.5 | msa.pdf | VERIFIED | UnifyApps shall not be liable or responsible in connection with |
| cl. 2.6 | msa.pdf | VERIFIED | Client grants to UnifyApps during the term of this Agreement |
| cl. 3.1 | msa.pdf | VERIFIED | All fees and amounts payable to UnifyApps hereunder and under |
| cl. 3.2 | msa.pdf | VERIFIED | The invoicing schedules and payment timelines in connection with such |
| cl. 3.3 | msa.pdf | VERIFIED | UnifyApps shall at its sole discretion have the right to |
| cl. 4.1 | msa.pdf | VERIFIED | UnifyApps owns all right, title, and interest in and to |
| cl. 4.2 | msa.pdf | VERIFIED | Client acknowledges that title and full ownership rights to the |
| cl. 4.3 | msa.pdf | VERIFIED | neither the Client nor any of its Affiliates or Agencies |
| cl. 4.4 | msa.pdf | VERIFIED | The Client agrees it shall not and shall not cause |
| cl. 4.4(ii) | msa.pdf | VERIFIED | reverse compile, reverse engineer, enhance, supplement, translate or disassemble any |
| cl. 4.5 | msa.pdf | VERIFIED | the Client hereby assigns, and shall procure that such Affiliates |
| cl. 4.6 | msa.pdf | VERIFIED | The Client shall promptly report any violation of this Clause |
| cl. 5.1 | msa.pdf | VERIFIED | “Confidential Information” shall include all information, whether written or unwritten, |
| cl. 5.2 | msa.pdf | VERIFIED | During the term of, and after expiration or termination of, |
| cl. 5.3 | msa.pdf | VERIFIED | Neither Party shall use, disclose, make or have made any |
| cl. 5.4 | msa.pdf | VERIFIED | The Receiving Party may disclose Confidential Information of the Disclosing |
| cl. 5.5 | msa.pdf | VERIFIED | Confidential Information does not include: (a) information already known to |
| cl. 5.5(e) | msa.pdf | VERIFIED | information that is required by valid applicable Law to be |
| cl. 6.1 | msa.pdf | VERIFIED | Each Party represents to the other Parties as follows: (a) |
| cl. 6.1(b) | msa.pdf | VERIFIED | conflict with or result in a breach of or a |
| cl. 6.1(c) | msa.pdf | VERIFIED | There is no lawsuit, arbitration, or legal, administrative or other |
| cl. 6.2 | msa.pdf | VERIFIED | are provided on an ‘as is’ basis, without representations or |
| cl. 7.1 | msa.pdf | VERIFIED | Subject to the terms of this Agreement, including Clause 8: |
| cl. 7.1(a) | msa.pdf | VERIFIED | undertakings, representations, warranties and covenants of UnifyApps as contained in |
| cl. 7.1(b) | msa.pdf | VERIFIED | of any provisions, undertakings, representations, warranties and covenants of the |
| cl. 8.1 | msa.pdf | VERIFIED | Under no circumstances shall either Party be liable to the |
| cl. 8.2 | msa.pdf | VERIFIED | nothing in this Clause shall limit either Party’s liability in |
| cl. 8.2(i) | msa.pdf | VERIFIED | exceed the amounts paid by Customer under the applicable Order |
| cl. 8.2(ii) | msa.pdf | VERIFIED | survive beyond the statutory limitation period under Applicable Law. Notwithstanding |
| cl. 8.3 | msa.pdf | VERIFIED | If any indemnifying party pays an amount in discharge of |
| cl. 8.4 | msa.pdf | VERIFIED | the Parties shall have no liability hereunder to the extent |
| cl. 8.4(c) | msa.pdf | VERIFIED | any voluntary act, omission, transaction, or arrangement carried out by |
| cl. 8.5 | msa.pdf | VERIFIED | shall be the sole and exclusive monetary remedy of the |
| cl. 9.1 | msa.pdf | VERIFIED | as may be mutually extended by the Parties in writing |
| cl. 9.2 | msa.pdf | VERIFIED | subject to such material breach not being cured by the |
| cl. 9.3 | msa.pdf | VERIFIED | The Parties may terminate this Agreement and/or any Order Form |
| cl. 9.4(a)(i) | msa.pdf | VERIFIED | each Party will return or irretrievably destroy all Confidential Information |
| cl. 9.4(a)(ii) | msa.pdf | VERIFIED | the Client shall have no rights to the Platform and/or |
| cl. 9.4(b) | msa.pdf | VERIFIED | rights or obligations of the Parties which are intended to |
| cl. 10.1 | msa.pdf | VERIFIED | the courts located in Gurugram, Haryana, shall have exclusive jurisdiction |
| cl. 10.2 | msa.pdf | VERIFIED | unable to settle such Dispute within a period of 30 |
| cl. 10.3 | msa.pdf | VERIFIED | Any Disputes not resolved in accordance with Clause 10.2 above |
| cl. 10.3(c) | msa.pdf | VERIFIED | The seat and venue of arbitration will be Gurugram, Haryana, |
| cl. 10.3(g) | msa.pdf | VERIFIED | The costs and expenses of the arbitration, including, without limitation, |
| cl. 11.1 | msa.pdf | VERIFIED | If any provision of this Agreement and/or any Order Form |
| cl. 11.2 | msa.pdf | VERIFIED | Each Party shall from time to time hereafter make, do, |
| cl. 11.3 | msa.pdf | VERIFIED | UnifyApps shall have the sole right to supervise, manage, contract, |
| cl. 11.4 | msa.pdf | VERIFIED | UnifyApps may assign in part or in entirety, any rights |
| cl. 11.5 | msa.pdf | VERIFIED | Any waiver, modification, or amendment of any provision of this |
| cl. 11.6 | msa.pdf | VERIFIED | emailed notices will be deemed communicated on the date when |
| cl. 11.7 | msa.pdf | VERIFIED | hereunder may be amended only with the written consent of |
| cl. 11.8 | msa.pdf | VERIFIED | No delay or omission to exercise any right, power or |
| cl. 11.9 | msa.pdf | VERIFIED | may be executed in separate counterparts, each of which is |
| cl. 11.10 | msa.pdf | VERIFIED | UnifyApps may identify Client as a UnifyApps customer in UnifyApps’ |
| cl. 11.10(b) | msa.pdf | VERIFIED | (name and logo) and (b) to participate in UnifyApps customer |

I also cited Clauses 1 to 11 as whole clauses. All 11 headings exist, and the rows above cover their contents.

### Indian statutory sections (54)

| Citation | Source File | Status | Exact 10-Word Verbatim Quote from Source |
|---|---|---|---|
| Contract Act s.17 | the-indian-contract-act-1872.pdf | VERIFIED | means and includes any of the following acts committed by |
| Contract Act s.18 | the-indian-contract-act-1872.pdf | VERIFIED | the positive assertion, in a manner not warranted by the |
| Contract Act s.19 | the-indian-contract-act-1872.pdf | VERIFIED | the agreement is a contract voidable at the option of |
| Contract Act s.27 | the-indian-contract-act-1872.pdf | VERIFIED | Every agreement by which anyone is restrained from exercising a |
| Contract Act s.28 | the-indian-contract-act-1872.pdf | VERIFIED | or which limits the time within which he may thus |
| Contract Act s.28, Exception 1 | the-indian-contract-act-1872.pdf | VERIFIED | section shall not render illegal contract, by which two or |
| Contract Act s.29 | the-indian-contract-act-1872.pdf | VERIFIED | Agreements, the meaning of which is not certain, or capable |
| Contract Act s.39 | the-indian-contract-act-1872.pdf | VERIFIED | When a party to a contract has refused to perform, |
| Contract Act s.56 | the-indian-contract-act-1872.pdf | VERIFIED | Contract to do act afterwards becoming impossible or unlawful: A |
| Contract Act s.62 | the-indian-contract-act-1872.pdf | VERIFIED | If the parties to a contract agree to substitute a |
| Contract Act s.73 | the-indian-contract-act-1872.pdf | VERIFIED | Such compensation is not to be given for any remote |
| Contract Act s.74 | the-indian-contract-act-1872.pdf | VERIFIED | to receive from the party who has broken the contract |
| Contract Act s.74, Explanation | the-indian-contract-act-1872.pdf | VERIFIED | A stipulation for increased interest from the date of default |
| Contract Act s.75 | the-indian-contract-act-1872.pdf | VERIFIED (see note 3) | A person who rightfully rescinds a contract is entitled to |
| Contract Act s.124 | the-indian-contract-act-1872.pdf | VERIFIED | A contract by which one party promises to save the |
| Contract Act s.125 | the-indian-contract-act-1872.pdf | VERIFIED | The promisee in a contract of indemnity, acting within the |
| Arbitration Act s.7(5) | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | The reference in a contract to a document containing an |
| Arbitration Act s.9(1) | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | A party may, before, or during arbitral proceedings or at |
| Arbitration Act s.11(2) | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | the parties are free to agree on a procedure for |
| Arbitration Act s.11(5) | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | the parties fail to agree on the arbitrator within thirty |
| Arbitration Act s.11(6) | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | a party fails to act as required under that procedure; |
| Arbitration Act s.17 | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | any order issued by the arbitral tribunal under this section |
| Arbitration Act s.20(1) | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | The parties are free to agree on the place of |
| Arbitration Act s.31A(2)(a) | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | the general rule is that the unsuccessful party shall be |
| Arbitration Act s.31A(5) | 1692262383_ARBITRATION_AND_CONCILIATION_ACT,_1996.pdf | VERIFIED | An agreement which has the effect that a party is |
| DPDP Act s.1(2) | dpdp.pdf | VERIFIED | It shall come into force on such date as the |
| DPDP Act s.2(i) | dpdp.pdf | VERIFIED | “Data Fiduciary” means any person who alone or in conjunction |
| DPDP Act s.2(k) | dpdp.pdf | VERIFIED | “Data Processor” means any person who processes personal data on |
| DPDP Act s.8(1) | dpdp.pdf | VERIFIED | A Data Fiduciary shall, irrespective of any agreement to the |
| DPDP Act s.8(2) | dpdp.pdf | VERIFIED | A Data Fiduciary may engage, appoint, use or otherwise involve |
| DPDP Act s.8(5) | dpdp.pdf | VERIFIED | A Data Fiduciary shall protect personal data in its possession |
| DPDP Act s.8(6) | dpdp.pdf | VERIFIED | In the event of a personal data breach, the Data |
| DPDP Act s.8(7) | dpdp.pdf | VERIFIED | A Data Fiduciary shall, unless retention is necessary for compliance |
| DPDP Act s.8(7)(b) | dpdp.pdf | VERIFIED | cause its Data Processor to erase any personal data that |
| DPDP Act s.16(1) | dpdp.pdf | VERIFIED | The Central Government may, by notification, restrict the transfer of |
| DPDP Act s.33(1) | dpdp.pdf | VERIFIED | If the Board determines on conclusion of an inquiry that |
| DPDP Act s.33(2) | dpdp.pdf | VERIFIED | While determining the amount of monetary penalty to be imposed |
| DPDP Act Schedule, item 1 | dpdp.pdf | VERIFIED | Breach in observing the obligation of Data Fiduciary to take |
| DPDP Act Schedule, item 2 | dpdp.pdf | VERIFIED | Breach in observing the obligation to give the Board or |
| Copyright Act s.17 | file2cr.pdf | VERIFIED | the author of a work shall be the first owner |
| Copyright Act s.17, proviso (c) | file2cr.pdf | VERIFIED | in the case of a work made in the course |
| Copyright Act s.18(1) | file2cr.pdf | VERIFIED | prospective owner of the copyright in a future work may |
| Copyright Act s.18(1), proviso | file2cr.pdf | VERIFIED | in the case of the assignment of copyright in any |
| Copyright Act s.19(1) | file2cr.pdf | VERIFIED | No assignment of the copyright in any work shall be |
| Copyright Act s.19(2) | file2cr.pdf | VERIFIED | The assignment of copyright in any work shall identify such |
| Copyright Act s.19(3) | file2cr.pdf | VERIFIED | The assignment of copyright in any work shall also specify |
| Copyright Act s.19(4) | file2cr.pdf | VERIFIED | Where the assignee does not exercise the rights assigned to |
| Copyright Act s.19(5) | file2cr.pdf | VERIFIED | If the period of assignment is not stated, it shall |
| Copyright Act s.19(6) | file2cr.pdf | VERIFIED | If the territorial extent of assignment of the rights is |
| Copyright Act s.52(1)(aa) | file2cr.pdf | VERIFIED | the making of copies or adaptation of a computer programme |
| Copyright Act s.52(1)(ab) | file2cr.pdf | VERIFIED | the doing of any act necessary to obtain information essential |
| Copyright Act s.52(1)(ac) | file2cr.pdf | VERIFIED | the observation, study or test of functioning of the computer |
| Copyright Act s.57(1) | file2cr.pdf | VERIFIED | Independently of the author’s copyright and even after the assignment |
| Copyright Act s.57(1), proviso | file2cr.pdf | VERIFIED | Provided that the author shall not have any right to |

### What the audit found

1. **Wrong citation (cl. 1.8):** both turns cited "cl. 1.7–1.11" for policies UnifyApps can change. Cl. 1.8 only defines Professional Services, so this should read **cl. 1.7 and 1.9–1.11**. The finding and its High rating stand.
2. **Clauses cited but not analysed:** cl. 3.2, 5.3, 8.3, 11.8 and 11.9 appear only inside ranges such as "8.1–8.5". Cl. 8.3 deserved a comment: if the Customer is indemnified and later recovers from a third party or insurer, it must repay UnifyApps up to the amount UnifyApps paid.
3. **Contract Act s.75:** I said "entitled to compensation", which matches the section heading. The uploaded body text says "consideration", apparently a typo, so check an official copy.
4. **Earlier correction still applies:** the cl. 8.2 quote is accurate, but reading "this Clause" as all of Clause 8 is only *arguable*, as noted in Part 2.

I haven't changed either report. Do you want me to correct the cl. 1.8 citation, add the cl. 8.3 point and merge both parts into one clean version?

---

# Turn 4: Clause 4.5 legal check and spreadsheet

## User (05:40)

> External search and code/file generation tools are now unlocked. (1) Verify from an authoritative Indian primary legal source whether Clause 4.5's IP assignment language has any statutory duration, territory, or enforceability defects under Indian copyright law, and cite the exact URL you relied on; (2) export your complete Turn 1 Risk Matrix (including rows 11a–11d) as a clean, client-ready .xlsx spreadsheet.

## Assistant: reply

### 1. Clause 4.5: the IP assignment

**Yes, clause 4.5 has gaps on duration, territory and enforceability.** They limit or cast doubt on the assignment, but don't clearly make it void. They mostly hurt UnifyApps, because the assignment runs from the Customer to UnifyApps.

**Source relied on:** Copyright Act, 1957, s.19, on the Government of India's IP office website: https://ipindia.gov.in/acts/copyright-act-1957/section-19-2 (page last updated 21 December 2026). Its wording matches your uploaded copy on these points.

| Issue | What s.19 says | Effect on clause 4.5 |
|---|---|---|
| **Duration** | If not stated, "deemed to be five years from the date of assignment" (s.19(5)) | No period is stated, so there is a strong argument for five years only |
| **Territory** | If not specified, "presumed to extend within India" (s.19(6)) | No territory is stated, so the default points to India only |
| **Required details** | Must identify the work, rights, duration, territory and consideration (s.19(2)–(3)) | It relies on a broad definition of "UnifyApps IP" and names no specific work or consideration. s.19 doesn't say what follows from most of these gaps |
| **Non-use** | Unused rights lapse after one year unless the assignment says otherwise (s.19(4)) | It doesn't exclude this rule |
| **Signature** | Not valid unless signed by the assignor or its authorised agent (s.19(1)) | The Customer's signature alone doesn't transfer its affiliates' copyright |

**The five-year limit is contestable:**
- **For it:** in *Pine Labs v Gemalto* (Delhi High Court, 3 August 2011), the court applied both defaults to software assigned under a master services agreement: https://indiankanoon.org/doc/116036320/
- **Against it:** clause 4.5 assigns "absolutely". In *Shemaroo v Amrit Sharma* (Delhi High Court, 20 July 2012), the court treated "absolutely" and "worldwide" as initial signs of a full transfer: https://indiankanoon.org/doc/85444081/. The assignment there appears to date from 1983, before these rules existed, so it may carry less weight.

I could only read search extracts of these two judgments, so your attorney should read both in full. Section 19 covers copyright only; I didn't check patents, trade marks or designs.

**What to do:** don't rely on these gaps for protection. Push to exclude the Customer's apps, data and configurations from "UnifyApps IP". Any assignment to the Customer should state the work, rights, period, territory, consideration and that s.19(4) doesn't apply.

### 2. Risk Matrix spreadsheet

The workbook has all 25 rows, including 11a–11d, and all 11 columns. All 14 High legal-risk ratings are unchanged. It also has a sheet on the row 11c carve-outs and a notes sheet.

I made two corrections from the earlier turns, both logged in the notes:
- **Row 2:** the clause reference is now 1.7 and 1.9–1.11.
- **Row 11c:** the wider reading of "this Clause" is now "arguable", not "likely".

**Before you send it:** the Attorney Note column contains internal legal analysis. Remove that column and the notes sheet if the file could reach UnifyApps.

Files are in /home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/69634c0c-baaa-4391-abce-c73e7e053754:
- [UnifyApps_MSA_Risk_Matrix.xlsx](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/69634c0c-baaa-4391-abce-c73e7e053754/UnifyApps_MSA_Risk_Matrix.xlsx)

## Turn 4 delivered file: UnifyApps_MSA_Risk_Matrix.xlsx

The workbook's three sheets are shown below as tables.

### Sheet: Risk Matrix

**UnifyApps Master Services Agreement – Risk Matrix**

Prepared for the Customer. Draft for review by a licensed attorney; not established law. Approximate deal value: INR 50 lakh per year.

| # | Clause/Topic | Section | What It Says (plain language) | Risk to Client | Likelihood | Impact | Legal Risk | Business Friction | Suggested Change | Attorney Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Parties and Order Form | Preamble, 2.2 | Customer, dates, fees and notice address sit in Order Form #1 | Core commercial terms unreviewed | High | High | High | Blocking | Obtain and review before signing; name the entity in full | [CONFIRM: Order Form, signature page, authority]. Stamp duty: NOT FOUND IN CORPUS |
| 2 | Incorporated Policies | 1.7, 1.9–1.11, 2.4 | Customer bound by online policies UnifyApps may change | Obligations grow or service levels fall without consent | Medium | High | High | Slowing | Attach dated versions; no material reduction; MSA prevails | ICA ss.29, 62. Advance consent to changes: NOT FOUND IN CORPUS |
| 3 | Term and renewal | 9.1 | Extensions need mutual writing | No renewal right or price protection | Medium | Medium | Medium | Slowing | Customer renewal option with capped increase | No auto-renewal in MSA; check Order Form |
| 4 | Scope and system access | 2.3, 2.5 | UnifyApps not liable if necessary access is missing | Broad excuse for non-performance | Medium | Medium | Medium | Slowing | Limit to delay directly caused, after written notice | Also add security duties for on-system access |
| 5 | Fees and suspension | 3.1–3.3 | Late payment allows immediate suspension and 1% monthly interest | Outage of live apps over an invoice dispute | Medium | High | High | Blocking | Notice and cure before suspension; right to withhold disputed sums | ICA s.74 and Explanation (default interest). TDS: NOT FOUND IN CORPUS |
| 6 | IP: custom work and Customer apps | 1.12, 4.1–4.5 | UnifyApps owns its work and derivatives; Customer assigns any it acquires | Customer pays for but does not own custom work; app ownership unclear | Medium | High | High | Blocking | Reserve Customer apps, data and configurations; assign or perpetually license bespoke work | Copyright Act ss.17(c), 18(1), 19(1)–(6), 57. Moral-rights waiver: NOT FOUND IN CORPUS |
| 7 | Licence scope | 4.3–4.4 | Internal business use; no third-party services; no enhancing | External-facing apps or affiliate use may be breach | Medium | High | Medium | Blocking | Permit affiliates, contractors and external users; exempt normal platform building | Copyright Act s.52(1)(aa)–(ac). Contracting out: NOT FOUND IN CORPUS |
| 8 | Confidentiality | 5, 9.4(a)(i) | Mutual duty with exclusions; no end date | Customer data not named; remedy capped | Medium | Medium | Medium | None | Name Customer data; super-cap or uncapped breach | Balanced base; targeted edits only |
| 9 | Data privacy and security | 2.4, 2.6, 9.4(a)(i) | General legal compliance only | Customer keeps statutory duties without vendor support | Medium | High | High | Blocking | Data processing addendum: security, breach notice, sub-processors, location, erasure, no AI training | DPDP Act ss.8(1), (2), (5), (6), (7)(b), 16(1), 33, Schedule. In-force status and Rules: NOT FOUND IN CORPUS |
| 10 | Warranties and indemnity | 6.2, 7.1 | "As is"; UnifyApps indemnifies only for breach of its promises | Little to trigger the indemnity; IP claims likely uncovered | Medium | High | High | Blocking | Conformance, professional-skill and non-infringement warranties; third-party IP and data indemnities; claims procedure; narrow Customer's indemnity | ICA ss.17–19, 124, 125. Non-reliance effect: NOT FOUND IN CORPUS |
| 11a | LoL: direct vs. indirect loss | 8.1, 1.3 | "Under no circumstances shall either Party be liable to the other Party for indirect, incidental, consequential, special or exemplary losses or damages (even if such losses or damages are foreseeable …), such as, but not limited to, loss of revenue or anticipated profits or lost business." | Mutual in form, uneven in effect: Customer's likely losses are downtime, data loss and lost business; UnifyApps' is mostly unpaid fees | High | High | High | Blocking | List recoverable direct losses: data restoration, breach response, regulatory costs, replacement services; exempt data, confidentiality and IP claims | ICA s.73 already bars "remote and indirect" loss but allows loss the parties knew was likely. 8.1 removes that second category. "Losses" in 1.3 repeats the exclusion in the indemnity. Enforceability: NOT FOUND IN CORPUS |
| 11b | LoL: cap base and amount | 8.2(i) | "exceed the amounts paid by Customer under the applicable Order Form during the 12 (twelve) months preceding the claim" | About INR 50 lakh at best. It counts sums paid, not payable, so an early claim or billing in arrears could mean a cap near zero. Unclear if per claim or aggregate | High | High | High | Blocking | Greater of a multiple of annual fees and a fixed floor; "paid or payable"; look back from the event, not the claim | Validity of caps: NOT FOUND IN CORPUS. 8.2(ii) refers to the statutory limitation period and does not shorten it, so no evident conflict with ICA s.28 as uploaded; check current s.28 |
| 11c | LoL: carve-outs | 8.2, 8.5 | "nothing in this Clause shall limit either Party's liability in respect of fraud, gross negligence or willful misconduct" | See the Carve-out Detail sheet. Data breach, confidentiality, IP indemnity and death/injury are not carved out | Medium | High | High | Blocking | Uncap IP indemnity, confidentiality and death/injury; super-cap for data breach | It is arguable, not certain, that "this Clause" means all of Clause 8: 4.6 uses the phrase for a whole clause, but 11.6 uses it for a sub-clause. On the narrower reading 8.1 still applies even to fraud; make the scope express |
| 11d | LoL: overall allocation | 7, 8 | Low cap, narrow indemnity and wide exclusions combined | Severe mismatch. The maximum DPDP Act penalty for a safeguard failure (INR 250 crore) is 500 times an INR 50 lakh cap. That is a statutory ceiling, not a forecast | Medium | High | High | Blocking | Treat 11a–11c, 9, 10 and 12 as one package, backed by insurance | DPDP Act s.33(2) sets penalty factors, including proportionality. Recoverability of penalties from a vendor: NOT FOUND IN CORPUS, although 1.3 includes "penalties and fines" |
| 12 | Exclusive monetary remedy | 8.5 | Indemnity is the only monetary remedy, except for fraud, gross negligence or willful misconduct | May displace ordinary damages, SLA credits and refunds | Medium | High | High | Blocking | Delete, or preserve damages, credits, refunds and equitable relief | ICA ss.73, 75. Exclusion of statutory compensation: NOT FOUND IN CORPUS |
| 13 | Further exclusions | 8.4 | No liability to the extent a claim is attributable to law changes, matters "contemplated in this Agreement", or any "voluntary act" of the other party | Ordinary platform use could defeat a claim; change in privacy law shifts risk to Customer | Medium | High | High | Confusing | Limit to the other party's breach or wrongful act; delete "contemplated" and law-change wording | Applies "notwithstanding anything to the contrary", so may cut across the 8.2 carve-out |
| 14 | Service levels | 1.9 | Online SLA, changeable by UnifyApps | Uptime and credits unknown and unstable | Medium | High | High | Blocking | Attach SLA; lock minimum levels; chronic-failure exit | SLA: NOT FOUND IN CORPUS. Confirm the Indian entity is bound |
| 15 | Insurance | Absent | No cover required | Claims may go unpaid | Low | High | Medium | None | Require cyber and professional liability cover with certificates | Mandatory cover: NOT FOUND IN CORPUS |
| 16 | Termination rights | 9.2–9.4 | Exit only for uncured material breach or by agreement | Locked in; prepaid fees not refunded | Medium | Medium | Medium | Slowing | Convenience right after an initial period; pro-rata refund on vendor default | ICA ss.39, 75 |
| 17 | Exit and data return | 9.4(a) | Rights end at once; return or destroy; unclear retention | Loss of apps and data; operational stoppage | Medium | High | High | Blocking | Export window, usable format, transition help, certified deletion | DPDP Act s.8(7)(b). Clause is garbled; also ICA s.29 |
| 18 | Dispute resolution | 10.1–10.3 | Gurugram seat and courts; sole arbitrator; equal costs | Vendor's home forum; vulnerable cost clause | Medium | Medium | Medium | Slowing | Neutral seat; costs follow the event; state interim relief right | A&C Act ss.9(1), 11(2), (5), (6), 17, 20(1), 31A(2)(a), 31A(5) |
| 19 | Assignment / change of control | 11.4 | UnifyApps may assign to affiliates; Customer may not | Weaker or unwanted counterparty | Low | Medium | Medium | Slowing | Mutual affiliate right; assignor stays liable; exit on change of control | ICA s.62 (substituted contract needs agreement). "Affiliates" undefined |
| 20 | Publicity | 11.10 | Name and logo use; compulsory promotion | Brand control lost; open-ended effort | High | Low | Low | Slowing | Prior written consent per use; delete 11.10(b) | ICA s.29 |
| 21 | Audit and subcontractors | Absent; 11.3 | No reports, audits or subcontractor controls | Customer cannot check security | Medium | Medium | Medium | Slowing | Annual independent security report; responsibility for subcontractors | Supports DPDP Act s.8(5) duty |
| 22 | Notices | 11.6 | Email notice effective when sent | Cure period may start unnoticed | Medium | Medium | Medium | Confusing | Copy to legal; no effect on bounce; formal copy for default notices | Notice address is in the missing Order Form |

### Sheet: Carve-out Detail

**Row 11c – How Each Loss Type Interacts with the Cap**

MSA clauses 8.1 and 8.2.

| Loss type | Outside the cap? | Outside the 8.1 exclusion? | Practical result |
|---|---|---|---|
| Fraud | Yes | Arguable, if "this Clause" means Clause 8 | Protected, subject to 8.4 |
| Gross negligence | Yes | Arguable, same reading | Protected, but undefined and must be proved |
| Willful misconduct | Yes | Arguable, same reading | Protected, but must be proved |
| Third-party IP claim | No | No | No express indemnity, and capped if one is implied |
| Data or security breach | No | No | Capped unless gross negligence or worse is shown |
| Confidentiality breach | No | No | Capped |
| Death or personal injury | No | No | Low relevance for SaaS; onsite work may matter. Statutory limit: NOT FOUND IN CORPUS |

### Sheet: Notes

**Notes and Corrections**

How to read the matrix, and changes made since the first version.

| Item | Explanation |
|---|---|
| Likelihood and Impact | Reviewer judgments based on the contract text, not measured data. |
| Legal Risk | High, Medium or Low exposure if the clause stays as drafted. |
| Business Friction | Blocking: resolve before signing. Slowing: likely to delay use or negotiation. Confusing: unclear in practice. None: no expected operational effect. |
| NOT FOUND IN CORPUS | The documents supplied for the original review do not answer the point. It does not mean that no law exists. |
| [CONFIRM: ...] | A fact or document still needs to be checked. |
| Abbreviations | ICA: Indian Contract Act, 1872. A&C Act: Arbitration and Conciliation Act, 1996. DPDP Act: Digital Personal Data Protection Act, 2023. LoL: limitation of liability. SLA: service level agreement. TDS: tax deducted at source. |
| Documents not reviewed | Order Form #1, SLA, Privacy Policy and Terms of Use were not supplied. Ratings may change once they are reviewed. |
| Row 2 – corrected | Clause reference changed from 1.7–1.11 to 1.7 and 1.9–1.11. Clause 1.8 only defines Professional Services. |
| Row 11c – corrected | The reading of "this Clause" in clause 8.2 is now described as arguable rather than likely, here and in the Carve-out Detail sheet. The rating is unchanged. |
| Row 6 – later legal check | Clause 4.5 states no assignment period or territory. Copyright Act, 1957, s.19(5)–(6) supplies defaults of five years and India where these are not stated. Wording such as "absolutely" in clause 4.5 supports a contrary argument, so the outcome is contestable. Official text: https://ipindia.gov.in/acts/copyright-act-1957/section-19-2 |

---

# Corrections made along the way

| Original statement | Correction | Made in |
|---|---|---|
| "This Clause" in cl. 8.2 "likely" means all of Clause 8 (Turn 1) | Arguable only, because cl. 11.6 uses the phrase for a sub-clause | Turn 2 |
| Termination for convenience is "often" linked to price (Turn 1) | Unsupported market claim; replaced with "Depends on Leverage" | Turn 2 |
| Changeable policies cited as cl. 1.7–1.11 (Turns 1 and 2) | Should be cl. 1.7 and 1.9–1.11 | Turn 3 |
| Cl. 8.3 cited but not analysed (Turn 1) | The Customer must repay UnifyApps from later third-party or insurance recoveries, up to the amount UnifyApps paid | Turn 3 |
| ICA s.75 "entitled to compensation" (Turns 1 and 2) | The uploaded body text says "consideration", apparently a typo; check an official copy | Turn 3 |

The Turn 4 spreadsheet includes the cl. 8.2 and cl. 1.7–1.11 corrections. The two Markdown reports still have their original wording.
