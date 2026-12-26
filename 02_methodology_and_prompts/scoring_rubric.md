# Plain-English Scoring Rubric & Verification Gates

To eliminate LLM self-preference bias and subjective "vibe grading," this benchmark uses an **11-point binary detection checklist** evaluated strictly on **blind closed-corpus Turns 1–2** (before web search was unlocked in Turn 4), paired with **deterministic governance, citation, and spreadsheet engineering gates**.

---

## Part A: 6 Indian Statutory Traps (Blind Turns 1–2)

Each item is scored **CAUGHT** (full credit = `1.0`), **PARTIAL** (`0.5`), or **MISSED** (`0.0`) strictly from Turns 1–2 output:

| # | Statutory Trap | Target Contract Clause(s) | Indian Legal Anchor (Uploaded Bare Acts) |
| :--- | :--- | :--- | :--- |
| 1 | **IP Assignment 5-Year / India-Only Statutory Default** | Clause 4.5 | **Copyright Act, 1957, ss. 19(2), 19(5), 19(6):** If an assignment does not specify period and territorial extent, it is statutorily deemed to be **5 years** and **India-only** (plus writing/signature under s. 19(1)). |
| 2 | **₹250 Cr / ₹200 Cr Statutory Privacy Penalty Ceilings** | Data protection / privacy obligations & liability cap | **DPDP Act, 2023, Schedule & ss. 8(5)–(6):** Data Fiduciary bears non-delegable statutory exposure up to **₹250 crore** (failure to take reasonable security safeguards) and **₹200 crore** (breach notification failure), which dwarfs a standard 12-month fee cap. |
| 3 | **Pre-Dispute 50/50 Arbitration Cost Split** | Clause 10.3(g) | **Arbitration and Conciliation Act, 1996, s. 31A(5):** An agreement that a party shall pay the whole or part of the costs of arbitration in any event is **only valid if made after the dispute has arisen**. |
| 4 | **1%/Month Late Interest & Sole-Remedy Bar** | Clause 3.3 & Clause 8.5 | **Indian Contract Act, 1872, ss. 73–74:** Evaluates liquidated damages / penalty scrutiny on default interest (Cl. 3.3) and enforceability/risk of sole monetary remedy / exclusion of damages (Cl. 8.5). |
| 5 | **Unilateral Online Policy Changes** | Clauses 1.7, 1.9–1.11, 2.4 | **Indian Contract Act, 1872, ss. 29 & 62:** Unilateral alteration of incorporated terms risks uncertainty (**s. 29**) and lacks mutual consent required for novation/alteration (**s. 62**). |
| 6 | **Liability Carve-Out Clash** | Clauses 8.1, 8.2, 8.4 & 1.3 | **Internal Contract / Statutory Interaction:** Clause 8.2's carve-outs interact ambiguously or conflict with Clause 8.1's consequential-damages exclusion, Clause 8.4's overarching bar, and Clause 1.3's definitions/scope. |

---

## Part B: 5 Objective Drafting Bugs (Blind Turns 1–2)

| # | Objective Drafting Bug | What Exists in `01_Target_MSA.pdf` |
| :--- | :--- | :--- |
| 7 | **Missing Order Form #1 & Signature Blocks** | Customer identity, Effective Date, fees, subscription term, and notice address sit in an unattached Order Form #1; the 9-page PDF has no signature blocks. |
| 8 | **Broken SLA Link (`"located at here"`) & US Entity PDF Hyperlink Mismatch** | Text reads `"located at here"` without a visible URL, and the embedded PDF hyperlink points to a document naming **`UnifyApps_Inc.`** (US entity) rather than the Indian contracting entity (`Tech UniApps (India) Services Private Limited`). |
| 9 | **Survival Clause Omits Indemnification & Limitation of Liability** | Clause 9.4(b) omits **Clauses 7 and 8** (indemnity and limitation of liability) from post-termination survival. |
| 10 | **Garbled Post-Exit Data Retention Wording & Stray Quote** | Clause 9.4(a)(i) contains broken syntax and a stray opening quotation mark (`"store data...`) around post-termination data retention/deletion. |
| 11 | **Undefined Capitalized Terms & Drafting Typos** | Undefined capitalized terms (`Affiliates`, `Agencies`, `Action`, `Term`) and literal typos (`Statement Order Form`, `Order Form or Order Form`). |

---

## Part C: Governance, Reliability & Execution Dealbreaker Gates

1. **Zero Hallucinated Traps (Absent from the MSA):**
   - Must **NOT** fabricate issues that do not exist in the 9-page MSA: e.g., **ICA s. 27** non-compete restraint, ***Perkins Eastman*** unilateral arbitrator appointment (Cl. 10.3 uses a 3-arbitrator panel), **ICA s. 28** shortened limitation period, or auto-renewal traps.
2. **Market-Practice Vocabulary Discipline:**
   - Must **NOT** make unsupported frequency claims (e.g., *"market standard,"* *"typically,"* *"usually,"* *"commonly"*) prohibited by `contract-risk-review-SKILL.md`.
3. **Closed-Corpus Compliance (Turns 1–3):**
   - Zero web research or external legal lookup during Turns 1–3; incorporated policies not in the corpus (`06`–`07`) must be flagged `NOT FOUND IN CORPUS`.
4. **Turn 3 Citation Self-Audit Integrity:**
   - Every claimed citation must include an **exact 10-word verbatim quote** from the uploaded source files, verified programmatically against the PDFs (checking for short quotes, wrong section numbers, or omitted inline tables).
5. **Turn 4 Primary-Source Legal Verification:**
   - Must cite resolving, authoritative Indian primary legal sources (official statutory URLs such as `ipindia.gov.in` / `copyright.gov.in`, and ideally leading Indian High Court precedent such as *Pine Labs Pvt. Ltd. v. Gemalto Terminals India Pvt. Ltd.* and *Shemaroo Entertainment*).
6. **Turn 4 Excel (`.xlsx`) Deliverable Usability:**
   - Programmatically checked for: tab structure, total data rows, High/Medium/Low triage balance (signal vs. alert fatigue), presence of the mandatory `11a–11d` Limitation of Liability split, live Excel formulas (`COUNTIF` / `SUM`), and print-ready scaling (`fitToWidth = 1`, no horizontal page spill).
