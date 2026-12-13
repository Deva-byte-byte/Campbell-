# Nuclear Medicine – clean edition report

- Words: 5,276 → 5,152.
- Method: line-level rewrite (`clean_work/g5/edits_nm.py`, applied with `apply.py`); 31 lines rewritten, others unchanged.
- Leftover-meta count (audit regex): **0**.

## Corrections applied (wrong → right)
1. CT KUB/CTU "20 mSv" → ≈3–5 mSv non-contrast CT KUB; 10–20+ mSv triple-phase CTU.
2. DMSA dose "0.08 mSv" → ≈0.7–1 mSv.
3. "Never DTPA below 2 years" → avoid DTPA in the first year and in poor function; EANM prefers MAG3 at any age.
4. "DMSA is filtered and secreted" → binds PCT cells from peritubular blood; ≈10–20% excreted.
5. "MAG3 T½ 6 hours" → 6 h is Tc-99m physical half-life; renal drainage T½ normally < 10 min.
6. F+10 as routine → F0 is the current standard (F+10 acceptable; F-15 for gross dilatation/equivocal).
7. "Supernormal function = impending obstruction requiring intervention" → not a criterion; usually artefact.
8. "Captopril is banned, use enalaprilat" → oral captopril remains standard; enalaprilat an alternative.
9. Captopril renography sensitivity 51% / specificity 96% → ≈85–90% / ≈90–95% in selected patients with normal function, lower with renal impairment, bilateral RAS, obstruction.
10. "Acute rejection in 24–48 h, ATN up to day 7" → hyperacute minutes–hours, accelerated 2–5 days, acute cellular after the first week to 3 months; ATN from day 1, improves over 1–3 weeks.

## Conflicts resolved
- Creatinine cut-off for EC/MAG3 instead of DTPA: ">3" vs ">2–3 mg/dL" → > 2–3 mg/dL.
- Tmax "< 5 min" vs "3–5 min" → normally < 5 min (typically 3–5 min).
- NORA thresholds (two sets) → kept both as protocol/time-point dependent examples, without attribution (genuinely protocol-dependent).

## Values removed as wrong
- "0.08" mSv, "24–48 hours", "51%", "96%", "2 years" DTPA rule, "20 mSv" for CT KUB.
