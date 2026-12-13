# BPH_Retention – takeaway report

- **Words:** 13,858 → 12,705 (8% cut). Most of the chapter was already general topic content; the cut is the case-variants table plus patient anecdotes inside topic sections.
- **Cases removed:** 20 (the whole "Case variants" table, section 21 of the concise file). The model case sheet (section 20) is kept as a generic template: the patient's values were replaced with word placeholders.
- **Lessons added:** 20 bullets in the new `## 21. Lessons from the cases`. Topic sections were also edited to turn anecdotes into general rules (e.g. "82-year-old with UTI" became "very elderly man with UTI"; "PSAD 0.12 at 77 + benign MRI" became "PSAD < 0.15, clinically benign gland, benign MRI: no biopsy"; the green-light-laser and late-embolisation anecdotes became general rules).

## Case → lesson check
| Removed case | Where its lessons are now |
|---|---|
| Long case aged 55 wanting ejaculation | §11 ejaculation-preserving options (already there) |
| Scenario 2 (191 g, refractory) | §11 size table (> 180–200 g); Lessons: exclude carcinoma, stone or diverticulum and record drug compliance before choosing the operation |
| Scenario 3 (UTI + PSA, PI-RADS 3 → chronic prostatitis; voided 114 mL) | §6 infection/PSA, §5 uroflow ≥ 150 mL; Lessons: ask about prostatitis symptoms, biopsy may show chronic prostatitis |
| Scenario 4 (acontractile detrusor; TURP + SPC) | §9; Lessons: ask about overflow and enuresis; read UDS as neurogenic vesicourethral dysfunction; the TURP + SPC strategy |
| Scenario 5 (3 cm stone, haematuria) | §5 uroflow not indicated with a stone, §17 table; Lessons: symptom pattern and differentials |
| 82 M UTI + 4 cm stone | §5 PSA/uroflow, §17; Lessons: catheter debate, wait ≈ 2 weeks, PCCL+TURP vs TURP + open cystolithotomy, not Freyer's for a small gland |
| 77 M regrowth after TURP | §5 USG "prostatitis", §6 (no biopsy, alpha-blocker only), §11 recurrent-gland row; Lessons: differentials of recurrent LUTS after TURP |
| 66 M median lobe, failed medical therapy | §16 MIST; Lessons: two-stage TURP vs AEEP wording, water vapour/Aquablation |
| 66 M 97 g + small stones | §17 table, §14 Millin small stone, §5 spike (already there) |
| 60 M "mass" = median lobe, diverticular stone, past TB | §5 VUJ-stone caution, §14 diverticulum; Lessons: smooth enhancing "mass" = median lobe; differential order; extra investigations; check PSAD arithmetic; stage RIRS/SWL |
| 78 M diabetic abscess | §18; Lessons: sepsis examination; micro-abscesses can coalesce → AUR → deroofing |
| 68 M hernias | §19; Lessons: TURP + hernia repair can be combined |
| 58 M staghorn | §19; Lessons: orifice not found → TURP first, then PCNL |
| 72 M reactionary bleed | §13; Lessons: recognising a reactionary arterial bleed |
| Second ward-round patient | Same as above (no new lesson) |
| 67 M 3 failed TWOCs, dutasteride, PI-RADS 4 | §6 (PSA × 2, MRI not needed, PI-RADS 4 → biopsy), §16 (large gland: Aquablation/PAE); Lessons: PI-RADS 4 biopsy may be chronic prostatitis; clot retention after catheter removal |
| 74 M nodule, rising PSA | §6 (nodule + PI-RADS 3 → biopsy; > 80% rise → mpMRI); Lessons: differentials of a nodule |
| 77 M 3 cm stone, diabetic | §17 rules, §2 diabetic cystopathy, §5 PSA indicated (already there) |
| 57 M young diabetic | §10 diplomatic answer, §16 MIST; Lessons: don't send a KOH mount for every diabetic |
| Female stricture-class uroflow | §5 (normal Qmax, abnormal curve; already there) |

## Audit
Script `/tmp/claude-0/s/080835290156/scratchpad/takeaway_work/g6/audit.py`: every number and capitalised word from outside sections 20–21 was checked against the output. **13 misses, all legitimate:** patient-specific values or anecdotes (0.12, 114, 156, 16.5, 366, 55, 57, 6.4, 7.24, 77, 82; "VIU" from one class case) and "Concise" from the old line 3.
