# Verification of flagged lines (zero-loss check)

Method: each flagged original line was checked against the concise file by grepping for its key terms and reading the matching passages. Pure provenance/navigation lines ("Compiled from…", contents entries, case-sheet headings, table header rows) were judged present when the content they introduce is in the concise file.

## Batch 1: flagged.txt (166 lines)

| Chapter | Flagged | Already present | Restored |
|---|---|---|---|
| Adrenal | 13 | 13 | 0 |
| Andrology_Infertility_Varicocele | 6 | 6 | 0 |
| BPH_Retention | 7 | 7 | 0 |
| CA_Bladder | 4 | 4 | 0 |
| CA_Penis | 12 | 12 | 0 |
| CA_Prostate | 22 | 20 | 2 |
| CA_Testis | 2 | 2 | 0 |
| Exam_Approach | 1 | 1 | 0 |
| Fistula | 7 | 7 | 0 |
| GUTB | 5 | 5 | 0 |
| Instruments | 4 | 4 | 0 |
| Neurogenic_Bladder_Urodynamics | 3 | 3 | 0 |
| Nuclear_Medicine | 7 | 7 | 0 |
| PUJO | 9 | 9 | 0 |
| Paediatric_Urology | 9 | 8 | 1 |
| RCC | 9 | 9 | 0 |
| Stone | 9 | 9 | 0 |
| Stricture_PFUDD | 2 | 2 | 0 |
| Transplant_Diversion | 18 | 16 | 2 |
| Trauma | 7 | 7 | 0 |
| UTUC_Haematuria | 10 | 10 | 0 |
| **Total** | **166** | **161** | **5** |

### Restored points (batch 1)
- CA_Prostate (orig 1635): Case 21 – "no major cardiac event" added to the past history in the case-variants table row.
- CA_Prostate (orig 1471): Case 14 – case-specific HPI items "ask LUTS before retention, precipitants, TWOC attempts" added to the table row. The generic AUR history in section 1 already covered this; added so the case row is complete.
- Paediatric_Urology (orig 1225): Case 10 (prune belly) – local examination "no visible swelling or pulsation" added.
- Transplant_Diversion (orig 290): Case 2 (conduit perforation) – negatives "no haematuria, no previous obstruction episodes" added.
- Transplant_Diversion (orig 294): Case 2 – examination "disoriented; decreased air entry" added beside GCS 13/15 and the basal crepitations.

## Batch 2: terms_extra.txt (41 lines whose named term is absent)

All 41 were present with different wording (e.g. "histamine releasers – morphine, atracurium"; "Mitoses >5 per 50 HPF"; Optilume "coated with paclitaxel"; "HR-deficient (BRCA) cells"; "Moderate hypofractionation 60 Gy/20 or 70 Gy/28"; "prostatic artery embolisation"; "2–3 intermediate risk factors"; "4–6 months unfavourable intermediate"; "Defat the graft"; "P3L3 (three normal deliveries)"; Notebook AEIOU with correction; "Posture (standing) … intermittent kinking over a crossing vessel"; "Pyeloplasty indications: … split function <40%, fall >10%"; "angiotensin II efferent arteriolar constriction"; "Tracer outside the urinary tract increasing with time; SPECT-CT"; "denosumab or zoledronic acid"; "flat hand all over"; etc.).

| Chapter | Lines | Present | Restored |
|---|---|---|---|
| Adrenal | 2 | 2 | 0 |
| Andrology_Infertility_Varicocele | 1 | 1 | 0 |
| BPH_Retention | 2 | 2 | 0 |
| CA_Bladder | 3 | 3 | 0 |
| CA_Penis | 3 | 3 | 0 |
| CA_Prostate | 6 | 6 | 0 |
| Fistula | 1 | 1 | 0 |
| Instruments | 4 | 4 | 0 |
| Neurogenic_Bladder_Urodynamics | 2 | 2 | 0 |
| Nuclear_Medicine | 2 | 2 | 0 |
| PUJO | 2 | 2 | 0 |
| Paediatric_Urology | 3 | 3 | 0 |
| RCC | 3 | 3 | 0 |
| Stone | 2 | 2 | 0 |
| Stricture_PFUDD | 4 | 4 | 0 |
| Transplant_Diversion | 1 | 1 | 0 |
| **Total** | **41** | **41** | **0** |

Files edited (no commit): Concise/CA_Prostate_Practical_Notes.md, Concise/Paediatric_Urology_Practical_Notes.md, Concise/Transplant_Diversion_Practical_Notes.md. No existing content deleted; originals untouched.
