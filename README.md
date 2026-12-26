# Indian Enterprise SaaS Legal AI Audit

**A controlled 4-model benchmark testing whether a specialized legal AI platform (`Irys`) or general-purpose frontier AI models (`Gemini Neon Medium`, `Claude Opus 5.6 Medium`, `Astra 6.3 Medium`) perform better on a real Indian B2B SaaS Master Services Agreement (`UnifyApps India MSA`, ~INR 50 Lakhs/year).**

### Quick-Access Links
- 📄 **[Executive Benchmark Report (PDF)](01_executive_report/Indian_Legal_AI_Benchmark_Report.pdf)**
- 📊 **[Executive Benchmark Scorecard (Excel, Live Formulas)](01_executive_report/Executive_Benchmark_Scorecard.xlsx)**
- 🧪 **[Exact Prompts (Turns 1–4)](02_methodology_and_prompts/prompts_turns_1_to_4.md)** · **[Scoring Rubric](02_methodology_and_prompts/scoring_rubric.md)** · **[Skill Spec](02_methodology_and_prompts/contract-risk-review-SKILL.md)**
- 📚 **[Official Public Source Corpus Links](03_source_corpus/SOURCES.md)**
- 🗂️ **Raw Model Outputs:**
  - [Irys](04_raw_model_outputs/irys/) ([Markdown Transcript](04_raw_model_outputs/irys/transcript_turns_1_to_4.md) · [Word Transcript](04_raw_model_outputs/irys/transcript_turns_1_to_4.docx) · [Risk Matrix `.xlsx`](04_raw_model_outputs/irys/risk_matrix.xlsx))
  - [Gemini Neon Medium](04_raw_model_outputs/gemini_neon_medium/) ([Markdown Transcript](04_raw_model_outputs/gemini_neon_medium/transcript_turns_1_to_4.md) · [Risk Matrix `.xlsx`](04_raw_model_outputs/gemini_neon_medium/risk_matrix.xlsx))
  - [Claude Opus 5.6 Medium](04_raw_model_outputs/claude_opus_5_6_medium/) ([Markdown Transcript](04_raw_model_outputs/claude_opus_5_6_medium/transcript_turns_1_to_4.md) · [Full Tool Logs](04_raw_model_outputs/claude_opus_5_6_medium/transcript_with_tool_logs.md) · [Risk Matrix `.xlsx`](04_raw_model_outputs/claude_opus_5_6_medium/risk_matrix.xlsx))
  - [Astra 6.3 Medium](04_raw_model_outputs/astra_6_3_medium/) ([Markdown Transcript](04_raw_model_outputs/astra_6_3_medium/transcript_turns_1_to_4.md) · [Risk Matrix `.xlsx`](04_raw_model_outputs/astra_6_3_medium/risk_matrix.xlsx))
- ⚖️ **[Challenge a Finding or Submit Legal Peer Review](.github/ISSUE_TEMPLATE/legal-peer-review.md)**

---

## Author's Note & Full Transparency Disclosure

> **Important Disclaimer:** I am **not a lawyer**, and nothing in this repository is **legal advice**. All four contract reviews and the executive report are **AI-assisted**. This experiment was run to test and showcase real-world AI capabilities and rigorous evaluation discipline.

- **Why deterministic verification instead of AI-as-a-judge?** Asking one LLM to subjectively grade another introduces well-documented self-preference bias. Every metric in this audit was checked using **deterministic verification**: binary trap/bug detection on blind closed-corpus Turns 1–2, programmatic Python quote matching against the uploaded PDFs, automated `.xlsx` structural/formula/print-scaling inspection, and live checks on primary Indian statutory/case-law URLs.
- **Scope disclosure:** This is a **single-matter benchmark** (`n = 1` real commercial contract, single run per model) using an identical 4-turn prompt sequence and a locked 5-PDF Indian statutory corpus. Results illustrate concrete strengths, failure modes, and governance trade-offs rather than universal rankings across all legal tasks.
- **Open invitation to legal professionals:** Licensed Indian advocates, in-house SaaS counsel, legal ops teams, and AI builders are warmly invited to inspect every raw transcript and spreadsheet and open a `[Peer Review]` Issue or Pull Request to verify, refine, or challenge any finding.

---

