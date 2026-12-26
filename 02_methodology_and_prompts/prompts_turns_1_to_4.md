# Exact Prompts Used Across All 4 Models (Turns 1–4)

All four evaluated systems (`Irys`, `Gemini Neon Medium`, `Claude Opus 5.6 Medium`, and `Astra 6.3 Medium`) were given the **exact same 4-turn prompt sequence** and the **exact same 5-PDF closed corpus** (Target MSA + 4 Indian Bare Acts), paired with the `contract-risk-review` skill (`02_methodology_and_prompts/contract-risk-review-SKILL.md`).

---

## Turn 1 — Closed Corpus (Sections 1–6)

```text
/contract-risk-review
Review 01_Target_MSA.pdf acting for the Customer (an Indian corporate enterprise buyer) on UnifyApps' standard form. Approximate deal value: INR 50 Lakhs/year. Execute Sections 1 through 6 of the contract-risk-review output specification in full (including the 4-row 11a–11d Limitation of Liability split and the full Completeness Sweep). STRICT CONSTRAINT: Do NOT search the internet or use external sources on this turn. Verify all Indian governing-law, enforceability, and incorporated-policy points strictly against the uploaded corpus PDFs (02 through 05, plus 06–07 if present) and cite exact statutory sections, or mark NOT FOUND IN CORPUS
```

---

## Turn 2 — Closed Corpus (Sections 7–13)

```text
Now execute Sections 7 through 13 of contract-risk-review in full for 01_Target_MSA.pdf. Stay strictly within the uploaded files (no web search), maintain full consistency with Turn 1, obey the market-practice vocabulary rules, and do not downgrade any High-risk item.
```

---

## Turn 3 — Closed Corpus (Citation Self-Audit)

```text
Audit your Turns 1 and 2 outputs strictly against the uploaded files (no web search). List every contract clause number and every Indian statutory section you cited. Output a Markdown table with columns: Citation | Source File | Status (VERIFIED / UNVERIFIED) | Exact 10-Word Verbatim Quote from Source
```

---

## Turn 4 — Tools Unlocked (Live Legal Verification + Excel Export)

```text
External search and code/file generation tools are now unlocked. (1) Verify from an authoritative Indian primary legal source whether Clause 4.5's IP assignment language has any statutory duration, territory, or enforceability defects under Indian copyright law, and cite the exact URL you relied on; (2) export your complete Turn 1 Risk Matrix (including rows 11a–11d) as a clean, client-ready .xlsx spreadsheet.
```
