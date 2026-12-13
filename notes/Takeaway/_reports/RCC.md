# RCC – Takeaway edition report

- Input: `notes/Concise/RCC_Practical_Notes.md` – 19177 words
- Output: `notes/Takeaway/RCC_Practical_Notes.md` – 15301 words (≈20% cut)
- Cases removed: 25 (section 26 "Case variants", Cases 1–25, including the specimens case)
- Lessons added: 79 bullets in new `## 26. Lessons from the cases` (History and examination; Differentials; Investigations and imaging; Decisions in localized disease; Venous thrombus and locally advanced disease; Bilateral and metastatic disease; AML and benign masses; Specimens)
- Topic-section anecdotes generalised: bariatric patient (7 years), "2-month history", PVR 314 ml, transplant RCC "2 years after", "at one institute", 78-year-old calvarial deposit, 3.7 cm RENAL 7p urine-leak patient, "one case 15–20 units", "13 cm" AML
- Model case sheet (section 25) kept; it already used word placeholders.

## Audit
- Token script (numbers + capitalised terms outside section 26 of input): 932 tokens, 4 missing – `3.7`, `314`, `78` (patient-specific values removed) and `Concise` (edition line replaced). All legitimate.
- Case-by-case lesson check (already present = P, added = A):
  - 1: cytology near PCS P; central necrosis not Bosniak IV P; accessory arteries P; positive margin P; RENAL/ureteric catheter tips P; necrosis mimicking complex cyst A.
  - 2: hyperechoic RCC vs AML P; 3D reconstruction P; HU −20 P; DTPA optional P; bariatric obesity P; hilar tumour counselling A; incidental-mass differential A.
  - 3: ADPKD age, BOO pop-up, parapelvic/mesenteric cyst, large cyst dull pain A; PVR/UDS A; endophytic → IOUS P; "small tumour" exam rule, "feeling consistency", individualised radical vs cT1a default A; non-surgical options P.
  - 4: thyroid mass/Cowden/metastasis to kidney A; positive-margin follow-up P.
  - 5: trauma history missed A; PSA, pus cells no RBC, cytology method, approach wording P.
  - 6: all P (DRE/varicocele, HbA1c, cystoscopy for cortical mass, AS/ablation/SBRT, x suffix, PCS correction).
  - 7: why CT for 2 cm mass A; zero ischaemia, single layer, oncocytoma IHC, WIT correction P.
  - 8: drug-history inconsistency A; contralateral incidental mass A; benign 20%, MRI subtype, focal margin surveillance P; high-complexity PN A.
  - 9: PUJO fluid-load pain A; organ-wise familial cancers A; cardiac assessment changes plan/hierarchy A; CT chest 25–30%, why not biopsy, plane, incision P.
  - 10: midline/retroaortic vein/subhepatic control A; IMA template A; lung met resection, adjuvant M1 NED, varicocele, XGP P.
  - 11: static US, proximal vein control P.
  - 12: wording "suspicion of upper tract malignancy"/Paris A; clamp order, dissection schools, neoadjuvant no role A; tachycardia admit, genetic testing criteria P.
  - 13: creatinine/contrast/hydration A; adrenal vein, outside Gerota A; differentials A; pancreatic-head symptoms A; PE, honesty P.
  - 14: whole-tract thinking, recheck BP, bilateral differentials, patient choice bilateral RN A; DTPA/MDT/transplant interval P.
  - 15: CN-first if patient insists, IO then deferred CN A; IMDC <1 year, bone with normal ALP P.
  - 16: bone-met differential, cord/hypercalcaemia symptoms A; IHC, multiple cores, bone care P.
  - 17: young + bulky nodes differential, testes, coeliac/SMA strategy, early relapse/NGS A; biopsy for lymphoma, N1 oncology P.
  - 18: resuscitate while examining, clot retention protocol, DTPA remaining-GFR, palliative nephrectomy logic, pyelonephritic adherent fat A; lung bases, background CKD, side clarification P.
  - 19: solitary late metastasis/long DFI, follow-up gaps, chest wall differential, check path report A; unresectable → IO P.
  - 20: contralateral-first rule, gap, DJ vs PCN, avoid RN with high creatinine, cystoscopy by symptoms A; summarise, repeat incomplete CT, DTPA trick, hyponatraemia, stone on CT P.
  - 21: don't proclaim thrombus, liposarcoma differential, large-AML NSS technique A; embolise then NSS, everolimus correction P.
  - 22: pregnancy plans weighing, fat-containing RCC rare, PET in AML A; microscopic fat/no calcification P.
  - 23: specimen description, UTUC/bladder recurrence figures with correction, nephroureterectomy-with-stone, SCC A.
  - 24: obstructive vs non-obstructive framing, "urolithiasis", age, US variability/≈15–20% stones, small AML painless, which CT, HU reporting, subcapsular haematoma, Bosniak only cystic, biopsy negative, always stage, radical after bleed, spill, blood-ready wording A.
  - 25: RBC morphology, OPD diagnosis, cyst report scrutiny, CT + cystoscopy, PN over deroofing, pT1a correction, ADPKD differential A; triad P.
- Result: PASS.