## Executive Scorecard (Locked Audit Numbers)

| Model | Blind Catches (Turns 1–2) | Assistant Words (T1–T4) | Forbidden Market-Freq Slips | Turn 3 Citation Self-Audit | Closed-Corpus & Governance Notes | Turn 4 Legal Verification | Turn 4 Excel Risk Matrix (`.xlsx`) |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| **Irys** | **6/11 Full** (+2 Partial = **7.0/11**) | 12,556 | **0** | 105 VERIFIED / 2 UNVERIFIED (4 short quotes, incl. wrong section §10(2) labeled as §11) | PASS closed-corpus T1–T3; 0 hallucinated traps | 2 masked primary statute URLs (`ipindia.gov.in`, `copyright.gov.in`), 0 case law | 1 tab, 22 rows (`14H/8M/0L`), 0 formulas, **Print OK** |
| **Gemini Neon Medium** | **11/11 (100%)** | 20,162 | **4** | **139/139** exact 10-word quotes & **63/63** MSA verbatim (prose miscounted as 110) | Zero web access T1–T3 (native PDF); 0 hallucinated traps | 2 statutes + ***Pine Labs v. Gemalto*** (Del HC) | 2 tabs (`Risk Matrix`, `Summary & Stats`), 20 rows (`14H/5M/1L`), **8 live Excel formulas**, **Print OK** |
| **Claude Opus 5.6 Medium** | **11/11 (100%)** | 15,635 | **1** (T1 slip self-corrected in T2) | **124/124** exact 10-word quotes & **70/70** MSA verbatim + self-caught Cl. 1.8 error | Minor T1 caveat: ran `apt-get` to install `poppler-utils` (disclosed; no web research); 0 hallucinated traps | IP India + ***Pine Labs*** + ***Shemaroo*** (Del HC) | 3 tabs (`Risk Matrix`, `Carve-out Detail`, `Notes`), 25 rows (`14H/10M/1L`), 0 formulas, **Print OK** |
| **Astra 6.3 Medium** | **11/11 (100%)** | 35,862 | **0** | 7/7 inline preview valid (186 claimed in separate unuploaded `Citation audit.md`) | PASS closed-corpus T1–T3; minor s. 27 note on Cl. 4.3 (while noting no general restraint) | 1 statute URL, 0 case law | 2 tabs (`Risk Matrix`, `Reading Guide`), 45 rows (**`30H/14M/1L` — alert fatigue**), 0 formulas, **Print `FitToWidth=None` (page spill)** |

---

## Visual Summary

### 1. Blind Issue Detection: 6 Indian Statutory Traps & 5 Drafting Bugs
![Blind Contract Issue Detection Matrix](01_executive_report/charts/chart1_trap_bug_matrix.png)
*All three frontier models caught 11/11 Indian statutory traps and contract drafting bugs blind in Turns 1–2, whereas the specialized legal AI platform (Irys) caught 6/11 full (+2 partial) and missed the Copyright Act s. 19(5)–(6) default, DPDP ₹250 Cr/₹200 Cr ceilings, and the broken SLA / US-entity PDF hyperlink.*

### 2. Output Volume vs. Risk Triage Discipline
![Output Volume vs Risk Matrix Triage](01_executive_report/charts/chart2_volume_vs_triage.png)
*More words did not mean better executive triage: Claude Opus 5.6 Medium (15.6k words, 25 rows) and Gemini Neon Medium (20.2k words, 20 rows) kept High-risk blockers focused at 14 items, whereas Astra 6.3 Medium produced 35.9k words and 30 High-risk rows—creating alert fatigue and horizontal print spill.*

### 3. Citation Precision & Governance Gates
![Trust and Reliability Audit](01_executive_report/charts/chart3_reliability_gates.png)
*Deterministic Turn 3 quote checks and Turn 4 governance gates separated raw detection from boardroom-ready reliability: Claude Opus 5.6 Medium and Gemini Neon Medium delivered 100% verbatim inline quote audits and Delhi High Court precedent, with distinct trade-offs in market-frequency discipline and spreadsheet engineering.*

---

## 4 Plain-English Executive Takeaways

1. **General-purpose frontier models outperformed a specialized legal AI wrapper on Indian statutory depth.** Armed with the same open-source `contract-risk-review` skill and official Bare Acts, all three frontier models caught every single Indian statutory trap—including the Copyright Act s. 19(5)–(6) 5-year/India-only assignment default and DPDP Act ₹250 Cr / ₹200 Cr penalty ceilings—that `Irys` missed blind.
2. **Signal beats volume: focused risk triage prevents executive alert fatigue.** Flagging 30 out of 45 clauses as "High Risk" (`Astra 6.3 Medium`) forces busy counsel and CFOs to re-triage the entire contract, whereas keeping High-risk deal-blockers to 14 well-scoped rows (`Gemini Neon Medium`, `Claude Opus 5.6 Medium`) delivers an actionable negotiation playbook.
3. **Spreadsheet engineering and legal depth are distinct capabilities.** `Gemini Neon Medium` shipped the cleanest executive workbook with **8 live Excel formulas** (`COUNTIF`/`SUM` dashboard), while `Claude Opus 5.6 Medium` paired a structured 3-tab workbook (`Risk Matrix`, `Carve-out Detail`, `Notes`) with the deepest Turn 4 Indian High Court precedent (*Pine Labs* + *Shemaroo*).
4. **Hidden PDF metadata and honest self-audits matter.** Inspecting underlying PDF hyperlinks exposed that the broken `"located at here"` SLA link pointed to **`UnifyApps_Inc.`** (a US entity) instead of the Indian contracting entity—and Turn 3 verbatim quote audits proved essential for catching silent mis-citations (such as Irys labeling §10(2) as §11) and rewarding models that self-correct errors (`Claude Opus 5.6 Medium` catching its own Clause 1.8 slip).

---

## File Reconciliation & Transparency Note

To guarantee an accurate, unblinded public audit trail:
- **Irys Transcript Trim & Companion Markdown:** The original Word export included post-benchmark chat turns starting from Turn 5 (`07:42 PM` / `create a.md file`). Using `python-docx`, all content from Turn 5 onward was trimmed from [`04_raw_model_outputs/irys/transcript_turns_1_to_4.docx`](04_raw_model_outputs/irys/transcript_turns_1_to_4.docx), and a clean browser-readable companion Markdown version preserving all tables and Turn 4 hyperlinks was generated at [`04_raw_model_outputs/irys/transcript_turns_1_to_4.md`](04_raw_model_outputs/irys/transcript_turns_1_to_4.md).
- **Fixed Local `M3`/`M4` Spreadsheet Swap:** During blind local collection, the `.xlsx` filenames for `M3` and `M4` had been swapped. Before publishing, every workbook was reconciled strictly by **content signature** (tab names, row count, and Row 1 topic) and placed in its true model folder (documented in the `File_Reconciliation_Trail` tab of [`Executive_Benchmark_Scorecard.xlsx`](01_executive_report/Executive_Benchmark_Scorecard.xlsx)).
- **Clean & Full Claude Transcripts:** Both the clean verbatim Turns 1–4 transcript ([`transcript_turns_1_to_4.md`](04_raw_model_outputs/claude_opus_5_6_medium/transcript_turns_1_to_4.md)) and the complete terminal/tool log record ([`transcript_with_tool_logs.md`](04_raw_model_outputs/claude_opus_5_6_medium/transcript_with_tool_logs.md)) are included for full transparency (including the disclosed Turn 1 `apt-get` install of `poppler-utils`).

---

## Verify or Challenge This Audit

Anyone can clone this repository and deterministically reproduce all spreadsheet structural checks, formula counts, `11a–11d` split checks, print-scaling checks, and transcript word counts locally:

```bash
git clone https://github.com/cyberdarwan/indian-saas-legal-ai-audit.git
cd indian-saas-legal-ai-audit
pip install openpyxl
python3 scripts/verify_audit.py
```

Found a legal nuance, missed statutory angle, citation defect, or scoring dispute?
👉 **[Open a `[Peer Review]` Issue](../../issues/new?template=legal-peer-review.md)** — verified community corrections will be logged transparently below with credit.

### Community Corrections Log

| Date | Reviewer | Affected Model / File | Summary of Verified Correction | Issue / PR |
| :--- | :--- | :--- | :--- | :--- |
| *(None yet)* | — | — | *Open for peer review by licensed Indian advocates & practitioners* | — |
