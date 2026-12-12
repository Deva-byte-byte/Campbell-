# 1. Uro-oncology

## Ch 1 — Understanding Oncology Terminology and Statistics (book pp. 3–11)

- **Survival (time-to-event) analysis:** time from entry → event (classically treatment → death).
- **OS:** treatment → death from any cause; **PFS/MFS:** → progression/metastasis; **CSS/DSS:** only deaths from that cancer count; **BCR-free survival:** → biochemical recurrence.
- **Censored:** patients whose event times are not known.
- **Right censoring — 3 types:** event after study end; lost to follow-up; cannot have event (e.g. perioperative death).
- **Left censoring example:** RT → BCR → then entered study for RP.
- **Interval censoring example:** lost for 30 months, event occurred in gap.
- **KM estimate:** uses both censored and uncensored data; plot = survival probability vs time; **step function**.
- **Number at risk** (below X-axis) = treated, no event yet, not lost to follow-up.
- **Log-rank example:** RT vs RP p = 0.79 → accept null → no difference.
- **Hazard rate:** conditional probability of failure in next instant ÷ length of instant (rate per unit time).
- **HR = 1** → no difference; **HR >1** → experimental worse.
- **Median survival:** KM point where survival probability = 50%; absolute, unadjusted; not used for trial design.
- **Time-point estimate:** 1-, 5-, 10-y survival; absolute, unadjusted.
- **Only HR** is used for superiority/inferiority trial design (uses whole KM curve); HR can be adjusted or unadjusted.
- **Hypothetical dataset:** HR RT vs RP 1.01 (95% CI 0.5–2.1), p = 0.80; median 79 vs 74 mo; 5-y 68 vs 58%; 10-y 50 vs 33% **[⚠ Book: order RT vs RP as printed]**.
- **Cox model > logistic regression** for survival (logistic ignores time and censoring); hazards always non-negative; gives HR + CI.
- **Unadjusted HR** = univariate Cox (treatment arm only); adjusted adds age, stage, PS.
- **Primary outcome:** stated in protocol, power calculation based on it; **secondary:** not powered; **exploratory:** pre-specified in statistical analysis plan, hypothesis-generating.
- **Subgroup analysis:** pre-specified vs post-hoc (exploratory); small subgroups → false-negative error.
- **Interim analysis:** planned (e.g. after 1 y enrolment, 2/3 of samples, 6 mo follow-up) → stop for efficacy or futility.
- **Non-inferiority:** critical region on right side; NI + superiority testable in one trial without penalty; adding NI hypothesis post hoc problematic; margin independent of sample size/power.
- **RR:** needs prospective study; example 12-y BCR RT 4% vs RP 0.5% → RR 8.
- **OR (cross-product ratio, "ratio of ratios"):** odds = events ÷ non-events; used in case–control studies.
- **ARR = attributable risk;** example 15% vs 30% → RR 0.5, RRR 50%, ARR 15%.
- **ITT** minimises crossover bias; without it findings overestimated.
- **NNT example:** RT 8 vs RP 12.
- **Sensitivity = TPR** = TP/(TP+FN); complement = miss rate. **Specificity = TNR** = TN/(TN+FP).
- **PPV = precision** = TP/(TP+FP); adjusted PPV = (Sn × Prev)/[Sn × Prev + (1 − Sp)(1 − Prev)].
- **NPV** = TN/(TN+FN); complement = false omission rate (FOR).
- **Accuracy (diagnostic effectiveness)** = (TP+TN)/all = Sn × Prev + Sp × (1 − Prev); ↑ as prevalence ↓ **[⚠ Book: as printed; only true when Sp > Sn]**.
- **Forest plot:** box = point estimate, box size = weight, whiskers = 95% CI; line of no effect at 1 (binary) or 0 (continuous); **I²** = heterogeneity.
- **Waterfall plot** (cascade/spectrogram): ordered best % change in tumour size per patient; positive = growth, negative = shrinkage.
- **Spider plot** (radar/star chart): spokes from centre; length = magnitude, angle = category.
- **Swimmer plot** (swim-lane/timeline): one lane per subject; time to response, duration of response.
- **Funnel plot:** X = effect size, Y = precision (SE/inverse sample size); no bias → symmetric funnel (large studies at top).

## Ch 17 — Adrenal Tumors (book pp. 187–195)

- **Adrenal tumours:** ≈2% of people >50 y; ≈1 in 4,000 malignant.
- **Hereditary list (full):** VHL, tuberous sclerosis, MEN, SDH deficiency, NF **[⚠ Book: printed type II; should be NF type 1]**, familial paraganglioma → screen family.
- **Cushing's history extras:** severe HTN, diabetes, depression, sleep disturbance, menstrual irregularity/virilisation, pathological fractures; exam: supraclavicular fat, thin skin, acne, ecchymoses, hirsutism.
- **Conn's:** muscle wasting; exam HTN + fluid retention.
- **Pheo:** anxiety attacks; family history VHL, MEN II, NF, paraganglioma syndrome; exam tachycardia, arrhythmias, CHF.
- **ACC:** vague abdominal discomfort; aldosteronism; exam weight loss, hirsutism, gynaecomastia.
- **Metastasis clues:** smoking, fevers, weight loss; lung/breast/renal mass, melanoma-like skin lesion, lymphadenopathy.
- **Syndromic skin signs:** fibromas, hypopigmented macules, angiomas.
- **Myelolipoma/cyst:** no functional work-up needed.
- **Screening tests (Table 17.4):** Cushing's 1 mg overnight DST; Conn's aldosterone:renin; pheo 24-h urine fractionated or plasma free metanephrines; ACC androstenedione, testosterone, DHEA-S, 17β-oestradiol.
- **Plasma vs urine metanephrines:** ESE — no superiority; **Eisenhofer** — plasma free metanephrines higher diagnostic performance.
- **Raised DHEAS/testosterone in ACC** → greater disease burden.
- **ACC on CT:** low washout.
- **¹⁸F-FDG PET:** excellent sensitivity for most pheos; malignancy/mets. **MIBG false −:** small tumours, necrosis/haemorrhage. **⁶⁸Ga-DOTANOC:** better signal-to-noise than FDG.
- **Case:** metanephrines >3× normal + MIBG uptake → pheo.
- **Pheo:** <0.5% of all HTN.
- **Lap vs open pheo:** traditionally open if >4 cm; transperitoneal ≈ retroperitoneal outcomes.
- **Right adrenalectomy:** early vein ligation useful but not essential (accessory veins).
- **Cortical-sparing for bilateral pheo:** achieved in 73%.
- **Malignant pheo:** high Ki-67 suggestive not diagnostic; mets usually metachronous, years later.
- **ARR cut-off 20 → sensitivity >90%.**
- **MACS:** does not progress to overt Cushing's; linked to T2DM, HTN, CV events, vertebral fracture, mortality; adrenalectomy → ≈25% improvement in diabetes control.

## Ch 18 — Urethral Cancers (book pp. 196–203)

- **Ask about:** deviated/splayed stream, mass on penile under-surface; bleeding also from stones/inflammation.
- **Presentation:** visible haematuria/bloody discharge up to 62%; extra-urethral mass 52%, BOO 48%, pelvic pain 33%, urethrocutaneous fistula 10%, abscess 5%, dyspareunia.
- **Male risk factors (full):** strictures, CIC/urethroplasty irritation, EBRT, **radioactive seed implantation**, chronic urethritis after STD (condylomata, HPV 16), lichen sclerosus.
- **Female:** recurrent UTI/urethral dilatations, RT, diverticula.
- **Cytology Sn by histology:** men — UC 80%, SCC 50%; women — SCC 77%, UC 50%.
- **CT staging accuracy:** 72.9% / 70.6% **[⚠ Book: sentence garbled; metric not stated]**. **¹⁸F-FDG PET/MRI** for metastatic disease.
- **Male lymphatics:** anterior → superficial + deep inguinal → pelvic.
- **Histology %:** UC 54–65%, SCC 16–22%, adenocarcinoma 10–16%; unconventional UC subtypes very rare, dismal.
- **Grading:** urothelial — PUNLMP, low, high (WHO/ISUP); non-urothelial — GX, G1–G3.
- **TNM T1:** subepithelial connective tissue; **T4 prostatic:** extraprostatic bladder wall, rectal wall.
- **N1 sites:** inguinal, perivesical, obturator, internal/external iliac, presacral.
- **Stages:** 0is Tis; 0a Ta; I T1; II T2 (all N0 M0). **[⚠ Book: stage III T3 printed "B0" = N0]**
- **EAU footnotes:** complete circumferential assessment before penile-preserving/urethra-sparing/partial surgery; local recurrence → salvage surgery/RT.
- **Distal tumours** → significantly better survival than proximal.
- **International collaboration (≥cT3/cN+, n = 26) 3-y OS:** NAC 100% (n = 5), neoadjuvant CRT 100% (n = 3), surgery only 50% (n = 10), surgery + adjuvant chemo 20% (n = 8) (P = 0.016).
- **Proximal location** (prostatic > bulbar > pendulous) → worse 3-y RFS/OS.
- **Locally advanced:** NAC ↓ all-cause mortality; adjuvant chemo no OS benefit; surgery + RT > surgery alone for OS.
- **Prostatic UC TUR + BCG:** DFS 80–100% vs 63–89%; PFS 90–100% vs 75–94%.
- **Female radical urethrectomy:** remove periurethral tissue from bulbocavernosus + cylinder to pubic symphysis and bladder neck.
- **Small exophytic cT2N0 female near meatus:** excision or RT ± chemo.
- **RT outcomes:** dose range 40–106 Gy; 5-y local control 64%; 7-y CSS 49%; 95% of local failures within 2 y.
- **Extent of urethral involvement** = only independent predictor of local control (RT type not).
- **CRT for SCC:** 5-y OS 52%, DSS 68.4%, DFS 43.2%. Severe toxicity 30%.
- **Prognosis:** CSS 68% (5 y), 60% (10 y); women higher stage + 5-y CSM.
- **Adverse factors:** age >65, black race, stage/grade, nodes, mets, size, proximal site, non-urothelial histology, concomitant bladder cancer, surgery type, recurrence site.
- **Salvage for solitary urethral recurrence** → survival ≈ never-recurred.
- **Post-RC urethral recurrence:** range 1.3–13.7%; women — bladder neck involvement, positive margin; usual site = proximal urethral stump.
- **Asymptomatic (surveillance-detected) recurrence** → survival advantage in men.
- **Selective urethrectomy:** early, high-grade, multiple, proximal → radical; late, low-grade, single, distal → conservative.
- **Urethrectomy timing:** prophylactic (simultaneous/interval) or for recurrence.

## Ch 19 — Pain Management, Palliation and Best Supportive Care (book pp. 204–212)

- **NRS:** 11-point; 5 = moderate. **BPI:** self-report; level + impact + response; time-consuming.
- **Pain causes:** cancer-related, treatment-related (surgery, chemo, RT, biopsy), non-cancer (PIVD, arthritis).
- **Chemo pain:** CIPN, mucositis, headache, myalgia, bone pain, injection-site pain.
- **ICIs:** ipilimumab (CTLA-4); pembrolizumab, nivolumab (PD-1); avelumab, atezolizumab, durvalumab (PD-L1) → irAEs; neuropathy, arthralgia, tenosynovitis, inflammatory arthritis.
- **Radiation pain syndromes:** acute/chronic dermatitis, neuropathy, fibrosis, enteritis, proctitis, myopathy (rare), osteoporosis, arthropathy, fibromyalgia.
- **CPSP incidence:** 3–85% by procedure; up to 25% severe.
- **Poorly controlled acute pain:** delayed healing, atelectasis/pneumonia, MI/stroke, ileus, immunosuppression, chronic pain.
- **Multimodal adjuvants:** local anaesthetics, antidepressants, anticonvulsants, **magnesium**, paracetamol.
- **WHO ladder:** 1986, 3 steps; step 4 = refractory (MIPSI, spinal medications).
- **"Total pain":** physical, emotional, social, spiritual.
- **Morphine forms:** oral, SC, IV; withdrawal = anxiety, restlessness, sweating, insomnia.
- **Diclofenac patch:** 100/200 mg. Patch problems: not all can be cut; skin irritation; adherence (sweating, friction).
- **MIPSI** = minimally invasive pain and spine interventions (nerve blocks, endoscopic spinal decompression, SCS, neuraxial).
- **Urological blocks:** ganglion impar, hypogastric plexus, caudal epidural steroid; pulsed RF; neuroablation (chemical, thermal, cryo); RFA of nerves for RCC bone mets.
- **Radiopharmaceuticals (PCa bone pain):** Ra-223, ¹⁷⁷Lu-PSMA-617, ²²⁵Ac-PSMA-617, ²²⁷Th-PSMA-617, ¹³¹I-MIP-1095, ⁶⁴Cu-PSMA.
- **Palliative care (NCCN definition):** alleviate distressing symptoms with psychosocial + spiritual care.
- **Early palliative integration:** ↑ QoL and survival, ↓ futile EOL chemo; home-based → ↓ ICU admissions, LOS.
- **Specialist palliative consult — 10 indications:** unmanaged symptoms, distress, comorbidity, complex psychosocial needs, poor prognostic awareness, life-limiting disease, advanced cancer ≥stage 3, decision concerns, request, request for hastened death.
- **Life-expectancy groups:** years–months; months–weeks; weeks–days (dying); final hours = "imminently dying".
- **Additional poor-prognosis markers:** malignant effusions, need for palliative stenting, serious comorbidity.
- **Common EOL symptoms:** pain, dyspnoea, anorexia/cachexia, N/V, constipation, diarrhoea, obstruction, fatigue, delirium, distress.
- **"Peaceful death":** freedom from pain, spiritual peace, being with family; **bereavement care** by hospice/mental health professional.

## Ch 20 — Application of Radiation Therapy in Uro-Oncology (book pp. 213–220)

- **Radiation types:** electromagnetic (photons — gamma/X-rays; most used) and charged particles (electrons, protons).
- **Gamma rays** from radioactive sources (Co-60); X-rays from linac; **therapeutic MV vs CT kV**.
- **Linac** = sophisticated cathode ray tube; beam modifiers — wedges, compensators, multi-leaf collimators.
- **DNA damage:** direct = strand breaks; indirect = water → reactive oxygen species. **Therapeutic ratio** = greater cancer kill vs normal tissue repair.
- **Hyperfractionation:** rarely used (logistics). **Moderate hypo:** where normal tissue more radiosensitive than tumour (prostate, breast).
- **VMAT** = IMRT with continuous gantry rotation. **Brachytherapy:** inverse square law → rapid fall-off.
- **N+ prostate:** higher evidence for RT than RP.
- **Moderate hypo range:** 60–68 Gy in 20–25 fr.
- **ADT before RT** to shrink bulky disease and settle urinary symptoms.
- **POP-RT:** modern RT late ≥G3 toxicity ≈5%.
- **CAPRA-S** = Gleason, ECE, margins, pre-op PSA, SV involvement, LN invasion.
- **SPPORT = RTOG 0534.**
- **Metastatic low volume (as printed):** any number of nodal mets **[⚠ Book: CHAARTED low volume = <4 bone mets, any site, no visceral]**. Oligomet SBRT schedules = **ESTRO-ACROP**.
- **SPARE:** closed early, slow accrual, 24% crossover surgery → RT.
- **TMT vs RC meta-analysis:** ≈10,000 pts, 8 studies; HR 1.02 (0.73–1.42), P = 0.905.
- **Bladder volume:** include prostate if bladder-base tumour/gross prostatic involvement; nodes 55 Gy/32 with bladder 64 Gy, 44 Gy/20 with bladder 55 Gy.
- **Adjuvant post-RC RT:** abandoned for bowel toxicity; IMRT ≥G3 now 5–7%; relapse in cystectomy bed and **common iliac region (outside template)**.
- **Adjuvant RT trials:** BART (India, NCT02951325), GETUG-AFU 30 (France, NCT03333356), NCI Cairo.
- **SAKK 01/10:** 1 carboplatin vs 3 BEP comparator.
- **Testis IIC–III:** PET-CT CR at 8–10 wk → no further therapy; irradiate **>3 cm residual with SUVmax >3**.
- **Testis RT second malignancy:** modern 1%, RR 1.8 (older RT ≈18% at 25 y).
- **Penile brachy:** also recurrence limited to distal shaft; vs penectomy OS 79 vs 78%; >3/4 penile preservation; late necrosis 0–26%, urethral stenosis 1–45%.
- **Penile pN3:** adjuvant chemo → CRT → 2-y DFS and OS 93%; dose >50 Gy halves in-field recurrence; extended field = involved basin + one pelvic echelon; IMRT ↓ skin toxicity/lymphoedema.
- **Renal SBRT:** also operable at risk of post-op dialysis; local control 95% at 5 y.
- **ACC adjuvant RT:** ↑ RFS; 45–50 Gy/25 over 5 weeks.

# 2. Pediatric Urology

## Ch 1 — Antenatal Hydronephrosis in the Second Trimester: Evaluation and Counselling (book pp. 223–231)

- **ANH:** 2nd commonest antenatal anomaly **after cardiac**; 1–5% of antenatal scans; most detected in 2nd trimester.
- **APD:** maximal width of intrarenal pelvis, transverse plane.
- **Megacystis causes:** PUV, urethral atresia, prune belly/triad syndrome.
- **AFI** = sum of depths of 4 pockets; normal 8–18 cm = 500–1500 ml; oligo <500 ml; poly >1500 ml.
- **Embryology:** ureteric bud meets metanephric mesenchyme by 28 days; ascent 6–9 wk; kidney visible on scan by 12 wk; architecture by 20 wk; **nephrogenesis complete 34 wk** → ≈1 million nephrons/kidney.
- **Urine production starts 10 wk, seen on USG 14 wk** (Urology notes: ≈12 wk); tubular maturation from 14 wk.
- **Fetal urine composition** regulated by placenta; kidney's main job = fluid excretion.
- **Fetal urine output:** 5 ml/h at 20 wk → 50 ml/h at 40 wk.
- **Lung development:** amniotic fluid → mechanical alveolar expansion + renal-derived growth factors.
- **Potter's syndrome features:** flat nose, retrognathic chin, low-set ears, small thorax/hands, bow legs, talipes equinovarus.
- **Aetiology (Table 1.2):** physiological 50–70%, PUJO 10–30%, VUR 10–40%, megaureter 5–15%, MCDK 2–5%, PUV 1–5%; rare — ureterocele, duplex, ectopic ureter, prune belly, urethral atresia.
- **Bilateral DDx extras:** prolapsed ureterocele with outlet obstruction; bilateral unilateral pathology.
- **SFU + APD (book Table 1.4):** grade 1 <7 mm, 2 7–10 mm, 3 >10 mm (normal parenchyma), 4 thin parenchyma **[⚠ Book: column headed "Ureter" but values are pelvic APD]** (Urology notes: APD not part of SFU).
- **Onen grading:** 1 pelvis; 2 pelvis + calyces; 3 + thin medulla, CMD maintained (thickness 2nd trim 2–5 mm, 3rd 2.5–6 mm, postnatal 3–7 mm); 4 thin cortex, CMD lost (<2 / <2.5 / <3 mm).
- **UTD:** any one feature places in higher category; ureteral dilatation = >4 mm.
- **Resolution at 3 y (full):** SFU 1 98%; SFU 2 87% (UTD P1 90%); SFU 3 76% (P2 81%); SFU 4 57% (P3 71%).
- **SFU 3/4:** 5% renal impairment over median 6.4 y; predictors creatinine, parenchymal thickness, recurrent UTI, APD, ureteric dilatation.
- **APD <7 mm** + normal everything → no renal deterioration.
- **Vesicocentesis:** complete aspiration at 24–48 h intervals, ≥3 over 5–7 days. 1st sample = old bladder urine; 2nd = upper tract urine; 3rd = currently produced urine.
- **Poor fetal function** → poor reabsorption → urine stays hypertonic.
- **Poor prognosis cut-offs:** Na >100, Cl >90, osmolality >200, Ca >8 mg/dl, protein >40 mg/dl, β2-MG >10 mg/L. (PS good: Na <100, Ca <8, osm <200, β2-MG <4–6.) **[⚠ Book: β2-MG printed "mg/dl" — should be mg/L]**
- **Amnioinfusion fluid:** warmed 5% dextrose with Ringer's lactate (PS: 500–800 ml warm saline weekly after shunt).
- **PS intervention window:** 20–32 wk. Prenatal sex determination illegal in India.
- **Ruano I:** normal AFI, favourable ×3; **II:** oligo, severe bilateral dilatation, favourable; **III:** echogenic cystic dysplastic, unfavourable; **IV:** anhydramnios + anuria. **[⚠ Book: text says intervention limited to stages I–II, but table gives stage I weekly USG only and stage III VAS ± amnioinfusion]**
- **VAS:** maternal LA + IV morphine/diazepam; shunts — **Harrison's, Rodeck, Rocket of London**.
- **Fetal cystoscopy:** suprapubic access, Nd:YAG.
- **Retrospective study:** ablation → better 6-mo survival + renal function; VAS → survival only. **[⚠ Book: summary claims both improved renal function — contradicts text]**
- **PLUTO (Morris):** 16 VAS arm (13 VAS) vs 15 conservative; 28-d survival 8 vs 4; ITT RR 1.88 (p = 0.27), per-protocol RR 3.2 (p = 0.03); only 2 VAS survived to 2 y with normal renal function; pregnancy loss 27%; poor recruitment.
- **MOMS (Adzick):** 91 vs 92 randomised; death/CSF shunt 68 vs 98% (RR 0.7, p <0.001); uterine dehiscence 13 vs 6%, abruption 6 vs 0%, pulmonary oedema 6 vs 0%, preterm 46 vs 5%; perinatal death 3 vs 2%.
- **Complications:** early series up to 44%, perinatal death up to 33%; abortion 1–2%; bladder/bowel herniation through puncture; umbilical strangulation; fetal cystoscopy → urethrocutaneous/rectourethral fistula.
- **Relieving LUTO:** survival odds ↑ 2.5×; good renal function first 2 y ↑ 2×. VAS vs ablation — no clear advantage.
- **Neonatal creatinine:** higher if premature and in males; falls faster in term.
- **Renal scan limited early** (immature nephrons, low GFR, poor diuretic response).
- **MRI:** cloaca, exstrophy, urogenital sinus.
- **CAP evidence:** systematic reviews inconclusive; high-grade HN UTI risk ↑ up to 76%; ureter >7 mm up to 4.5×; uncircumcised up to 88% ↑.
- **Unilateral algorithm:** postnatal USG **[⚠ Book: Fig 1.4 says 4–6 wk; text/Table 1.10 say after 48 h]**.
- **UTD A2/3 others:** consult urology + nephrology; outlet obstruction → urgent USG.
- **Scenario 1 (bilateral, AFI 6):** extra USG at 32 wk.

## Ch 2 — Posterior Urethral Valve in Neonate (book pp. 232–240)

- **Classification:** Hugh Hampton Young.
- **Type I:** ridge from veru → two fork-like processes near bulbomembranous junction; fused anteriorly, open channel posteriorly.
- **Type III:** circumferential diaphragm with small central opening, unrelated to veru, any level.
- **Dewan:** I and III same lesion; look distinct after central defect ruptures (antenatally or instrumentation).
- **Incidence:** 1:5000 live male births (PS 1:8000); 50% ESRD within 10 y **[⚠ Book: later gives lifetime ESRD 20–50%]**.
- **Falling incidence** with prenatal diagnosis; 46% of fetuses with valves terminated (one report).
- **Oligohydramnios definition:** maximum vertical pocket <2.0 cm **[⚠ Book: printed "2.0 cm" without "<"]**.
- **Poor prognosis extras:** urinary ascites, urinoma, ↑ echogenicity, cortical cysts, dyselectrolytaemia, diagnosis by 2nd trimester.
- **High prostatic urethral pressure** → reflux into ejaculatory ducts.
- **Pop-off:** also patent urachus (umbilical discharge).
- **CHOP study:** 43% presented after 6 months (Urology notes: ≈60% of late presenters had normal antenatal scan).
- **LUTO population study:** PUV 63% (2.1/10,000); urethral atresia 9.9% (0.33); urethral stenosis 7% (0.23); prune belly 2.5% (0.08); other 17.6% (0.59).
- **Early creatinine misleading:** maternal/placental clearance.
- **Post-obstructive diuresis:** can't concentrate, can't reabsorb Na/K.
- **Pyelostomy/ureterostomy indication:** gross dilatation with echogenic material (VUJ stasis).
- **Neonatal MCU:** plain film KUB + LS spine AP/lateral; 2% lignocaine; urine C/S; 1:1 contrast shows ureterocele on filling; right + left oblique at full bladder; withdraw while injecting saline; drip saline on genitals/feet to trigger voiding.
- **DTPA/MAG3** → differential function; **DMSA** → scars + split function (proximal tubule retention).
- **Ablation:** 8/9 Fr cystoscope has 5 Fr working channel; alternatives hook ± ball tip, angled electrode.
- **Holmium/thulium fibre laser:** ↓ stricture, shorter catheterisation, fewer irritative symptoms.
- **Vesicostomy:** ↓ compliance/capacity concern not confirmed; vesicostomy + ablation no benefit in CKD stage 3.
- **Adequate ablation signs:** valves not seen, ↓ bladder pressure, improved dilatation, ↓ VUR volume.
- **Supravesical diversion options:** high-loop, ring, end ureterostomy, pyelostomy; "most common = low-loop" **[⚠ Book: unclear — lists high-loop then names low-loop as most common]** (PS: high loop or **Sober** preferred).
- **Diversion** may delay RRT (infant dialysis high mortality; transplant harder in small children).
- **VUR:** half unilateral, half bilateral; resolution 25–40% (Urology notes ≈1/3; PS ≈50%); trabeculation improves.
- **Cotrimoxazole** avoided <4 mo, preferably to 1 y (kernicterus) **[⚠ Book: standard contraindication <2 months (6 weeks)]**.
- **Follow-up as indicated:** uroflow, pressure-flow, VCUG, DTPA.
- **Extra UDS indications:** natural-history research; detrusor-sphincter discoordination.
- **Late presentation + uneventful infancy** → better outcome.
- **PS cut-off:** nadir >0.8 at 1 y (**Warshaw**); nadir >1 + severe bladder dysfunction → RRT risk.
- **Initial USG prognosis:** total renal parenchymal area + CMD/echogenicity.
- **BNI:** debated; some data → better UDS + VUR resolution.
- **Oxybutynin:** most studied, approved in children; older up to 5 mg TDS; infants capacity 47.7% → 216% of expected.
- **Augmentation** may not alter CKD course with dysplasia.
- **Transplant:** comparable graft survival; one study higher 10-y creatinine, more ureteric obstruction (NS).

## Ch 3 — Valve Bladder Syndrome (book pp. 241–247)

- **Case:** USG keyhole sign, pseudo-diverticula, PVR 35 cc; UDS immediate Pdet 20 cmH₂O at start of filling; MCC indeterminate.
- **PUV = commonest male infant BOO (93%);** 2.6/10,000 **[⚠ Book: Ch 2 gives 63% of LUTO, 2.1/10,000]**; antenatal detection ≈35%.
- **PAR:** max posterior ÷ anterior urethral diameter on oblique film (PS normal 2.5–3, PUV 4–14).
- **Paediatric UDS:** videos/TV, mild sedation; abdominal tightening = desire; crying ↑ Pabd.
- **Good prognosis:** large bladder diverticulum (pop-off); nadir <0.8 (PS).
- **Mitchell 1982:** 11 patients, worsening HUN + renal function without residual obstruction.
- **Ureteric wall collagen** → ↓ peristalsis; pelvis–bladder pressure equalises.
- **Phases:** hypertrophy (hypertrophy + hyperplasia + ECM → focal hypoxia) → compensation (angiogenesis) → decompensation.
- **Fusco:** myogenic failure from cyclical ischaemia–reperfusion + urothelial dysfunction, neuronal/smooth muscle degeneration, ECM.
- **VBS risk:** PUV severity, timing, initial interventions; antenatal diagnosis → more VBS.
- **Collagen:** type I "good" ↑ with gestation; obstruction → type III "bad" in detrusor.
- **Anticholinergics** may ↓ myogenic failure (act in hypertrophy phase).
- **Nocturnal drainage indication:** HUN not responding to behavioural measures, worsening renal function, recurrent UTI.
- **BNI with ablation:** risk incontinence, dry ejaculation.
- **Experimental:** mesenchymal stem cells; sodium tanshinone IIA sulfonate (Salvia miltiorrhiza, rats); 17-DMAG (HIF inhibitor, mice); oxybutynin + tadalafil; losartan (AT1 antagonist, mouse).

## Ch 4 — Ectopic Ureter (book pp. 248–252)

- **Case DMSA:** L kidney 31%; urethroscopy orifice ≈1 cm distal to bladder neck.
- **Male sites:** posterior urethra 57%, seminal vesicle ≈33%, ejaculatory duct + vas 10%.
- **Female sites:** urethra/vestibule 69%, vagina ≈25%, Gartner's duct, uterus, rectum (very rare).
- **Embryology:** ureter not incorporated into bladder → carried caudally with mesonephric duct → caudal urogenital sinus (prostatic urethra in male, vagina in female).
- **Autopsy incidence ≈1 in 2000;** females 2–3×.
- **Overall 70–80%** with complete duplication; upper-moiety ureter ectopic (Weigert–Meyer).
- **Girls:** incontinence confirmable only after toilet training; pain → infection or epididymitis.
- **IVU signs:** drooping lily, missing calyx, lateralised lower ureter; now rarely used.
- **MRI:** needs sedation; complex anatomy only.
- **DMSA:** no defined normal moiety function; useful for "no" vs "some" function.
- **Orifice location** matters less in obstructed than refluxing system; pyridium utility ∝ moiety function.
- **Observation** reported for asymptomatic; no role for fetal intervention.
- **Definitive questions (5):** single vs duplex; obstructed vs refluxing; ipsilateral ureter affected; contralateral function; moiety function **[⚠ Book: last printed as separate Q6]**.
- **Single system function cut-off 10–15%** has little meaning unless contralateral impaired (Urology notes: >10% → reimplant).
- **Upper-pole nephrectomy** risks lower-moiety ureter vascularity.

## Ch 5 — Ureterocele (book pp. 253–258)

- **Case:** large caeco-ureterocele at bladder neck, orifice at summit; DMSA overestimated by background activity.
- **Incidence:** ≈1 in 4000 children; Caucasians; slight left predominance; **bilateral 10%**.
- **Duplex upper-pole ureteroceles:** 60% ectopic; upper pole usually dysplastic.
- **Single-system ectopic** — mostly males; reflux into ureterocele uncommon.
- **Chwalla membrane (1927):** occluding cells at ureter–UGS junction undergo apoptosis; abnormal apoptosis → ureterocele **[⚠ Book: printed "Chwalle"]**.
- **Ericsson 1954:** simple vs ectopic.
- **AAP classification (most used):** orthotopic (intravesical) ≈15% — single system, older; ectopic >80% — dissociates trigone, slips into urethra, prolapses.
- **Stephens 1968 definitions:** stenotic = narrow orifice in bladder; sphincteric = wide orifice within internal sphincter; sphinctero-stenotic = narrow orifice within sphincter; caeco = blind extension down urethra.
- **USG above bladder** cannot distinguish ectopic ureter vs ureterocele; large ones may fill bladder.
- **Diuretic scan:** adequate drainage → HN resolution reported.
- **Caeco-ureterocele:** retrograde contrast confirms extent **[⚠ Book: printed "ureterocele disproportion" — unclear]**.
- **Fetal intervention (rare):** puncture, fetoscopic laser, USG-guided needle laser.
- **Watering-can (holmium)** may ↓ de novo VUR (PS: no advantage).
- **Caeco-ureterocele excision:** traction sutures, 2-layer closure, or marsupialise intravesical portion.
- **EAU DSU algorithm:** symptomatic + VUR arm **[⚠ Book: Fig 5.3 VUR box has no endpoint]**.

## Ch 6 — PUJ Obstruction in a 3-Month-Old Male Child (book pp. 259–266)

- **APRPD:** most used, most dynamic parameter; good inter-/intra-observer correlation; same sonologist; same position each time.
- **CAP risk group detail:** APRPD >15 mm + peripheral calyces and/or parenchyma <4 mm, abnormal parenchyma, ureteric dilatation **[⚠ Book: ureteric dilatation alone = UTD P2, not P3]**.
- **Renogram tracer:** MAG3 ideal (not routinely available in India) → Tc-99m EC **[⚠ Book: printed "diethylene-cysteine" — should be ethylenedicysteine]**; pyelonephritis ↓ DRF.
- **Hydration guideline:** SNMMI/EANM consensus 2018 **[⚠ Book: printed "Society of Nuclear Medicine and Imaging"]**.
- **Catheter:** improves drainage + ↓ gonadal dose.
- **Protocols:** F–15, F0, F+10, F+20, F+30 (**Conway "well-tempered" renogram**); F0 > F–15 and F+20.
- **PS furosemide:** 1 mg/kg <1 y, 0.5 mg/kg 1–16 y.
- **Ideal diuretic timing:** after collecting system fills (pelvic distension triggers peristalsis); massive dilatation → may wait >20–30 min.
- **High residual at end:** upright 15 min → static 1-min image; no catheter → 1-min image at ≥60 min.
- **NORA** = residual decay-corrected counts at set time ÷ counts in 2nd minute of parenchymal phase.
- **Back-pressure:** ↓ concentrating (↓ DRF) + ↓ excreting (↑ CTT).
- **DRF drop:** Q31 >5–10% absolute indication **[⚠ Book: Q29 says >10%]**.
- **Adolescent re-check reason:** ↑ urine output, less compliant pelvis.
- **Fig 6.2 good drainage interval** **[⚠ Book: digit blurred — reads 3-monthly]**.
- **Partial drainage, NORA <0.5** → USG 3-monthly 2 y, then 6-monthly; **NORA 0.5–1.8** → monthly 1st year, then 3-monthly.
- **Early neonatal USG:** solitary kidney esp. APD >15 mm in 3rd trimester.
- **UTD P3** definition: APRPD >10 mm + any calyces + thinning or abnormal echotexture **[⚠ Book: printed "of" — should be "or"]**.
- **CAP list (summary):** bilateral HN ± hydroureter; unilateral HUN; thinning/abnormal parenchyma.

## Ch 7 — Urinary Incontinence in a 5-Year-Old Male Child with Myelomeningocele (book pp. 267–276)

- **Myelodysplasia:** ≈9.1/10,000 births; ≈12% asymptomatic at birth; ≈50% untreated → ESRD.
- **Goals by age:** newborn → renal function; school age → continence; adolescent → sexual function.
- **History:** incontinence type, febrile UTIs, leaks between CIC, bowel sensation/encopresis.
- **Uroflow + surface EMG:** limited value.
- **VCUG** may skip only if normal tracts + minimal residual + mild symptoms.
- **UDS parameters:** cystometric capacity **[⚠ Book: printed "Cytometric"]**, filling pressure, compliance, voiding pressure, DO, sphincter competence, dyssynergia, PVR.
- **Anticholinergics** need 2-week washout before UDS.
- **Compliance <20 vs ≥20 → VUR 4.3×** **[⚠ Book: comparison group printed "<20"]**.
- **SO/DU:** incomplete emptying; **SU/DU:** incontinence + incomplete emptying + UTI.
- **CIC exception:** lax sphincter + mild symptoms + insignificant PVR.
- **Table 7.2:** incomplete emptying → CIC only **[⚠ Book: printed "Incoming emptying"]**; all others → CIC + anticholinergic.
- **Newborn:** anal reflex present = intact sacral cord → DSD alert; 4-hour voiding observation **[⚠ Book: "absence" sub-point and expected capacity formula unclear/missing]**; avoid anaesthesia for UDS.
- **MOMS urology:** urological benefit unclear; **Carr** — toilet training 18.5% prenatal vs 8.3%; closure delayed >72 h → ↑ febrile UTI, VUR, poor UDS.
- **CIC steps:** no sanitiser on genitals; don't wash catheter before use; store dry; **once a week for 24 h measure each volume**.
- **Doses:** oxybutynin in 2–4 divided doses; tolterodine 0.5–4 mg/day or 0.1 mg/kg/day, max 8 mg **[⚠ Book: max 8 contradicts range]**; propiverine 0.7–0.8 mg/kg/day **[⚠ Book: printed "Propioverine"]**.
- **Double therapy** (oxybutynin + tolterodine/solifenacin/mirabegron) more efficacious than monotherapy.
- **α-blocker:** tamsulosin 0.2–0.4 mg/day; limited role in DSD.
- **Sphincter Botox route:** cystoscopic or perineal (males), periurethral (females).
- **Botox re-treatment:** up to 12 sittings; 2nd dose 4–6 mo, then 9–12-monthly; reassess before each.
- **Botox AEs:** UTI, ↑ PVR in voiders.
- **Deflux:** significant VUR + febrile UTI + damage, with Botox.
- **Proactive vs expectant:** expectant → more upper-tract damage + incontinence.
- **Stoma indications:** sensate urethra, stricture/false passage, independence.
- **Stoma types:** Mitrofanoff (lap/robotic), Monti, bladder tube, ureteral Mitrofanoff; stomal leak 6% revision.
- **Augmentation CI units** **[⚠ Book: GFR units incomplete — ml/min/1.73 m²]**.
- **Bowel:** suppositories, digital stimulation, fibre before irrigation.
- **ESPU follow-up:** sexual function from adolescence; CMG "biannually" **[⚠ Book: ambiguous]**; 5 y — reflux/UTI → VUD or VCUG + CMG, none → CMG alone. **[⚠ Book: Flowchart 7.2 captioned "Algorithm of treatment" — it is follow-up]**
- **Weak sphincter** → outlet procedure usually with augmentation.

## Ch 8 — Nocturnal Enuresis (book pp. 277–284)

- **NE/MNE:** intermittent bedwetting, usually >2 episodes/week. ICCS: say "daytime incontinence", not "diurnal enuresis".
- **Boys:girls = 2:1;** difference ↓ after 10 y; same across cultures.
- **India prevalence:** 7.61–16.3%; ↑ in poor socio-economic class.
- **Persists in 1–2/100 adolescents.**
- **Risk factors:** single/step-parent, parental ill-health, home stress, scolding, poor school performance, birth asphyxia, caesarean, LBW, no breastfeeding.
- **Genetics:** autosomal dominant, 90% penetrance.
- **Impact:** avoids school camps/sleepovers, ↓ self-esteem, depression.
- **Four main factors:** high arousal threshold, nocturnal polyuria, night OAB, small bladder.
- **Other factors:** DI, ADHD, autism, obesity, OSA, adenotonsillar enlargement.
- **Arousal:** NE early in sleep, stage 2 and deep sleep; paradoxically fragmented sleep + periodic limb movements.
- **OSA:** ↑ apnoea–hypopnoea index; **adenotonsillectomy → NE resolution 33–74%, improvement 23–31%**.
- **Obesity:** ↑ intra-abdominal/intravesical pressure, hyperglycaemia, SDB.
- **Nocturnal polyuria:** vasopressin deficiency/altered rhythm; impaired GH release may inhibit vasopressin; doesn't explain failure to wake.
- **History list (7):** pattern, family history, prior treatment, fluid/voiding, stools, sleeping arrangement, psychological effect.
- **Bowel dysfunction:** <3 BM/week, soiling. Holding manoeuvres: leg crossing, tiptoe.
- **Stressors** (bereavement, new sibling, parental disputes) → secondary NE.
- **Growth failure** → suspect renal impairment.
- **Urinalysis (controversial):** DM/ketoacidosis, DI, UTI.
- **Behavioural methods:** better than nothing, inferior to alarm, imipramine, amitriptyline.
- **Dry-bed training:** scheduled waking at decreasing intervals; success predictors at 6 mo — female, low degree, current diaper use, never anticholinergics, degree at 6 wk.
- **Evening fluid cut-off** ≈6–8 PM; avoid fruit juices; wake before usual wetting time.
- **Acupuncture, hypnotherapy:** better than placebo, inferior to alarm.
- **Daytime diary** over 2 weekends; MVV excludes first morning void.
- **EBC:** Koff (age + 2) × 30 ml (Urology notes) gives 30 ml more at every age.
- **Diary tables** **[⚠ Book: Table 8.1 and 8.2 titles swapped — 8.1 rows = bedwetting diary, 8.2 columns = frequency–volume chart]**.
- **Alarm history:** **Meinhard von Pfaundler (German paediatrician), 1907.**
- **Alarm mechanism:** urine moistens fabric between two electrodes → circuit → sound/vibration.
- **Alarm duration:** recommended 2–3 mo, up to 5 mo; **↑ fluid before bed** (positive reinforcement) improves results; intermittent reinforcement = alternate days.
- **Alarm not indicated:** infrequent NE (1–2 days/week); fast results needed.
- **Nasal spray:** erratic absorption, ↑ hyponatraemia.
- **TCAs:** block fast Na channels → arrhythmia; response ≈20%.
- **Desmopressin:** synthetic arginine vasopressin analogue; first-line drug for primary NE; suits short-term need (holiday).
- **MELT:** >5 y; ↑ to 240 μg after 4 weeks; not affected by nasal congestion/GI transit; no fluid needed.
- **Evening fluid** usually <200 cc; don't ↑ dose if child not passing urine on waking.
- **Desmopressin response:** ≈30% full, 40% partial; 0.2 → 0.4 mg → further 31.1% respond.
- **Relapse:** desmopressin 60–70% vs alarm 50% **[⚠ Book: conflicts with "lowest relapse" for alarm; alarm relapse usually much lower]**.
- **TCA vs desmopressin:** equally effective but less likely 14 dry nights; more toxic.
- **Treatment failure:** <50% improvement.
- **Desmopressin non-response causes:** compliance, not voiding before sleep, drug <1 h before sleep, night fluids, fast food.
- **Anticholinergic + desmopressin > desmopressin alone.**
- **TCAs:** imipramine, desipramine, amitriptyline; anticholinergic + noradrenergic, ↓ REM, ↑ vasopressin; major AEs cardiotoxicity, hepatotoxicity; vs placebo ↓ ≈1 wet night/week.
- **ICS grade 1C for imipramine;** WHO/NICE: TCA not first line.
- **Other drugs:** diclofenac, indomethacin, atropine, amphetamines — none better than desmopressin.

## Ch 10 — Newborns with Exstrophy and Isolated Epispadias (book pp. 300–307)

- **Plastic umbilical clamp** traumatises mucosa → silk tie; mucosa covered with plastic from gloves.
- **CBE deformities:** rectus inserted on separated pubes; outward rotation + lateral displacement of innominate bones → puborectalis, adductor longus, pelvic floor widely separated; umbilical cord at midpoint of cephalad plate margin.
- **At birth:** kidneys usually normal; muscarinic receptor density normal; type I collagen normal.
- **Embryology:** infraumbilical mesoderm ingrowth into cloacal membrane absent → weak membrane ruptures → CBE.
- **Incidence:** ≈1 in 50,000 live births; possible genetic basis.
- **Risk:** high-dose 1st-trimester progesterone ≈10-fold ↑; IVF 7.5-fold ↑.
- **Prenatal diagnosis:** only ≈25%; prune belly shows bladder + dilated upper tracts (vs exstrophy); MRI ↑ detection.
- **Newborn closure criteria:** also anabolic state.
- **Continence capacity:** (age + 2) × 30 ml; synchronised detrusor contraction + outlet relaxation.
- **Sphincter innervation:** sympathetic keeps slow-twitch fibres contracted 24 h; parasympathetic relaxes for micturition; pudendal → fast-twitch emergency closure.
- **Rhabdosphincter:** striated but ≈70% slow-twitch.
- **Pelvic floor** (puborectalis, levator ani) = fast-twitch, fatigable → closure for minutes only.
- **Kelly (extramural concept):** radical pelvic floor soft-tissue mobilisation → some continence gain.
- **Bladder neck/lissosphincter (male):** mainly for antegrade ejaculation.
- **Pseudoexstrophy (variant):** wide diastasis but continent, normal penis → proves sphincters intramural.
- **UVJ** not congenitally defective.
- **Hollowell (UDS):** pressures 55–165 cmH₂O after BNR without augmentation. Laplace effect unknown to Grady (USICON Agra 2010).
- **Single-stage historical:** kidney damage ≈90%, continence ≈20%.
- **MSRE:** keep bladder incontinent → grows, sheds thickness; BNR after capacity ≈100 cc within 18 months (book) **[⚠ Book: standard MSRE BNR at ≈4–5 y once capacity ≥60–85 ml]**.
- **Bladder growth:** ≈5% reach normal; reconfigured CBE ≈5 → 150 ml (≈30×) vs normal 25 → 400 ml (16×); ≈80× needed.
- **CPRE original:** without osteotomy and without ureteric reimplantation; later osteotomy needed for wide diastasis. VUR 40 → 70% after 8 y.
- **Osteotomy options:** POM or bilateral pubic ramotomy; iliac osteotomy needs fixator, 1 month immobilisation.
- **Author aim:** DLPP <40, normal Pdet Qmax; baseline USG renometry.
- **Operative steps:** orifices found with hydration ± furosemide; ISB attached to medial pubic ends + posterior vesicourethral plate; incise at inner–outer preputial junction; cystostomy tract from rectangular abdominal skin flap; adductor longus pulls bladder neck deeper → coaptation.
- **Isolated epispadias:** ≈1 in 100,000 males; most subsymphyseal incontinent, poor capacity; all CBE musculoskeletal anomalies except exposed bladder.
- **Extreme disassembly:** detach at corona → penile epispadias → reconstruct after 6 months.
- **"What is new":** intramural sphincters, minimal osteotomy, Laplace, venting, early augmentation, 24-h dry period. "Cut the Gordian knot."

## Ch 11 — Wilms Tumor: Clinical Approach (book pp. 308–315)

- **Paediatric renal tumours:** WT, RCC, CCSK, RTK, congenital mesoblastic nephroma, cystic renal tumour, AML.
- **WT ≈91% of childhood renal tumours;** RCC 5.9% of paediatric renal malignancies.
- **COG** (North America; formerly NWTSG) vs **SIOP** (Europe).
- **Incidence:** ≈1 per 10,000 children <15 y; "15% of paediatric malignancies" **[⚠ Book: contradicts its own 6% — ≈6% accepted]**; no sex/side predilection.
- **Exam:** scrotum/phallus (WAGR), eyes, extremities; masses elsewhere, bone pain, limb weakness, diarrhoea → neuroblastoma.
- **Non-malignant DDx:** HN, polycystic kidneys, mesoblastic nephroma, renal hydatid, mesenteric/duplication cyst, MCDK.
- **Malignant DDx:** CCSK 3%, RTK 2%, PNET, retroperitoneal RMS, GCT, teratoma.
- **Germline <10%;** syndromes also **Edward, Perlman, Klippel–Trenaunay–Weber, Sotos**.
- **Varicocele** = left renal vein occlusion; haematuria may suggest PCS extension.
- **Neuroblastoma history clues:** paraplegia, diarrhoea, precocious puberty, bone pain.
- **MRI** not mandatory.
- **LOH 1p + 16q** → more aggressive chemo (NWTS-5); **TP53 almost exclusively in anaplastic histology**.
- **Neuroblastoma:** tender bosselated mass, florid mets; LN more common.
- **Claw sign:** renal parenchyma forms sharp angles either side of mass.
- **Biphasic/monophasic** → highly invasive.
- **Nephrogenic rests:** metanephric tissue after 36 wk **[⚠ Book: printed "week of life" — should be gestation]**; diffuse = nephroblastomatosis; phases incipient/dormant, hyperplastic, sclerosing; **hyperplastic rests = greatest diagnostic challenge**.
- **NWTS stage II:** local spillage + intrarenal vessels allowed; **stage III:** IVC thrombus, diffuse spillage.
- **SIOP stage III:** ureteral/caval involvement; renal hilar LN → stage II (book).
- **Flowchart 11.1** **[⚠ Book: captioned "Visible lump with prominent venous prominence" — content is SIOP vs COG]**.
- **LN stations (7):** paracaval supra-/infra-hilar, para-aortic supra-/infra-hilar, both iliac, 1 mesenteric.
- **RT after unresectable** within 10 days **[⚠ Book: Q25 says 9–14 days]**.
- **COG pre-op chemo:** contiguous organ resection **[⚠ Book: printed "requires removal of the kidney" — should be contiguous organ(s), adrenal excepted]**.
- **Chevron incision** = max exposure in toddler.
- **Anaplasia:** multipolar/polyploid mitoses **[⚠ Book: printed "polypoid"]**.
- **COG FH prognostic factors:** stage, age, tumour weight, response, LOH 1p/16q. Rapid response also assessed in bilateral disease.
- **SIOP risk groups:** low — mesoblastic nephroma, cystic partially differentiated nephroblastoma, completely necrotic; intermediate — mixed, regressive, epithelial, stromal, focal anaplasia; high — diffuse anaplasia, blastemal type, CCSK, RTK **[⚠ Book: diffuse anaplasia + blastemal printed as merged entry]**. COG unfavourable = diffuse + focal anaplasia.
- **WLI** may be unnecessary (European data).
- **Regimen I:** VCR + doxorubicin + cyclophosphamide + etoposide × 24 wk; **M:** VCR + AMD + doxorubicin + cyclophosphamide + etoposide, then RT.
- **UFH stage I** (focal or diffuse) → EE-4A.
- **Very low risk:** book says EE-4A added (PS: nephrectomy alone) **[⚠ Book: COG AREN0532 still nephrectomy alone]**.
- **Dose:** acute malnutrition → 2/3 dose **[⚠ Book: printed "2/3rd dose reduction" — reduce to 2/3]**.
- **Relapse:** most by 18 mo; anaplastic recurrence ≈50%; standard risk (after V ± A only) → **VDC + IE**; high risk (≥3 agents, anaplastic, blastemal) → alternating cyclophosphamide/etoposide + carboplatin/etoposide + HSCT.
- **Whole-abdomen RT also:** peritoneal seeding, haemorrhagic/cytology-positive ascites.
- **Late cardiac:** each 100 mg/m² doxorubicin ↑ CHF RR 3.3.
- **Renal failure** ≈0.7% after unilateral WT (8× general population).
- **Second malignancy/recurrence** 1.6% at 15 y; fertility (cyclophosphamide, abdominal RT).
- **Surveillance:** familial WT also to ≥7 y (PS: 6-monthly 5 y/7 y).
- **UMBRELLA SIOP–RTSG 2016:** stage I–V, relapse, adults + non-WT (CCSK, MRTK, CMN, RCC); validates **1q gain + TP53**; central pathology review result within 1 week **[⚠ Book: diagram captioned "Fig 11.5 Triphasic histology"; pathway captioned "Flowchart 11.3 Lymph nodal basin"]**.
- **Path report:** subclassification, % chemo-induced change, % blastema, diffuse anaplasia, local stage.

## Ch 12 — Pediatric Renal Trauma (book pp. 316–320)

- **Case:** complete transection mid R kidney, 2.7 cm gap = **grade 4** (book).
- **Blunt** trauma most common; children susceptible — **relatively larger kidneys**, more associated injuries.
- **Suspect if:** flank bruising/pain, abdominal mass/distension, fractured lower ribs. Grading = **AAST**.
- **Post-trauma HTN:** low risk; check BP repeatedly after high-grade injury.
- **EAU:** grade 1–3 → observation, bed rest, serial Ht; SAE repeat if unsuccessful; unstable + failed SAE → laparotomy → pulsatile/expanding haematoma → exploration.
- **Stop conservative list also:** urinary extravasation **[⚠ Book: only persistent leak needs intervention, first-line JJ stent/drain]**.
- **Grade 4 renovascular** injuries managed without routine early imaging. (PS: CT at 3 months grade IV/V; DMSA long-term.)

## Ch 14 — Non-Palpable Testes in a 10-Year-Old Boy (book pp. 330–334)

- **NPT DDx also:** trauma, infection. Late reasons: parental fear, wrong advice to wait, ignorance.
- **Aetiology:** genetics, hormones, prematurity, **older maternal age**, environment, inactivation of **CHH-related genes**.
- **Incidence (full):** 30% preterm, 3% term, **1–2% at 3 months**, 0.8–1.2% at 1 y.
- **Transabdominal phase:** 8–15 wk — gubernacular bulb; **10–15 wk cranial suspensory ligament regresses (necessary, not sufficient)** **[⚠ Book: printed "occurs by 8th week" — starts ≈8 wk, continues to 15 wk]**.
- **Inguinoscrotal phase:** from 26 wk, androgen-dependent; needs processus vaginalis, canal dilated by gubernacular bulb, intra-abdominal pressure.
- **CT** unreliable + radiation; **MRI** sensitive in obese, needs anaesthesia.
- **US:** sensitivity 78% for inguinal testis (expert); falsely calls 10% of gubernacular structures testis.
- **LHRH analogue in childhood** → better semen analyses than orchiopexy alone/placebo.
- **Elsherbeny:** 75 boys on hCG → low success (anatomical abnormality).
- **Hormones:** first-line in some European countries; "WHO recommends hCG + LHRH" **[⚠ Book: contradicts own "no guidelines recommend"]**.
- **Malignancy:** meta-analysis of 21 controlled studies, OR 3.5–17.1 (PS: RR 4–6×).
- **Infertility** not compensated by normal contralateral testis.
- **Transparenchymal suture:** no benefit.
- **Shehata stage 1 fixation** at level of iliac crest.
- **FS single-stage pooled 78.7% (749 testes);** Ransley two-stage **1984**.
- **Autotransplant microvascular sizes:** testicular artery 0.5–1 mm, IEA 1–1.5 mm, veins 1:1 at 1 mm; artery 10-0/11-0 nylon interrupted, veins 10-0 nylon; consider for solitary intra-abdominal testis.
- **Biopsy for maturation:** controversial, research only. **Ovotestis** = testicular + ovarian tissue in one gonad **[⚠ Book: printed "one germ cell"]**.
- **Acquired UDT mechanism:** processus vaginalis peritoneum absorbed into parietal peritoneum → cord traction.
- **Bilateral NPT causes:** DSD, bilateral anorchia, bilateral UDT → karyotype + imaging → laparoscopy if inconclusive.
- **Bilateral UDT:** reassess at 6 months; retractile → long-term follow-up.

# 3. Reconstructive Urology

## Ch 1 — Diagnostic Evaluation of Male Urethral Stricture Disease (book pp. 337–346)
- **Devine anatomical classification (Fig 1.1):** A mucosal fold; B iris constriction; C full-thickness, minimal spongiofibrosis; D full-thickness spongiofibrosis; E fibrosis outside spongiosum; F complex with fistula/abscess.
- **Stricture "disease":** most of urethra potentially diseased; blood supply compromised proximal + distal to visible stricture.
- **Traumatic posterior injury:** obliterative/near-obliterative, extensive fibrosis.
- **Penobulbar stricture:** penile extending into bulbar (long segment).
- **Membranous stenosis landmarks:** traverses UGD, proximal bulbar → distal verumontanum. **Prostatic stenosis:** proximal membranous → bladder neck.
- **Anterior stricture aetiology:** idiopathic 34%, iatrogenic 32%, inflammatory 20%, traumatic 14%.
- **India:** urethral catheterisation > transurethral surgery as cause; **post-TURP strictures 3× commoner in India than West**.
- **Site by cause:** iatrogenic + idiopathic → mostly bulbar; LS + hypospadias-associated → start at meatus, spread proximally.
- **Instrument injury:** rigid instrument = fulcrum at fixed points; ↑ calibre, ↑ duration, poor lubrication → pressure necrosis.
- **Catheter injury:** pressure necrosis at fixed points + inflammation + infection.
- **Blunt:** fall astride/perineal blow → deceleration of relatively immobile urethra. Penetrating: stab, firearm, explosion. Internal: foreign bodies.
- **Penile fracture:** urethral injury 10–20% **[⚠ Book: Ch 3 gives 3–20%]**.
- **Gonorrhoea:** spread to spongiosum → **venous thrombosis, necrosis** → scar; role of NGU unclear.
- **Idiopathic:** bulbar strictures in prepubertal/adolescent boys with **idiopathic urethrorrhagia**; ?unrecognised perineal trauma.
- **Congenital:** bulbar narrowing ?from rupture of cloacal membrane/UGD.
- **Membranous urethra:** least elastic, unprotected by prostate/spongiosum; proximal bulbar surrounded only by fat + loose tissue.
- **Posterior stenosis causes:** TUR (any energy), RP, RT for CaP.
- **Stricture histology:** myofibroblasts + multinucleated giant cells; ↑ collagen, altered collagen-type ratio, altered elastic fibres.
- **IPSS in stricture:** highest items = frequency + poor stream.
- **USG limits:** non-specific; high observer variation; vary with bladder volume.
- **Uroflow statistical model:** sensitivity 80–81%, specificity 77–78%; pattern reading subjective.
- **Urethral closure pressure:** lower in stricture (constrictive) than BPE (compressive).
- **RUG other indications:** pelvic trauma, diverticula, foreign bodies, tumours, fistula.
- **RUG limitations (Table 1.3):** magnification, contrast hypersensitivity, affected by penile stretch/pelvic rotation/habitus; poor in obliterated lumen, malignancy, fistula, diverticula.
- **VCUG extra:** voiding dysfunction, NGB, congenital anomalies, incontinence; rarely via IV contrast; **filling may simulate bladder spasm**; posterior urethra not seen if neck doesn't open. (Urology notes/PS: open neck does not reliably predict incontinence.)
- **SUG extra:** penile plaques, neoplasms; outpatient, cheaper; discomfort.
- **MRU:** retrograde sterile jelly or saline; **as accurate as RUG** for site; expensive, complex reading.
- **Endoscopy:** detects narrowing before flow/symptom change; most cystoscopes wider than symptomatic strictures.
- **Gapometry index** = gap ÷ bulbar urethral length (Urology notes: Koraitim's version).

## Ch 2 — Surgical Management of Urinary Meatal Stenosis (book pp. 347–352)
- **Meatus:** "window" of endoscopic urology; male = vertical elliptical slit, centre of glans; female = circular, between clitoris + introitus, rich mucosal fold.
- **Histology:** pseudostratified columnar → stratified squamous at meatus.
- **SCC:** rare cause of obstructive MS (chronic BXO).
- **Classification:** sex; aetiology (congenital/acquired); age (infant/young/elderly); severity (mild/moderate/severe).
- **Rare complications:** obstructive uropathy, deranged RFT, renal failure.
- **Signs:** upward deviation ("meatal baffle"), need to sit or stand back from bowl.
- **Children:** severity grade ↔ narrow stream, prolonged voiding, ↓ Qmax, ↓ Qmean, longer time to Qmax; **PVR not different between grades**. Congenital MS rare. **[⚠ Book: later says diaper/chemical cause unlikely (absent with hooded prepuce) — contradicts "ammoniacal meatitis"]**
- **Childhood BXO:** redundant prepuce, phimosis, balanitis; begins perimeatal.
- **Young adults:** STI urethritis or allergy; **TUR + early BXO → isolated meatal/fossa strictures**.
- **Other effects:** UTI, haematuria, incontinence, nocturnal enuresis, abdominal pain, VUR, hydronephrosis, renal impairment.
- **Normal variation** in meatal width → narrow meatus not necessarily significant.
- **Female MS:** usually post-menopausal; BXO unusual; presents with bladder stones, febrile UTI, bilateral obstructive uropathy, AUR.
- **Uncircumcised also ↑ MS risk** (LS, UTI), esp. elderly.
- **Circumcision factors:** type of circumcision significant (**P = 0.04**); person performing it not (**P = 0.07**).
- **Cohney:** ventral transverse peninsula flap, random supply → **retrusive meatus**.
- **Blandy:** vertical midline shaft peninsula flap (random); no dog-ear but meatus still coronal/distal shaft.
- **Jordan:** broad pedicle needs aggressive lateral glans-flap dissection for ventral glans fusion.
- **LS-associated MS:** surgery primarily, avoid dilatation.

## Ch 3 — Penile Urethral Stricture: Surgical Management (book pp. 353–357)
- **Penile urethra:** balano-preputial sulcus → penoscrotal junction; lies in ventral groove of corpora (EAU 2023).
- **Meatus = narrowest part** **[⚠ Book: calibre printed "(21, 27 F)" — unclear]**.
- **Cover:** Buck's anterior extension + dartos (continuation of Colles').
- **Proximal urethra supply:** bulbar arteries (from penile artery).
- **Penile strictures ≈2× longer than bulbar** (some series).
- **UK prevalence:** 10/100,000 young men → ≈40/100,000 by 65 y → >100/100,000 after; higher in USA.
- **India:** incidence unknown; ≈10% of urology practice.
- **Inflammatory ≈15%** (industrialised); **traumatic ≈19%**; penile fracture urethral injury 3–20% **[⚠ Book: Ch 1 gives 10–20%]**. Pelvic RT also a cause.
- **BXO mechanisms:** chronic inflammation, autoimmunity, ischaemia (vessel occlusion), mechanical compression; proximal metaplasia **reversible if obstruction relieved early**.
- **Dynamic RUG:** sensitivity 75–100%, specificity 72–97%.
- **SUG vs RUG length vs intra-op:** 94% vs 59% (p <0.001).
- **Urethral stents:** <60 min, local/spinal, day care.
- **Tissue engineering:** urothelial cells luminal, muscle cells outer.

## Ch 4 — Panurethral Strictures (book pp. 358–362)
- **Iatrogenic (endourological) causes** ↑ over last decade.
- **UK prevalence:** >100/100,000 men >65 y **[⚠ Book: printed "100/10,000" — should be 100/100,000]**.
- **History:** formerly multistage urethroplasty.
- **LS:** lymphocyte-mediated; epidermis + dermis → thickened white skin; HLA associations; foreskin/glans → urethra via spongiofibrosis.
- **BMG:** two long cheek grafts, **each 1.5 cm wide**.
- **Spiral preputial graft:** mucocutaneous, helicoidal, up to 20 cm; line 1 = 5 mm below sulcus (inner), line 2 = 5 cm proximal (outer); harvested with 15 blade, dartos preserved.

## Ch 5 — Management of Bulbar Urethral Stricture: Excision and Anastomosis (book pp. 363–367)
- **Latini et al 2014 (SIU/ICUD) aetiology:** iatrogenic, traumatic, inflammatory, idiopathic.
- **Meta-analysis:** idiopathic 33%, iatrogenic 33%, post-traumatic 19%, inflammatory 15%.
- **Idiopathic histology (urethrorrhagia):** denuded epithelium, acute haemorrhage, neutrophils, microcalcification.
- **Inflammatory organisms:** gonococcus, chlamydia, ureaplasma (↓ with ↓ STD).
- **Proximal bulbar:** urethra eccentric (dorsal), abundant ventral spongiosum. **Distal bulbar:** to penoscrotal junction.
- **Presentation:** LUTS 54.3%, AUR 22.3%, UTI 6.1%, difficult catheterisation 4.8%.
- **Commonest LUTS:** weak stream 49%, incomplete emptying 27%, frequency 20%.
- **Table 5.2:** UFR sens 80–81%, spec 77–78%; **RUG/VCUG sens 91%, spec 72%**.
- **Urinalysis** not needed if catheterised (culture mandatory).
- **EPA extra complication:** neuralgia. Fig 5.4: 8 × 4-0 Vicryl.
- **Follow-up:** AUA-SSI + Qmax may avoid invasive testing. **[⚠ Book: "Qmax fall 10 ml/s" sentence incomplete]**
- **Success definitions:** symptom-free, no retreatment, anatomical.

## Ch 6 — Complete Bulbar Urethral Necrosis (book pp. 368–372)
- **Turner-Warwick (1986):** defined spongionecrosis of bulbar urethra; historically "long gap"/"irreparable".
- **Bulbar urethra:** distal, mid, proximal; proximal + mid have more spongy tissue.
- **Bulbospongiosus:** proximal 2/3 encircles urethra; distal 1/3 surrounds cavernosa at base (bulbospongiosus-cavernous muscle).
- **Supply:** internal pudendal ← anterior division internal iliac.
- **Bulbar urethral ischaemic stenosis** = almost obliterated ischaemic stricture (vs BUIN = loss of segment).
- **Risk ↑:** crural separation + inferior pubectomy with impaired retrograde flow; dorsal or internal pudendal artery injury at accident.
- **Dorsal penile anatomy:** deep dorsal vein midline, two dorsal arteries lateral.
- **Case:** voided 1 month after anastomotic urethroplasty → retention.
- **Circumcised alternatives (8):** OMF; scrotal drop-back (Turner-Warwick); Q/McAninch flap (**Q flap excellent for exceptionally long obliterative segments**); Mundy–Andrich sigmoid; dorsal BMG + flap **[⚠ Book: printed "flap externally" — likely ventral flap]**; pedicled ALT flap; forearm flap anastomosed to inferior epigastric; dorsal + ventral BMG over gracilis.
- **OMF:** quilted on dartos at midline scrotal septum, vascularised in a few weeks.

## Ch 7 — Post-TURP Urethral Stricture (book pp. 373–378)
- **Case:** TURP 7 months earlier; proximal bulbar stricture.
- **Signs:** prostatic/epididymal tenderness; submeatal induration; bleeding if catheterisation attempted.
- **Early poor stream:** occasionally residual apical tissue.
- **Sheath size:** Indian men have shorter urethral + penile length; no global calibre data.
- **Mechanical:** axial + rotational movement → inflammation + ischaemia → subepithelial fibrosis.
- **Other technique factors (Table 7.1):** mucosal trauma, duration of post-op catheter.
- **Early studies:** ↑ stricture with **TURis (bipolar) vs monopolar for prostate >70 ml**.
- **Table 7.2:** 3a short bulbous VIU/EEA/augmentation; 3b long bulbous substitution/PU; 3c proximal bulbous ventral augmentation; 4 long/complex substitution, PU, indwelling SPC.
- **Meatal dilatation:** very high re-stricture; elderly/comorbid only.
- **Long dense bulbomembranous:** double-face grafts, flaps, flap + graft, staged.

## Ch 8 — Pelvic Fracture Urethral Injury: Acute Management (book pp. 379–386)
- **Concept:** partial or complete disruption, not complete defect (strip of epithelium often remains).
- **Fall from height 6–25%.** Women <1%: short, mobile, no symphysis attachment (PS: ≈5%).
- **Risk ↑:** number of broken pubic rami; posterior + anterior arch fractures.
- **Mechanism:** mostly shearing; direct bone laceration less common.
- **Options list:** primary repair, delayed primary repair, POR, PER, SPC + delayed endoscopy/urethroplasty.
- **DRABC** = Danger, Responsiveness, Airway, Breathing, Circulation.
- **RUG alternatives:** suction catheter, cone-tip, Brodney clamp; imprecise for exact location, operator-dependent.
- **CT** = investigation of choice for kidney, ureter, bladder, intra-abdominal injury. **MRI** advocated in children by some.
- **Pelvic fracture systems:** Young–Burgess, Tile, AO/OTA.
- **Tile A:** A1 avulsion; A2 iliac wing/anterior arch (direct blow); A3 transverse sacrococcygeal. **B2-1** ipsilateral ant + post. **C1:** C1-1 iliac, C1-2 SI fracture-dislocation, C1-3 sacral.
- (Urology notes: B3 = contralateral bucket handle, C3 = acetabular — USI matches PS correction.)
- **Goldman (PS version):** IV bladder base; V straddle/anterior.
- **POR history:** **Ormond + Cothran 1934, Wilkinson 1961**; interlocking sounds, retrograde catheter under vision, antegrade + retrograde catheters.
- **Primary open repair = Young 1929** **[⚠ Book: printed "primary open realignment" — should be repair]**.
- **Delayed primary = Mundy 1991:** bulboprostatic anastomosis; aim = easier stricture, not prevention.

## Ch 9 — Surgical Reconstruction of Pelvic Fracture Urethral Injury (book pp. 387–394)
- **Posterior urethral injury 3–9.9% of pelvic fractures** (PS ≈10%); **mean age 33 y**; also gunshot, blast.
- **Female urethral injury 0.7%** (PS ≈5%).
- **Mechanisms:** crush, laceration, avulsion, distraction; pubic ramus + ischium = **"switch-blade"**; shearing tears membranous off prostatic apex.
- **70–75% distal to striated sphincter** (urodynamic, cystoscopic, surgical evidence).
- **Morey (developed):** car-to-pedestrian 40%, car-to-motorcycle 26%, falls/crush 26%.
- **Developing:** pedestrian 35%, motorcycle 26.5%, bicycle 12.8%; more complex injuries (initial management by general surgeon vs urologist).
- **Goldman (anatomical, allows outcome comparison):** I stretched; II prostatomembranous above UGD; III ant + post with UGD disruption; IV bladder base, periurethral extravasation; V pure anterior.
- **Jordan:** arteriogenic ED → high risk ischaemic bulbar necrosis → primary penile revascularisation.
- **Bulb posterolateral attachments** = bulbar artery entry → ligate + divide in PFUI.
- **Hosseini:** avoids false passages; shows rectal deviation, lateral displacement, S-deformity behind pubis.
- **PS:** proximal 4–5 cm crural separation. Urology notes: spatulate distal ventrally, proximal dorsally.
- **Supracrural rerouting:** left side easier for right-handed surgeon.
- **Original transpubic:** whole pubis removed → waddling gait **+ hernia**.

## Ch 10 — Perineal Urethrostomy for Urethral Stricture (book pp. 395–397)
- **Redo anterior urethroplasty failure risk factors:** longer stricture, prior urethroplasty, failed hypospadias, LS.
- **Definition:** perineal opening for urine **and semen**; first stage of staged repair or definitive.
- **Comparative study (urethroplasty vs PU, extensive stricture):** PU → better urinary function, no adverse sexual effect.
- **Percutaneous endoscopic PU:** resectoscope antegrade via SPC tract into bulb → incise on tip → sheath withdrawn hugging dorsal urethra; Foley over wire, no sutures.
- **"7-flap" PU:** "7"-shaped perineal flap, length customised.
- **Sterile urine culture = mandatory.**
- **Complications:** lithotomy neuropathy, hip/back pain.
- **Why many stop at Johanson stage 1:** excellent stage-1 results, reluctance for 2nd operation, awareness of recurrence.
- **Vascular flap-based PU** ↓ stenosis.

## Ch 11 — Redo Urethroplasty (book pp. 398–408)
- **Recurrence after urethroplasty:** 2–36.4%.
- **Failure by prior manipulation:** none 14.3% → multiple dilatations 27.6% → prior urethroplasty 31.6%.
- **Pre-op UTI:** failure 28.6% vs 14.5% sterile.
- **Technical failure causes:** anastomosis to avascular fibrotic apex with unhealthy mucosa; inadequate distal bulbar mobilisation (tension).
- **Redo PFUDD difficulty:** tissue loss, impaired vascularity, lost planes, rectum near, limited space.
- **Post-urethroplasty surveillance:** **AUA-SS at 0, 3, 6, 9, 12, 24 months**; flexible cystoscopy if obstructive.
- **DVIU:** success falls further with repeats; urethroplasty more cost-effective.
- **Further failure options:** open urethroplasty, cutaneous urethrostomy, PU.
- **SUG:** better than VCUG for catheter-trauma and idiopathic strictures; poor in obese; subjective (over-diagnosis with hard probe pressure); small field.
- **RUG + VCUG con:** nothing beyond the lumen.
- **MRU:** total length includes tapered ends; **spongiofibrosis hypointense on T1 + T2**; contrast MRI for tumour/inflammation.
- **RUG/VCUG limited when:** bladder neck closed, prostate displaced, fistula/diverticulum/false passage.
- **3D printing:** rate-limiting step = finding posterior urethra; uses: re-redo PFUI, bulbar necrosis, rectourethral fistula, **girls with urethrovaginal fistula**, bladder-neck injury, double block; **models scaled to 80%** (true needs 100%).
- **Methylene blue principle:** healthy urothelium waterproof; strictured epithelium has intercellular gaps.
- **Options:** anterior → one-stage substitution; posterior/panurethral → one-stage, two-stage, anastomotic.
- **BMG commonest use:** ventral onlay for bulbar.
- **Perineal complications of BMG urethroplasty:** infection, haematoma, anaesthesia/paraesthesia, fistula, graft contracture/failure.
- **Lingual graft:** same results as BMG; panurethral when BMG insufficient; fragile tissue.
- **Inner preputial graft:** under same regional anaesthesia (avoids GA); may need circumcision.
- **Other substitutes:** forearm free flap, tunica vaginalis, scrotal skin, post-auricular skin, mesh, free patch.
- **Redo outcomes by type:** EPA bulbar 58–100%, posterior 69–100%; **one-stage substitution 18–100%** (bulbar 58–100%, hypospadias 78.6–82%); **two-stage 20–100%**.
- **Failure definition extra:** weak stream on questionnaire.
- **Complications (extra):** post-void dribbling 12%, wound 9.52%, chronic leg pain 5%, epididymo-orchitis 4.76%, iatrogenic hypospadiac meatus 4.76%, foot neuralgia 4.76%, diverticulum 2.94%.
- **Redo challenges:** prior hypospadias, pelvic RT, LS, rectal adhesions; PFUDD: displaced bone fragments, shorter posterior urethra; **children: high-lying proximal end, long gap, combined bladder-neck + membranous lesions, small calibre**.
- **Main bulbar spongiosum supply = posterior bulbar arteries.**
- **Tip:** long nasal speculum helps.
- **Tissue-engineered oral mucosa:** long-term success only **20%**; no validated solution.
- **Repeated urethrotomy:** poor for long, penile/distal, extensive spongiofibrosis. **[⚠ Book: printed under tissue engineering]** **[⚠ Book: question "17" numbered twice]**
- **Case:** voided 15 days after first repair. **[⚠ Book: Fig 11.1 "ASU" — should be AUG]**

## Ch 12 — Male Urethral Diverticulum: Surgical Reconstruction (book pp. 409–413)
- **Common in females; very rare in males** (prevalence not estimated).
- **Case:** 5.1 × 4.3 × 3.3 cm penoscrotal swelling 3 months after TURP.
- **Consequences:** stasis → UTI, calculi, leakage/incontinence, ventral penile mass.
- **Asymptomatic uncomplicated UD → leave alone.**
- **Congenital theories:** failed urethral duplication; excess tissue growth; failed alignment of proximal + distal urethra; valve/flap mechanism; **cystic dilatation of Cowper's glands**. Contain all wall layers.
- **Acquired causes:** hypospadias/stricture repair, bladder procedures, trauma, infection.
- **3 acquired mechanisms:** ↑ pressure → epithelial herniation; constant penoscrotal pressure (long-term catheter) → ischaemic fibrosis; post-ARM repair.
- **Other presentations:** recurrent UTI, weak stream, fistula, urethral calculus.
- **Deroofing complications:** recurrence (large poorly draining cavity), fistula, stricture.
- **Cinman + Breyer (22 patients):** none suitable for endoscopic treatment.
- **Diverticulectomy:** age-appropriate silicone catheter; prophylactic antibiotics.
- **NGB + large UD:** repair still needs CIC (trauma, false passage, recurrence).
- **Comparisons:** no head-to-head series; diverticulectomy more definitive.

## Ch 13 — Bladder Trauma (book pp. 414–420)
- **Bladder = most commonly injured LUT organ in blunt trauma.** PS: pelvic fracture 85–90%.
- **Associated urethral injury 4–15%.**
- **Iatrogenic:** gynae commonest (hysterectomy, LSCS, placenta accreta/percreta, endometriosis); APR, LAR; slings, cystocele repair; **TURBT perforation 0.4–58.3%**; TURP.
- **Clear urine after blunt trauma** → severe bladder injury unlikely.
- **Females:** traumatic VVF, rectovaginal fistula; **vaginal opacification on CT → vaginal tear**.
- **CT:** clamp catheter; antegrade filling may miss (Urology notes: retrograde filling mandatory).
- **Wirth et al:** inadequate distension misses 11%. Conventional ≈ CT cystogram sensitivity/specificity.
- **[⚠ Book: Table 13.1 omits grade number "5"]**
- **Extraperitoneal catheter** (Urology notes: ≈2 weeks).
- **Drain** for unexplored intraperitoneal rupture: relieves distension, prevents infection/ileus.
- **SPC indications:** gunshot, multiple injuries.
- **TURBT perforation signs:** perivesical fat or **dark area between detrusor fibres**; may present as post-op distension.
- **Mortality determinants:** shock, low GCS, associated injuries.
- **Vesicocutaneous fistula sites:** perineum, thigh, buttock.
- **Gunshot:** keep bladder completely dry (bilateral external splints).
- **Culhane et al:** minimally invasive management (observation, catheter, cystoscopy) safe in selected penetrating cases.

## Ch 14 — Urethral Injury with Penile Fracture (book pp. 421–424)
- **Other causes:** abnormal positions, rolling over on erect penis, masturbation, anal intercourse, fall on erect penis.
- **Outer longitudinal tunica layer** gives strength; flaccid tunica elastic → doesn't tear.
- **Torn tunica histology:** fibrosclerosis 83%; lymphocyte/histiocyte infiltrate 50%.
- **Age 25–35 y (mean 27.8).** Popping sound → rapid detumescence.
- **MRI:** cavernosal spec 77.8%; urethral spec 78.3%.
- **Partial rupture:** excellent results with primary repair; complete → surgery only cure, earlier = better sexual outcome.
- **Graft augmentation:** buccal or preputial, quilted on corpora, ventral onlay.
- **Case:** dorsolateral left corporal tear, 14 Fr silicone catheter; normal at 1 y.

## Ch 16 — Non-Transecting Anastomotic Urethroplasty in Bulbar Urethral Stricture (book pp. 432–440)
- **Bulbar stricture:** ≈40% idiopathic (developed world); short, sometimes a membrane; **fibrosis <10%**.
- **EPA harms:** ↓ glans sensation, shortening, ED, curvature with longer excision.
- **Outcome assessment:** validated PROMs.
- **Dorsal bulbomembranous urethra:** concave, devoid of spongiosum → avascular plane.
- **Duplex USG:** extent of spongiofibrosis.
- **Other indications:** hypospadias, vascular disease; non-traumatic long bulbar → augmented NT.
- **AUS candidates:** ↑ ischaemic erosion risk → preserve spongiosal supply.
- **History:** **Jordan et al 2007** introduced; **Jordan + Bugeja** dorsal vessel-sparing **[⚠ Book: printed "Jorden"]**; transection challenged at **AUA 2009**; **HM: Lumen et al 2010** (<1 cm, no spongiofibrosis); **dorsal approach first: Andrich et al 2012**.
- **Dorsal approach advantages:** thinnest spongiosum, accurate length + spongiofibrosis, any procedure possible.
- **Dorsal NT mobilisation:** Buck's divided each side from distal bulbospongiosus to perineal membrane.
- **HM stricturoplasty:** membranes 1–2 mm.
- **NTABU criteria:** ≤2 cm, good mobility/elasticity, moderate fibrosis.
- **ANTABU types:** (a) too long → BMG defatted, meshed, quilted; (b) long with focal stenoses → focal NT excision + ventral plate + dorsal BMG.
- **Lumen >4 Fr → one-sided dorsal graft.**
- **Success/failure definitions:** success = ↑ PROM + normal flow + normal calibre; failure = any intervention incl. dilatation; intervene if Qmax <15.
- **NTABU 1 y:** objective 97.7%, subjective 95.3%.
- **PMD** highest after ANTABU; recurrences mostly within 1–2 y.
- **Long-term ED after NT-EPA/ANTABU 2.4%**; ventral NT: no ejaculatory disturbance, ED or ↓ sensitivity reported.
- **NT bilayer:** dorsal onlay + ventral inlay BMG.
- **No substantial learning curve**; preserved bulbourethral artery helps elderly with CV disease.
- **Case uroflow:** Qmax 7, average 3 ml/s, 255 ml, voiding 69 s, time to Qmax 60 s; bladder wall 7 mm.

## Ch 17 — Surgical Management of Ureteric Injury (book pp. 441–446)
- **External trauma:** 1–2.5% of urinary tract trauma; **penetrating 60–77%** (mostly gunshot), ≈⅓ blunt (RTA); blunt deceleration → avulsion at UPJ.
- **Concomitant injuries:** penetrating → bowel/vascular; blunt → pelvic fracture.
- **Iatrogenic split:** gynae 55%, **urological 25%, colorectal 15%, vascular 5%**; ↑ after endoscopy.
- **Missed proximal injuries:** less accessible; retroperitoneal haematoma less often explored.
- **Missed consequences:** urinary ascites, urinoma, periureteral abscess, sepsis, UVF, stricture, loss of kidney **[⚠ Book: printed "periurethral" — should be periureteral]**.
- **Repeat CT:** low-dose delayed phase, 5 mm slices.
- **AAST:** bilateral → up one grade, **up to grade III**; practical classification by location, mechanism, severity.
- **Questionable viability → excision + reconstruction.**
- **Endoscopic injury algorithm:** stent; PCN ± antegrade stent; realignment; reconstruction if later stricture.
- **Upper ⅓ obliterative interposition options:** appendix, **fallopian tube**, ileum (full or Monti).
- **R kidney mobilises little (short R renal vein)**; Urology notes 4–5 cm; PS 5–8 cm.
- **Autotransplant:** when contralateral absent/poor; maximal vessel length; upper ureter/pelvis to bladder.
- **Appendix advantages:** calibre matches, small mucosa → negligible electrolyte change, narrow lumen, intrinsic peristalsis.
- **Monti:** circular → longitudinal reconfiguration; diameter near ureter; mucus + acidosis almost absent.
- **BMG ureteroplasty first = Naude 1999** (6 patients over 6 y) **[⚠ Book: printed "Nuade"]**.
- **CORRUS:** 54 patients, median FU 27.5 months. **[⚠ Book: printed "ureterostomy" — should be ureterotomy]**
- **Robotic reimplant variants:** extravesical, intravesical, cystoscopy-assisted.
- **Safe URS extra:** scope over guidewire, proper laser use.

# 4. Female Urology

## Ch 1 — Uncomplicated Stress Urinary Incontinence (SUI) in a Female (book pp. 449–453)

- **PFMT cure:** subjective 30–40%, objective ≈50%; up to 50% of women cannot identify PFM correctly (→ supervised, NICE).
- **PFMT mechanism:** narrows levator hiatus, ↑ urethral closure pressure, lifts bladder neck + rectum.
- **USI panel "not routine":** biofeedback, vaginal cones, pessaries, pelvic floor stimulation.
- **Oestrogen AEs:** systemic → thromboembolism, endometrial hypertrophy, breast cancer; topical → vaginal burn, itching, spotting; Cochrane → short-term benefit only.
- **Duloxetine mechanism:** ↑ 5-HT + NE on pudendal motor neurons (Onuf's) → ↑ resting tone + contraction of striated sphincter.
- **Duloxetine AEs:** nausea/vomiting, dry mouth, constipation, dizziness, insomnia, somnolence, behavioural change, rarely suicidality.
- **VLPP/UPP dropped (EAU):** unclear predictive value, cumbersome, poorly standardised.
- **Video-UDS advantages:** real-time hypermobility, bladder-neck descent, better quantification of anterior wall prolapse.
- **Surgery MDT:** urologist/urogynaecologist, specialist nurse, physiotherapist, functional-bowel specialist, geriatrician.
- **Synthetic tape materials:** polypropylene, Dacron.
- **PVS vs Burch:** PVS → higher 5-y satisfaction.
- **Table 1.1 (ESTER, SUCRA):**

| Outcome | TOT | TVT | Open Burch | Lap Burch | Autologous sling |
|---|---|---|---|---|---|
| SUCRA cure | 64.1% | 89.1% | 76.7% | 48.9% | 89.4% |
| SUCRA improvement | 76% | 97% | 63.8% | 45.8% | 67.7% |
| Repeat surgery 5 y | 9.4% | 1.5% | 11.9% | NA | 1.8% |
| Perforation | 0.2–0.7% | 3.6–10.1% | 1.5–2.8% | 2.1% | 2.3–5.2% |
| Voiding difficulty | 2.4–3.7% | 2.7–10.2% | 7.8% | 6.32% | 7.5–15.4% |
| Groin pain | 6.3–6.5% | 1.3–1.5% | 1.1% | NA | 0.34% |
| Suprapubic pain | 1.2% | 4.0% | 0% | NA | 0% |
| Persistent pain | 4.93% | 5.09% | 0.15% | NA | 7.0% |
| Mesh erosion | 2.2–3.7% | 1.4–2.1% | 0 | 0 | 0.17% |
| De novo urgency/UI | 5.3–9.2% | 6.9–9.5% | 4.3–11% | 8.38% | 8.6% |
| Wound infection | 0.74% | 0.75% | 7.0% | NA | 2.6% |

- **SUCRA:** surface under cumulative ranking curve; highest cure = autologous sling (89.4%) ≈ TVT (89.1%).

## Ch 2 — Overactive Bladder in a Female (book pp. 454–457)

- **Case UDS:** involuntary contractions 16–21 cmH2O; end-fill pressure 8 cmH2O; normal compliance.
- **BoNT-A response:** near asymptomatic at 3 months.
- **OAB challenges:** no specific disease process; behavioural therapy needs motivation; drug AEs → poor compliance; invasive options short-lived or morbid; prevalence ↑ with age.

## Ch 3 — Post-SUI Surgery Urinary Retention (book pp. 458–461)

- **Uncomplicated SUI definition year:** USI 2019.
- **Low ALPP → retropubic:** retropubic slings give better success in ISD component.
- **Nguyen (TVT):** mobilisation in 10 patients, days 3–10 → voiding; 1-y outcome = 153 immediate voiders.
- **Glavind & Glavind:** retention 10/143 after TVT; 5 mobilised <3 weeks → void, continent; 2 transected (5 + 7 months) → void but both incontinent; 3 CISC 6–9 months → restricted flow, 1 urge incontinence.
- **Norwegian registry (Moksnes):** 18,772 slings (1998–2013); intervention for retention 585 (3.1%); CISC 328, mobilisation 136, direct transection 121; transection total 197 at median 24.5 weeks; transected → recurrent SUI 25%; later transection CISC 19% vs mobilisation 10%.
- **Brennand (prospective):** retention >7 days in 31/687 (4.5%); 10 early mobilisation → 8 void + continent after one attempt, 2 needed second release; 21 CISC → 11 needed lysis, 7 recurrent SUI.
- **MUST trial:** 318 women, TVT; sling release 12 (Mayo) vs 0 (Babcock).

## Ch 4 — Anterior Compartment Prolapse with Occult SUI (book pp. 462–465)

- **Shared POP/SUI risk factors:** multiparity, ageing, menopause, obesity, ↑ IAP (weightlifting, chronic cough, constipation).
- **Obesity:** most clearly established UI risk factor (2× risk).
- **Supine empty stress test positive:** ↑ failure with TOT.
- **Hypermobility definition:** urethra ≥30° from horizontal on straining (Q-tip, supine lithotomy).
- **Pessary:** serious complications with unsupervised long-term use.
- **Topical oestrogens:** estriol, conjugated oestrogens.
- **PRP:** injected into urethral sphincter → ↑ bulk (trials only).
- **Lasers:** USI → strong recommendation against for SUI outside research.

## Ch 5 — Vault Prolapse with Voiding Dysfunction (book pp. 466–471)

- **VP prevalence:** 0.2–43%; requiring surgery 6–8%.
- **VP after hysterectomy:** 11.6% if done for prolapse vs 1.8% for other benign disease.
- **Extra risk factors:** large baby, Asian ethnicity, connective tissue disorder, post-menopause.
- **POP-Q stages:** 0 none; I inside vagina; II up to hymen; III beyond hymen; IV complete eversion.
- **Integral theory (Petros):** fetal head damages pelvic floor levels → SUI, cystocele, apical prolapse, rectocele.
- **Compartments:** anterior (cystocele), posterior (rectocele), central (uterine/vault/enterocele) + perineal defect.
- **Paravaginal repair:** best robotic/laparoscopic.
- **Green-top (RCOG/BSUG):** no routine pre-op UDS for VP.
- **Video-UDS:** not needed in VP (basic UDS enough).
- **Pessary in stage III/IV:** high spontaneous expulsion.
- **SCP mesh:** monofilament, macroporous, polypropylene, inverted Y.
- **Halban:** successive sagittal sutures between USLs; **Moschowitz:** concentric purse-strings → both obliterate cul-de-sac.
- **HUSLS:** vault to intermediate USL, intraperitoneal (extraperitoneal if adhesions).
- **SSLS:** unilateral usually sufficient.
- **Recurrence prevention:** fix posterior arm of Y mesh to perineal body; correct large levator hiatus vaginally.

## Ch 6 — Nocturia (book pp. 472–475)

- **Nocturia:** linked to early mortality (poor sleep).
- **NP (PS definitions):** >0.9 ml/min (≈54 ml/h), >6.4 ml/kg; NPI >0.2/0.33.
- **MVV:** rough estimate of functional bladder capacity.
- **α-blocker choice:** silodosin or tamsulosin (no α-blocker proven better for nocturia).
- **Antimuscarinics/β3:** no role with NP or without OAB.
- **HTN and nocturia:** black men 35–49 y → uncontrolled HTN independent determinant; non-dipping → pressure natriuresis.
- **OSA:** ↑ right atrial pressure → ↑ ANP → natriuresis.
- **Desmopressin:** V2 receptors in collecting duct; formulation melt/ODT.
- **NP case:** 900 of 1800 ml (50%) passed 10 pm–6 am.

## Ch 7 — Neurogenic LUTS in a Girl with Anorectal Malformation (book pp. 476–481)

- **ESRD:** up to 6.4% in complex ARM subtypes.
- **Spinal anomalies in ARM:** hemivertebra, sacral agenesis, tethered cord, myelomeningocele.
- **Negative predictors of bowel improvement:** spinal cord malformation, neurogenic bladder, complex fistula.
- **Associated urological anomalies:** HN, VUR, solitary kidney, ectopic/pelvic kidney, horseshoe/crossed fused, duplex, hypospadias, UDT.
- **Genitogram:** level of confluence; EUA → common channel + urethral length.
- **UDS patterns:** UMN (DO, poor compliance, DSD, high LPP); LMN (large atonic bladder); mixed.
- **Overall incontinence in ARM:** 10–25%.
- **Long-term outcome factors (4):** intrinsic renal/bladder anomalies, sacral anomalies, ARM surgery, cord tethering.
- **DO incontinence:** SNS promising.

## Ch 8 — Spina Bifida with Hydronephrosis Refractory Storage (book pp. 482–486)

- **Botox technique:** 1 ml (≈6.7 U) per site; trigone-including possibly superior, same safety.
- **Paediatric dose:** 200 U max, ≤6 U/kg.
- **SR in SB (12 series, n = 293):** continence 32–100%; MCC ↑ 27–162%; max Pdet ↓ 32–54%; compliance ↑ 28–176%.
- **Adult SB series:** 125 patients, 561 injections → UI resolution 73.5%.
- **Paraparesis:** 0.005%, resolves 4–6 weeks; other AEs constipation, flu-like.
- **Augmentation types:** autoaugmentation (vesicomyotomy), ureterocystoplasty, ileo/colocystoplasty, gastrocystoplasty, seromuscular, tissue-engineered.
- **Pdet at capacity after ileocystoplasty:** 65 → 19 cmH2O.
- **Metabolic abnormalities after augmentation:** 3%.
- **Ileal patch:** feasible even in CKD 3–4 in some studies.

## Ch 9 — Spinal Cord Injury (Cervical) in Male (book pp. 487–492)

- **NLUTD:** preferred over "neurogenic bladder".
- **SCI complications:** recurrent UTI, stricture, calculi, HN, renal failure.
- **IC catheter types:** latex/non-latex, hydrophilic, single/multiple use, antibacterial.
- **SPC indications (extra):** fistula, recurrent urethral catheter obstruction, difficult insertion.
- **Video-UDS without fluoroscopy:** add MCU.
- **DSD types (Blaivas):** 1 relaxes after contraction; 2 clonic; 3 continuous (crescendo–decrescendo).
- **AD extra features:** respiratory distress/bronchospasm, fear of death; extra triggers haemorrhoids.
- **First-line antimuscarinics in SCI:** tolterodine, darifenacin, solifenacin.

## Ch 12 — Parkinsonism with Male LUTS (book pp. 502–506)

- **PD:** substantia nigra dopamine loss; triad rigidity, tremor, bradykinesia.
- **Mimics:** MSA, progressive supranuclear palsy, Lewy body dementia.
- **LUTS prevalence in PD:** 1/3 to 2/3; storage symptoms 1/2 to 3/4.
- **MSA pathology:** diffuse gliosis; parasympathetic + Onuf's nucleus.
- **Extra PD vs MSA rows:** UI less common vs at onset; retention rare vs common; DO more pronounced vs less dominant.
- **PD UDS:** early sensation/reduced capacity 46%; acontractility 16%; DO + underactivity 9%.
- **IPSS drawbacks:** no UUI question, no bother per symptom.
- **Case VUDS:** DCI 74, BOOI 46.

## Ch 13 — Lower Urinary Tract Symptoms in a Young Male (<40 years) (book pp. 507–512)

- **"LUTS":** term adopted mid-1990s, replaced "prostatism".
- **Epidemiology:** IPSS >7 in 2% (18–29 y) vs 12% (40–49 y); another survey 5% (20s) → 15% (40s).
- **Associations:** DM, HTN, obesity, alcohol, inactivity.
- **Drugs causing LUTS:** antiepileptics, anxiolytics, antidepressants.
- **IPSS:** 8 items; excludes UI and pain.
- **De novo renal failure in LUTS:** <1%.
- **TUIP:** procedure of choice for prostate <30 g.
- **Unilateral incision:** ↓ retrograde ejaculation.

## Ch 14 — Voiding Difficulty in a Middle-aged Female (book pp. 513–521)

- **Pelvic floor tenderness scale:** 0 none; 1 comfortable pressure; 2 uncomfortable/slight pain; 3 moderate, ↑ with contraction; 4 severe, cannot contract.
- **PERFECT:** Laycock & Jerwood.
- **Kuo:** 1605 women → VD cannot be diagnosed on symptoms; **Lowenstein:** PVR correlates poorly with symptoms.
- **VQI:** based on von Garrelts' corrected Qmax; sensitivity 90.5%/95.4%, specificity 88.9%.
- **Liverpool nomogram:** Caucasian, non-specific in Indians.
- **Female BOO cut-offs:** PdetQmax 20–50 with Qmax 12–15.
- **Solomon–Greenwell nomogram:** 647 women.
- **DU (ICS) definition:** reduced strength/duration → prolonged/incomplete emptying; no numbers.
- **PIP1:** normal 41.6 ± 10.3 vs DU 23.7 ± 9.9.
- **k value (Valentini–Besson–Nelson):** normal 0.43 ± 0.22 vs DU 0.04 ± 0.17.
- **α-blocker meta-analysis (6 RCTs):** IPSS −4.08, QoL −2.1; tamsulosin most studied, then terazosin.
- **Christoffersen:** tadalafil 40 mg ↓ urethral closure pressure (24 volunteers); **Datta RCT:** sildenafil 100 mg = placebo in Fowler's.
- **Xu RCT:** baclofen in 60 women with DV → ↓ voids, ↓ EMG.
- **Tizanidine:** central α2 agonist; El-Hefnawy RCT → better than doxazosin in children with DV.
- **Lazaros:** 48 women, PFMT 6 months → ↓ UTI, ↓ PVR; **Koh:** 60 women, alfuzosin = magnetic stimulation.
- **Zhang BNI (84 women):** IPSS 22.9 → 7.9; Qmax 9.75 → 18.79; 3 VVF (5 + 7 o'clock), 4 SUI.
- **Kao (138 women) sphincter BoNT:** improvement 56% DU, 74% PFD; **Jiang RCT (62):** BoNT = saline.
- **SNM:** success sustained at 10 y.

## Ch 15 — Voiding Dysfunction: Female Urethral Stricture Disease (book pp. 522–527)

- **FUS calibre thresholds:** <10 Fr to <20 Fr in literature.
- **Aetiology:** idiopathic 48.5%, iatrogenic 24.1%, traumatic 16.4%.
- **Vulval dermatoses:** lichen sclerosus, lichen planus, atrophy.
- **Uroflow fractionated:** → DU.
- **Plateau detrusor pressure on voiding:** suggests DV in females.
- **Dilatation:** prior instrumentation 26.6% vs none 75.1%; on-demand > intermittent.
- **Urethrotomy:** one study → improvement 80%.
- **Flaps:** vaginal (best vascularised, lowest morbidity) or labial; U- or C-shaped inlay.
- **Future:** dynamic transvaginal voiding USG, tissue engineering, drug-coated balloon.

## Ch 16 — Bladder Pain Syndrome: Non-Hunner's Lesion (book pp. 528–531)

- **USA prevalence:** 3.3–7.9 million women ≥18 y.
- **Aetiology theories:** transmural inflammation, mast cells, GAG depletion.
- **UDS findings:** small capacity, normal compliance, painful, sometimes DO.
- **Paracetamol dose:** 500–650 mg BD.
- **Other oral agents:** flavoxate, cimetidine, cyclosporine.
- **Desmopressin:** if nocturia main bother.
- **DMSO AE:** lens opacification (animals).
- **Refractory:** epidural pain block (last resort); supratrigonal cystectomy leaves trigone.

## Ch 17 — Bladder Pain Syndrome: Hunner Lesion (book pp. 532–536)

- **Skene (1887):** first used "interstitial cystitis".
- **Hunner (1915):** "ulcer" at bladder dome.
- **Messing & Stamey:** glomerulations on second distension → "non-classic IC".
- **NIDDK criteria:** 1987, modified 1990 **[⚠ Book: revised criteria from 1988 workshop, published 1990]**.
- **ESSIC confusables (extra):** *Chlamydia*, *Ureaplasma*, *Mycoplasma*, *Corynebacterium urealyticum*, *Candida*, HSV, HPV; tiaprofenic acid; BNO, lower ureteric stone; urogenital prolapse, vaginal candidiasis; cervical/uterine/ovarian cancer; retention, OAB; prostate cancer, BPO, prostatitis; pudendal entrapment, PFM pain.
- **HL prevalence:** 3.5–56%; Indian series 23%.
- **Histology:** lamina propria exudate; neutrophils, lymphocytes, plasma cells, mast cells, lymphoid aggregates; detrusor mast cells.
- **Oral PPS:** ≈6% excreted in urine; nothing to eat 2 h before; response over 10–12 weeks.
- **Intravesical PPS:** DCGI-approved; 200 mg in 30 ml vial.
- **Hydroxyzine:** mast cell stabiliser.

## Ch 20 — Urethral Diverticulum (book pp. 546–550)

- **Dyspareunia:** 60%.
- **Pathogenesis:** periurethral gland infection → duct obstruction → cyst → ruptures into urethra.
- **Location:** mid/distal urethra.
- **Gartner duct cyst:** mesonephric (Wolffian) remnant; **Bartholin:** greater vestibular glands.
- **Urethroscopy:** no short-beak scope → VIU sheath.
- **Spence–Duckett:** may cause vaginal voiding.
- **Recurrent UTI after repair:** 0–31%.

# 5. Andrology

## Ch 1 — Unconsummated Marriage (book pp. 553–557)

- **GPPPD:** merges dyspareunia + vaginismus.
- **Vaginismus types:** primary (never painless intercourse) vs secondary.
- **Pacik questionnaire:** pain score 1/5/10 and anxiety 1–10 for tampon, Q-tip, finger, gynae exam, dilators, intercourse (tip/partial/full).
- **Pacik 5 visceral signs:** palpitations, hyperventilation, sweating, trembling, screaming, nausea, desire to attack doctor.
- **Mechanical vaginal tightness:** thick/septate hymen, vestibular inflammation.
- **Table 1.1 UC series:**

| Study | Duration | Main cause | Country |
|---|---|---|---|
| Blazer | 8 y | Bride's fear of pain | USA |
| Bramley | 4.2 y | Vaginismus | England/Wales |
| Ozdemir | 2.8 y | Vaginismus | Turkey |
| Zargooshi | 137 days | Vaginismus | Iran |
| Fageeh | 1 y | Vaginismus | Saudi Arabia |
| Ghanem | 4 days–3 y | Psychogenic ED + vaginismus | Egypt |
| Zahran | 46 days | Penile curvature | Egypt |
| Shamloul | 180 days | Psychogenic ED | Egypt |
| Michetti | 5.2 y | Psychogenic ED, PE, vaginismus | Italy |

- **Poor prognosis:** late presentation, low motivation, fertility as only motive.

## Ch 2 — Premarital Anxiety (book pp. 558–561)

- **ED <40 y organic:** 15–20%.
- **Table 2.1 extras:** psychosexual problems precede ED (psychogenic) vs new onset (organic); occurrence some vs most occasions.
- **Hormones:** total T ± oestradiol, prolactin.
- **Psychotherapy:** combined sex therapy + psychoanalytic; assertiveness training.

## Ch 3 — Acquired Premature Ejaculation (book pp. 562–566)

- **Acquired PE prevalence:** ≈4% of sexually active men.
- **Table 3.1:** strong → chronic/acute prostatitis, CPPS, hyperthyroidism, HSDD, ED, partner dysfunction, alexithymia; weak → circumcision, varicocele, hypoprolactinaemia, high T, anxiety, social phobia.
- **Dapoxetine:** peak 1–2 h.
- **Paroxetine:** peak 4–8 h, t½ 21 h; on demand 3–6 h before; serious AEs hypomania, upper GI bleed.
- **PDE5i in PE:** ↑ NO/cGMP in medial preoptic area → ↓ sympathetic tone.
- **Topical (low evidence):** dyclonine–alprostadil, Severance secret cream.
- **Semans:** stop–start 1956; **Masters–Johnson:** squeeze 1970.
- **HA glans:** glans necrosis, fibrosis; **SRDN:** irreversible.
- **PTNS:** inhibits emission (T12–L1) and expulsion (S2–S4).
- **Investigational:** GSK557296 (oxytocin antagonist), GSK958108 (5-HT1A antagonist), DA-8031 (SSRI), modafinil.

## Ch 4 — Lifelong Premature Ejaculation (book pp. 567–571)

- **ISSM definition:** 2014; DSM-5 2013.
- **Pathophysiology:** familial/genetic; ↓ central 5-HT, ↑ 5-HT1A, ↓ 5-HT2C function; more dorsal penile nerves.
- **Tramadol:** μ-opioid + SNRI; IELT 2.4–12.6×.
- **Dapoxetine:** fewest drug interactions.
- **Spray:** lidocaine 7.5 mg + prilocaine 2.5 mg.
- **HA glans augmentation:** IELT 2.4–4.5×, lasts 4–5 y.
- **BoNT-A:** rats only.
- **Newer ablation:** cryo/RF dorsal nerve ablation.

## Ch 5 — Anejaculation (book pp. 572–576)

- **PVS:** first reported 1970s; SCI 70% from 653 trials.
- **Anorgasmic:** situational (periovulatory, partner-specific) vs global (delayed ejaculation).
- **Anejaculation vs anorgasmia:** anorgasmia in both sexes, primary vs secondary; men may still ejaculate.
- **Evaluation extras:** EMG pelvic floor; USG prostate, SVs, ejaculatory ducts.
- **EEJ:** ≈30 min; risks rectal bleeding, infection, nerve damage.
- **Drugs:** sympathomimetics, cholinergic agents, dopamine agonists (nausea, dizziness).

## Ch 6 — Peyronie's Disease (book pp. 577–581)

- **Prevalence:** 3–9% of men, 40–60 y.
- **Aetiology:** abnormal healing of microtrauma in predisposed men.
- **Associations:** Ledderhose, tympanosclerosis, dyslipidaemia, HTN, low T, arterial disease.
- **Natural history series:** Mulhall.
- **16-dot plication:** Baskin & Lue 1998.
- **Yachia:** Lemberger/Yachia; Heineke–Mikulicz principle.
- **Other grafts:** Pelvicol (porcine dermis), TachoSil (collagen fleece).
- **Plication:** shortening affecting intercourse 5–11.9%; knots interfering 0–10%.
- **Incisions:** ventral raphe, dorsal inversion, penoscrotal.

## Ch 7 — Retrograde Ejaculation (book pp. 582–585)

- **RE share of male infertility:** 0.3–2%.
- **Reflex arc:** pudendal sensory → Onuf's nucleus + T10–L2 interneurons.
- **Efficacy:** sympathomimetics ≤28%; antimuscarinics 22%; combination 39%.
- **Pseudoephedrine:** alt. 120 mg BD.
- **Bladder neck surgery:** V-Y plasty (Abrahams); Young–Dees (Middleton and Urry).
- **Full-bladder method:** Baker's buffer.

## Ch 8 — Penile Fracture (book pp. 586–590)

- **Incidence:** ≈1 in 175,000 men/year (USA).
- **Positions:** woman-on-top, doggy style.
- **Conservative:** most resolve 4–6 weeks; uses fibrinolytics too.
- **Approaches:** circumcoronal (Zargooshi; Miller & McAninch); dorsal slit; penoscrotal; artificial erection (papaverine/alprostadil).

## Ch 9 — Priapism (book pp. 591–600)

- **Other causes:** multiple myeloma, fat embolism; rabies, malaria; amyloidosis, Fabry, gout; syphilis, cauda equina, autonomic neuropathy; GnRH; PGE1, papaverine.
- **Neoplastic:** prostate, urethra, testis, bladder, rectum, lung, kidney.
- **SCD mechanism:** NOS + ROCK signalling, NADPH oxidase stress; testosterone deficiency not a risk factor.
- **Table 9.1 extra:** recent intracorporal injection "sometimes" in both.
- **Mixed venous gas:** pO2 40, pCO2 50, pH 7.35.
- **Ketoconazole:** 200 mg TDS × 6–8 weeks.
- **Oral sympathomimetics:** etilefrine, pseudoephedrine, metaraminol, phenylpropanolamine, terbutaline.
- **Phenylephrine:** 5 injections safe in most; alternatives etilephrine, ephedrine, NE, epinephrine.
- **Shunt history:**

| Shunt | Year |
|---|---|
| Ebbehoj | 1974 |
| Winter | 1976 |
| T shunt (Brant) | 2009 |
| Al-Ghorab | 1983 |
| Corporal snake (Burnett & Pierorazio) | 2009 |
| T + snake (Zacharakis) | 2014 |
| Quackels | 1964 |
| Sacher | 1972 |
| Grayhack | 1964 |
| Barry | 1976 |

- **Shunt complications (extra):** pulmonary embolism, oedema, haematoma.

## Ch 10 — Andropause (book pp. 601–603)

- **Synonyms:** male climacteric, ADAM, PADAM.
- **DHEA:** by 50 y <30% of young levels.
- **Binding:** albumin (low affinity, high capacity) vs SHBG (high affinity, low capacity).
- **Diagnosis:** GC/mass spectrometry preferred.
- **Oral TU:** 40 mg caps; bioavailability 6.83%; not hepatotoxic.
- **Mixed esters:** propionate, decanoate, phenylpropionate, isocaproate; peak 72 h.
- **Caution:** epilepsy, migraine.
- **Annual tests:** calcium, LFT, lipids; BMD optional.
- **Prostate:** TRT ↑ central zone volume to age-normal.

## Ch 11 — Post-Radical Prostatectomy Erectile Dysfunction (book pp. 604–608)

- **Post-RP ED:** 19–78%; 78–87% at 2–15 y; EF returns ≈20–30%.
- **Sildenafil vs tadalafil:** sildenafil more efficient, more AEs.
- **Alprostadil drop-out:** up to 11% (twice weekly).
- **Tewari grade 1:** plane between pseudocapsule and periprostatic veins.
- **Nerve grafts:** sural/genitofemoral; amnion–chorion wrap.
- **Prosthesis use post-RP:** 0.8–1.9%; ≈22% of implants worldwide.
- **Malleable models:** Tactra, Spectra, Shah, Zephyr ZSI 100, Genesis; **3-piece:** AMS 700 CX/CXR/LGX, Titan, Rigicon Infla 10X, ZSI 475.
- **Trifecta:** oncology, continence, potency.

# 6. Male Infertility

## Ch 1 — Oligospermia (book pp. 611–616)

- **PS confirmation rule:** 2 samples 1 week apart (vs book ≥4 weeks).
- **Index case SA:** 10 million/ml, PR 30% (= WHO 6th lower limit 30%, borderline), 3% normal forms.
- **HPG axis:** FSH → Sertoli → spermatogenesis; LH → Leydig → testosterone; prolactin inhibits GnRH.
- **Anabolic steroids/androgens:** long-lasting suppression of spermatogenesis.
- **Punab series (1737 pts) — causes of low count:** idiopathic 60%, congenital 10.7%, genetic 7.8%, testicular 6.5%, seminal tract 6.0%, sexual dysfunction 4.4%, oncological 3.4%, secondary hypogonadism 1.3%.
- **Obesity meta-analysis:** >13,000 men → overweight/obese ↑ oligozoospermia risk; epigenetic impact too.
- **Table 1.1 mechanisms:** ketoconazole, spironolactone, flutamide → inhibit T synthesis/binding; 5-ARI → block DHT; antipsychotics (risperidone, chlorpromazine) → ↑ PRL; cannabinoids (THC) → anti-motility; citalopram, chemo (cisplatin, cyclophosphamide, vinblastine, methotrexate) → direct spermatogenic damage; steroids → suppress hypothalamus + gonadotropins.
- **Scrotal USG purpose (EAA):** exclude cancer/microlithiasis, confirm clinical varicocele, suspected obstruction (low-quality evidence).
- **PS:** FSH >2× normal = primary testicular failure.
- **Hyperprolactinaemia:** ≥1.5× normal independently suppresses HPG axis. Thyroid not routine (PS: baseline thyroid).
- **Lifestyle trivia:** stress → ↓ progressive motility; cell phones no impact (PS: 800–900 MHz ↓ motility, viability); finasteride <1 mg/day (hair loss) not harmful.
- **Toxins:** lead, heavy metals, pesticides, oil and gas extraction → ↓ production; phthalates (personal care products, enteric-coated drugs) → ↓ motility, concentration.
- **Antioxidants used:** zinc, folic acid, vitamins C and E, CoQ10, selenium, carnitine, NAC.
- **Showell Cochrane:** 48 RCTs, 4179 men → low-quality evidence ↑ pregnancy.
- **Empiric start:** clomiphene + antioxidants × 2–3 months, then reassess.
- **SERMs:** not FDA approved; clomiphene blocks oestrogen feedback at pituitary; 2019 systematic review (clomiphene or tamoxifen vs placebo) → ↑ gonadotropins/T, morphology, pregnancy.
- **Aromatase inhibitors:** obese men have ↑ aromatase; AI → ↑ FSH + intratesticular/serum T.
- **FSH meta-analysis (subgroup):** OR 4.5 (CI 2.17–9.33, p <0.001) for pregnancy; limits — not FDA approved, costly, FSH-receptor polymorphism dependent.
- **hCG:** response after 3–6 months; adults can use without FSH.
- **Shorter abstinence** may ↓ DNA damage. AUA/ASRM: no prospective data on DFI changing management.
- **DFI indications:** planning ART, ART vs natural, IUI considered.
- **ROS imbalance** in ≈50% of male infertility → lipid peroxidation → ↓ motility + acrosome reaction.
- **IUI** needs ≥3–5 million motile sperm inseminated; IUI = initial ART.
- **Sperm selection in oligospermia:** morphology, electrophoresis, zona binding.
- **Flowchart 1.1:** FSH/LH high → also testicular injury, autoimmune disease; LH + T normal, FSH normal/high → idiopathic, medication, genetic testing.

## Ch 2 — Asthenozoospermia (book pp. 617–626)

- **Index case:** 36 y obese diabetic IT professional; 16 million/ml, PR 10%, 3% normal.
- **Diet causes:** prepared meat, fatty dairy, excess coffee, sweet drinks; mental stress, sleep disorders; alkylating chemo.
- **Uncommon genetic causes:** immotile cilia, CF, PCKD, AKAP3, AKAP4, AXDN1, DNAH1/2/6/8.
- **GCNIS** **[⚠ Book: printed "Gonadal cell neoplasia-in-situ" — should be germ cell neoplasia in situ]**.
- **History extras (Table 2.2):** hormonal contraception, prior pregnancies, IUI/IVF, recurrent chest infections, TB. Exam: epididymis full/flat **[⚠ Book: printed "full/fat"]**. Doppler: testis size, epididymal head size, varicocele.
- **Investigation abstinence** **[⚠ Book: table says SA 1–2 days abstinence; text — 1st 2–7 days, 2nd 1–2 days]**. PS: 2–5 days.
- **Ancillary:** prolactin; MRI pelvis + scrotum if Doppler difficult/TRUS equivocal; urine R/E, C/S, USG KUB.
- **Algorithm timings:** hormonal → SA + HP monthly × 3 months; varicocele with OATS → SA 3-monthly up to 6–12 months; infection → SA after 1–2 months.
- **Antioxidants used:** vitamins A, C, E, carnitine, NAC, CoQ10, lycopene, zinc, selenium, folic acid; duration 1–12 months; no improvement by 3 months → stop.
- **Fig 2.1 antioxidant sites:** NAC, folic acid → DNA damage/protamination; lycopene → lipid peroxidation/DNA; vitamins C, E, B1 → concentration; L-arginine → vitality; acetyl-L-carnitine → chromatin + motility; L-carnitine, CoQ10, molybdenum → motility; zinc, selenium → motility + morphology.
- **Varicocele repair indication (AUA/ASRM + EAU):** infertility + ≥1 abnormal parameter. Other predictors: infertility duration, couple age, severe semen abnormality.
- **DFI + ROS before VR** for RPL → repeat at 3 months.
- **Infection:** antibiotics 3–4 weeks by antibiogram → SA after 6–8 weeks. GUTB cryopreservation reason → epididymal fibrosis.
- **PCD suspicion:** normo/oligozoospermia + severe/absolute AZS, acceptable morphology + vitality, normal hormones, recurrent chest infections → ICSI with ejaculated (rarely testicular) sperm.
- **Flagellum:** axonemal + peri-axonemal; 4 regions — connecting piece, midpiece, principal piece, end piece.
- **MMAF** = multiple morphological abnormalities of the flagella.
- **Fig 2.2 protein groups:** mitochondrial (SMCP, PHGPx, SDHA); annulus (SEPT1, 2, 4, 7, 12); ODF (ODF1–4, SPAG2/4/5); fibrous sheath (AKAP3/4, FSIP1, TAKAP-80, GAPDS, FS39, GSTM5); radial spokes (DNAJB13, RSPH1/3/6A/9); central pair (SPEF2, HYDIN, CFAP221, CFAP54, SPAG6/16/17, PCDP1); dynein arms (DNAH1/5/6/8/9/11, DNAI1/2, DNAAF1–3/5, ZMYND10, LRRC6 …).

| Structure (Table 2.3) | Genes |
|---|---|
| ODA + IDA (MMAF) | DNAH1, 2, 6, 8, 17, CFAP70, CFAP43, CFAP44 |
| Radial spokes + central pair | CFAP251, CFAP91, CFAP65, CFAP58, SPEF2 |
| Fibrous sheath | AKAP3, AKAP4, FSIP2 |
| Centrosome | CEP135, DZIP1 |
| Axoneme/midpiece | TTC21A, TTC29, CFAP69, QRICH2, AK7, ARMC2 |
| Annulus | Septins 1, 4, 6, 7, 12; SLC26A8, CYP24A1, DNAJB13 |
| Mitochondria | mtDNA 4977 bp deletion, COIII, ND4 |
| Soluble adenylyl cyclase (cAMP/PKA) | ADCY10 |
| CatSper channels (Ca²⁺ influx) | CATSPER1, 2, E |
| PCD (syndromic) | DNAAF1–6, ZMYND10, LRRC6, DNAH5, 9, DNAI1, 2, CCDC39, CCDC40, RSPH1/3/4A/9, SPAG6, HYDIN, GAS2L2 |
| ADPKD | PKD1, PKD2 |
| Retinal ciliopathy | TILLS **[⚠ Book: unclear]**, ARL2BP |

- **Annulus septins** **[⚠ Book: Table lists 1, 4, 6, 7, 12; Fig 2.2 lists SEPT1, 2, 4, 7, 12]**.
- **Case flowchart:** IVF ± IMSI if genetics negative + idiopathic; repeat SA up to 3–6 months (1–2 spermatogenic cycles).
- **WHO 6th:** no vitality test needed if ≥40% motile.
- **Necrozoospermia incidence:** 0.2–0.4% of male infertility; same causes as AZS, more severe. Vitality stain: eosin–nigrosin or eosin-Y.
- **Abbreviations:** STFT = sperm tail flexibility test; LAISS = laser-assisted immotile sperm selection; MACS = magnetic-activated cell sorting; IMSI = intracytoplasmic morphologically selected sperm injection **[⚠ Book: printed "instillation"]**.
- **NZS ICSI** with ejaculated sperm ± MACS ± IMSI; ± cryopreservation.
- **IUI:** post-wash motility more significant.

## Ch 3 — Oligoasthenoteratozoospermia (book pp. 627–631)

- **Index case:** 100 million/ml, PR 34%, 0% normal forms; wife 24 y normal.
- **Normal-sperm criteria** derived from sperm recovered from endocervical mucus + zona pellucida surface.
- **WHO 5th:** <4% normal = abnormal.
- **Abnormal sperm** → ↑ DNA fragmentation, immature chromatin, aneuploidy.
- **Polymorphic** (commoner) vs **monomorphic** (very poor fertilisation). **Macrozoospermia:** large irregular heads + multiple flagella.
- **Head:** ≤2 small vacuoles, ≤1/5 of head; none post-acrosomal. Ranges: length 3.7–4.7 µm; width 2.5–3.2 µm; L:W 1.3–1.8.
- **Midpiece:** 4 µm (3.3–5.2) × 0.6 µm (0.5–0.7). **Principal piece:** ≈10× head length (≈45 µm).
- **Round head** = L:W <1.5 **[⚠ Book: overlaps normal range 1.3–1.8]**. Other head defects: amorphous, pyriform, double; vacuoles >1/5 head.
- **Excess residual cytoplasm** >1/3 head size.
- **TZI (Menkveld 2001):** total abnormalities ÷ abnormal sperm; range 1–4; 2 decimals.
- **MAI:** all head/midpiece/principal-piece anomalies (no residue) ÷ abnormal sperm; David's classification modified by Auger + Eustache 2000.
- **SDI:** defects ÷ all sperm (normal + abnormal).
- **Antioxidants for morphology:** vitamin E, NAC, lycopene, zinc, selenium.
- **WHO 5th algorithm:** abnormal morphology + abnormal count/motility or female factor → IVF/ICSI; otherwise IUI/natural.
- **Diff-Quik** acceptable stain. Use ocular micrometer.
- **MSOME:** inverted microscope + differential interference contrast.

## Ch 5 — Non-Obstructive Azoospermia (book pp. 640–643)

- **Index case:** volume 2 ml, fructose +, FSH 15.1, testes 12 cc → primary testicular failure.
- **Categories:** hypogonadotropic, hypergonadotropic, eugonadotropic.
- **Pre-testicular congenital:** Kallmann, isolated LH/FSH deficiency, Prader-Willi, Bardet-Biedl, cerebellar ataxia; acquired — pituitary tumour/infarct, radiation, haemochromatosis, sickle cell **[⚠ Book: printed "blood dyscrasias like hemochromatosis"]**.
- **Testicular causes:** bilateral orchitis/torsion/infarction, gonadotoxins, bilateral UDT, renal/liver failure.
- **USG:** dysgenesis (inhomogeneous, microcalcification), tumour.
- **Karyotype:** sex chromosomal 4.2%, autosomal 1.5%. **Klinefelter microTESE SRR 30–70%.**
- **Gonadotropin reset:** ↓ FSH, improved Sertoli function.
- **Varicocele in NOA:** better chance with larger varicocele, reasonable ipsilateral testis.
- **Predictors variably correlated:** FSH, LH, inhibin B, AMH.
- **MicroTESE + ICSI success:** finding sperm, good morphology, embryo quality.
- **Redo microTESE insisted** → empiric gonadotropins first.

## Ch 6 — Failed IVF (book pp. 644–647)

- **Index case:** husband 39, wife 38; 3 IUI + 2 ICSI failed; total count 28 million; AMH 2.1 **[⚠ Book: printed "2.1 IU/L" — should be ng/mL]**; AFC 5 each side.
- **Fertilisation** **[⚠ Book: printed "acolyte" — should be oocyte]**.
- **History:** consanguinity, familial malformations, sibling infertility. **WES/WGS** research → genetic counselling.
- **Idiopathic high DFI** → lifestyle; testicular sperm has ↓ DNA fragmentation.
- **Obesity:** failure + loss ↑ as BMI 25 → 40.

| Term | Definition |
|---|---|
| Clinical pregnancy (ASRM) | Gestational sac on USG or histopathology |
| Biochemical pregnancy (Coulam) | ≥2 raised hCG, no sac on TVUS 2 weeks later |
| Miscarriage | Loss before viability (to 24 weeks) |
| Recurrent IVF failure | No pregnancy after 2–6 cycles with >10 high-grade embryos; or failure in ≥3 fresh cycles and/or ≥10 embryos |
| REPL | ≥2 losses before 10 weeks |

- **RPL prevalence:** ≈1–2% of women.
- **Female RPL risks:** age >40, smoking, BMI extremes, alcohol, APS, stress, chronic endometritis, caffeine, radiation.
- **Female RPL tests:** lupus anticoagulant, anticardiolipin, ANA, β2-glycoprotein I; 3D TVUS/hysteroscopy/HSG; POC karyotype; thrombophilia (factor V Leiden, prothrombin, MTHFR, protein C/S, antithrombin); NK cells.
- **Male RPL tests:** SDF, karyotype, OS. Sperm selection also **microfluidics**.
- **PGT-M** = monogenic; **PGT-SR** = structural rearrangements.
- **Unexplained RPL:** IVIG, vaginal progesterone, folic acid **[⚠ Book: printed "beneficial but may prevent RPL" — unclear]**, multivitamins.

## Ch 7 — Male Accessory Gland Infection and Infertility (book pp. 648–653)

- **Index case:** pus cells 8–10/HPF; culture → *Klebsiella*.
- **MAGI may include** orchitis; infection (tissue invasion) vs non-infectious inflammation — leukocytospermia in both.
- **Pathophysiology:** IL-6, IL-8, TNF-α → oxidative burst → ↓ acrosin activity, ↓ penetration, hyperviscosity.
- **STI organisms** also *M. hominis*. **E. coli** → prostatitis + epididymo-orchitis in 65–80%.
- **Markers extra:** SV — ascorbic acid, bicarbonate, prostaglandins; epididymis — glyceryl phosphoryl choline; prostate — pH. GGT **[⚠ Book: printed "c-glutamyl transpeptidase"]**.
- **WHO positive combos also:** 1 C + 1 A or B.
- **USG prostatitis:** asymmetry, hypo/hyperechoic areas, dilated periprostatic venous plexus.
- **USG vesiculitis:** asymmetry >2.5 mm (normal AP 7–14 mm); AP <7 mm; thickened/calcified epithelium; polycyclic areas with hyperechoic septa.
- **USG epididymitis:** multiple microcysts, altered echogenicity, large hydrocele.
- **Classification:** microbiological (bacterial vs abacterial); USG — uncomplicated (prostatitis) vs complicated (prostato-vesiculitis, prostato-vesiculo-epididymitis); pathological — hypertrophic-congestive (HCUF) vs fibro-sclerotic (FSUF).
- **Round cells** = leukocytes, immature germ cells, anucleate residual cytoplasm, epithelial cells, *Trichomonas*; ≥5/HPF ≈ ≥1 × 10⁶/ml; phase contrast + green filter.
- **WBC tests:** CD45 or CD53 immunocytochemistry; seminal granulocyte elastase; peroxidase (orthotoluidine). LCS does not predict positive culture.
- **Alternative culture prep:** shower, 10% povidone-iodine + 4% chlorhexidine; massage over acinar ectasia.
- **Tadalafil** may improve semen with coexisting sexual dysfunction. Steroids also an option.
- **Acute bacterial prostatitis:** aminoglycoside + 2nd-gen cephalosporin or amoxicillin.
- **Epididymitis (book):** tetracycline "gold standard" if no STD; cephalosporin if STD **[⚠ Book: oversimplified]**.
- **U. urealyticum / NGU:** doxycycline 100 mg BD × 7 d; *C. trachomatis* azithromycin 1.0–1.5 g single dose; tinidazole 2 g alternative.
- **Chronic bacterial prostatitis alternatives:** doxycycline 100 mg BD × 10 d (*Chlamydia*/mycoplasma); azithromycin 500 mg OD × 3 weeks (*Chlamydia*); metronidazole 500 mg TDS × 14 d (*Trichomonas*).
- **Low eradication causes:** poor penetration, altered pharmacokinetics, resistance, calcification, microcolonies, biofilm.
- **ROS ↑ 25% → SDF ↑ 10%.**
- **3 DNA-damage mechanisms:** abortive apoptosis, abnormal chromatin packaging, ↑ OS.
- **MAGI → ↑ SDF** → ↓ pregnancy, ↑ miscarriage; some advise testicular sperm ICSI.

## Ch 8 — Obstructive Azoospermia (book pp. 654–657)

- **CBAVD prevalence:** 1:1000 men.
- **Index case:** volume 0.5 ml, FSH 4.5, wife AMH 3.3 **[⚠ Book: printed "3.3 U/L" — should be ng/mL]**.
- **Hormones:** LH, T, E2 only if small testes, ED or obesity.
- **Why identify OA:** intact spermatogenesis → better ART; correctable obstruction → natural conception possible.
- **Table 8.1:** NOA — habitus normal/reduced, may be obese; vas usually present; CBAVD FSH **[⚠ Book: cell left blank]**. Vasal block → epididymis full; CBAVD → empty or full.
- **CBAVD** = milder CF spectrum, AR. Husband negative → no significant CF risk.
- **Both major mutations:** advise against ICSI with husband's gametes, or PGT (embryo biopsy).
- **Post-PESA/TESA:** scrotal support, ice, analgesics.
- **VEA prognosis factors:** aetiology, epididymis (turgid, beaded, firm), vasal fluid.
- **Vasovasostomy results** depend on time since vasectomy, biopsy spermatogenesis, defect length.

## Ch 9 — Hypogonadotropic Hypogonadism and Infertility (book pp. 658–662)

- **Index case:** semen 0.7 ml, TT 110 ng/dl, FSH 0.4 → HH cut-offs: volume <1.5 ml, count <1 million/ml, TT <300, FSH <1.5 mIU/ml.
- **Congenital causes:** Kallmann, idiopathic secondary HH, Prader-Willi, Laurence-Moon, Moebius. Some say idiopathic secondary HH commoner than Kallmann.
- **Acquired extra:** pituitary surgery/trauma/infection/infiltration, hypothalamic tumour, hepatic steatosis/cirrhosis, CAD, progestins, GnRH analogues, older age.
- **Features:** normal stature + voice **[⚠ Book: true only for adult-onset; congenital → eunuchoid, high-pitched voice]**; gynaecomastia, thin hair, ↓ BMD, mild anaemia, hot flashes.
- **Free T, SHBG, albumin** of little value in HH; TT 300 lower limit = expert opinion.
- **MRI study:** 18.8% abnormal (microadenoma/empty sella), no surgery offered.
- **HH genetics:** >30 genes; AD, AR, X-linked, oligogenic; panel also CHD7, GNRHR, IL17RD, SOX10, TACR3.
- **T contraindicated** → suppresses intratesticular T + LH/FSH (contraceptive).
- **rFSH:** 75–150 IU SC 2–5×/week (special cases). HMG needed in prepubertal-onset HH (testes <4 ml).
- **GnRH pump:** abdominal SC; therapy only 4 months; cost/availability limit.
- **Prior gonadotropins** "prime" testis. Prior T: conflicting → TRT in young HH, switch to hCG when fertility wanted.
- **T normalises** in 1 week to ≥6 months; small testes need up to 24 months.
- **Spermatogenesis 84%; 69% of these >1.5 million/ml.**
- **ART also if** significant female factor; IUI needs good ovarian reserve.
- **Yilmazel:** 5/65 (7.7%) azoospermic after >2 y → micro-TESE sperm in 3/5.
- **Fahmy:** TESE success 11/15 (73%) after 6 months hCG + HMG.
- **Adherence poor** (depression) → counsel. Gynaecomastia → lowest hCG dose keeping T low-normal.

## Ch 10 — Klinefelter's Syndrome (book pp. 663–667)

- **Harry Klinefelter 1942:** 9 men — gynaecomastia, small testes, azoospermia.
- **Stigmata:** learning difficulties.
- **Karyotypes:** mosaic 46,XY/47,XXY, 48,XXXY, 48,XXYY, structurally abnormal X (47,X,iXq,Y).
- **Table 10.1 unmodifiable:** long legs, small testes, eunuchoid, tall, ↑ gonadotropins, azoospermia. Modifiable: sparse hair, female escutcheon, BMI/WHR, ↓ muscle, gynaecomastia, ↓ E2/T ratio, ↓ libido, ED, mood. Partially modifiable: ↓ BMD.
- **Origin of extra X:** maternal — non-disjunction meiosis I or II; paternal — meiosis I only (meiosis II error → XX/YY gametes → XXX/XYY).
- **Sciurano:** all Sertoli cells 47,XXY; germ-cell foci from spermatogonia that randomly lost extra X.
- **Testis size** (Urology notes: typically <4 ml); ± enzymatic digestion of samples.
- **SRR other studies 20–60%.** **Skewed-regression study:** 28.4% KS vs 22% non-KS NOA; higher T in successful group **[⚠ Book: summary says KS SRR lower than non-KS]**. SRR falls in 30s–40s.
- **Fresh preferred** (very few sperm), frozen gives equal fertilisation.
- **Levron (largest series):** 7/112 (6.3%) abnormal — 5 sex-chromosome, 2 autosomal **[⚠ Book: printed "two to chromosome.18" — unclear]**.
- **Staessen:** normal embryos 54% KS vs 77.2% controls.
- **Cryopreserved mTESE sperm:** euploidy 29/45 (64.4%).
- **Embryo biopsy** **[⚠ Book: printed "segmentation-sphere biopsy" — likely cleavage-stage]** → ↓ developmental potential, may ↑ abortion.
- **Y M Dennis Lo 1997:** fetal DNA in maternal plasma → NIPD (RhD, β-thalassaemia).
- **NICS:** DNA in spent blastocyst medium (Down, Turner, XYY, KS); less reliable in mosaics; genomic DNA in ≈90% of blastocoel fluid samples.
- **Index case:** testes 3 cc, FSH 21, T 220 ng/dl; age 25 y **[⚠ Book: scenario states 22 y]**.
- **Vitrification** best for trial mTESE cryopreservation.

# 7. Renal Transplant

## Ch 1 — Recipient for Kidney Transplant: Pre-transplant Evaluation (book pp. 671–679)

- **Dialysis types:** peritoneal (exchange across peritoneal membrane) vs haemodialysis (access + machine).
- **Donor types:** deceased (brain death or circulatory death) vs living (voluntary, healthy, usually family/close friend).
- **Absolute contraindication (exact wording):** severe chronic illness with expected survival <2 y; uncontrolled psychiatric illness impairing compliance/consent.
- **Proforma domains** also include general fitness + PAC (11 domains, a–k).
- **Screening (KDIGO 2020) extra rows:** HSV IgG; malaria → blood smear only if clinically indicated; EBV → VCA IgG or EBNA IgG; syphilis → confirmatory test if positive; TB = TST or IGRA (low-prevalence areas).
- **CMV IgG + VZV IgG** screening recommended in all.
- **Pneumococcal PCV13 → PPV23:** one PPV23 booster 5 y after previous PPV23.
- **Hepatitis B vaccine:** check anti-HBs, monitor annually, booster if <10 mIU/ml.
- **Hepatitis A:** check titres; if not immune → repeat series.
- **HPV:** males + females, age 9–45 y, if not previously given; no boosters.
- **Meningococcal ACYW conjugate:** indications travel to endemic area, prior/planned splenectomy, planned eculizumab; repeat 1 dose every 5 y if at risk. **MenB:** 1 dose if planned eculizumab.
- **Zoster subunit:** 2 doses at 0 and 2–6 months; benefit <50 y unknown; no boosters.
- **Zoster live:** 1 dose, age >50 + VZV IgG positive; no boosters.
- **HBV work-up:** AST/ALT + HBeAg (replication status); HBV patients → long-term patient + graft survival ↓ vs HBV-negative.
- **Malignancy waiting time history:** historically recurrence-free 2–5 y by tumour type. (Urology notes: ≈2 y; 3–5 y for high-risk; low-grade small RCC within 1 y.)
- **Malignancy screening extras:** further tests per risk factors (family history, smoking, IBD).
- **Table 1.4 extras:** Hodgkin and NHL identical — localised ≥2 y, regional 3–5 y, distant ≥5 y.
- **GI:** ADPKD → ↑ diverticulosis but screening same as general population; prophylactic cholecystectomy for asymptomatic stones controversial; acute pancreatitis + active IBD → delay till resolved.
- **Cardiac:** CKD = independent CVD risk factor; focus on CAD, LV dysfunction, PAD; high-risk tests include Holter; LV dysfunction common in CKD.
- **PAD:** symptomatic recurrent PAD → low post-transplant survival; iliac calcification ↑ with dialysis duration; risk factors DM, HTN, dyslipidaemia, smoking, CKD itself.
- **Fibrosed/atretic iliac vein consequences:** poor run-off, graft turgidity → haematuria, anastomotic bleeding, graft rupture.
- **Calcified iliac artery consequences:** difficult anastomosis (also ↓ perfusion, dissection, thrombosis, pseudoaneurysm).
- **LUT goals:** low-pressure storage, continence, complete emptying by natural voiding; children with dysfunctional voiding → RGU/MCU/UDS/cystoscopy.
- **Psychosocial extras:** financial stability, infection-safe practices; cognitive impairment → legal guardian/family consents.

## Ch 2 — Histocompatibility Testing in Renal Transplant (book pp. 680–687)

- **MHC region:** 3.6 million bp; most gene-dense region of genome; ≈224 gene loci.
- **HLA polymorphism:** >36,061 alleles; ≈10% of human genetic diversity.
- **Class II loci:** HLA-D = DP, DQ, DZ/DO, DR.
- **Class II APCs:** dendritic cells, Langerhans cells, macrophages, B cells, capillary endothelium.
- **Class III:** cytokines, complement factors, heat-shock proteins.
- **Evolution dates:** standard CDC 1969 (Fig 2.1); AHG-CDC 1970–1980; flow XM 1983; ELISA 1995; Luminex/virtual XM 2000s.
- **CDC:** lymphocyte-based biological assay; requires antibody binding + complement activation + cell damage.
- **CDC score 0:** not readable → invalid (technical).
- **CDC negative control** rules out non-complement-fixing antibodies/autoantibodies.
- **T−/B+ causes:** ≥1 class II DSA; no/low class I DSA; higher B-cell lysis; rituximab administration.
- **Table 2.3 (improving CDC):** washing removes anti-complementary factors; incubation 60 min serum + cells, 120 min complement → binds low-avidity antibodies; DTT reduces pentameric IgM to monomers; randomly selected HLA-typed panels reflect natural HLA distribution.
- **PRA:** panel = prevailing HLA antigens of the region; varies kit-to-kit/region; CDC-PRA inconsistent, non-specific.
- **cPRA:** uses HLA frequencies of ethnic populations; covers class I + II incl. donor unacceptable antigens.
- **Flow XM:** works with damaged cells; detects IgG, IgM, IgA isotypes via secondary antibody; optimal channel shift hard to standardise.
- **ELISA (Kao et al):** affinity-purified HLA class I from platelets as target; rapid ELISA 1990s; replaced by beads (tedious, cross-contamination).
- **Luminex:** single well detects class I and/or II IgG DSA; laser reader = LABScan3D (One Lambda); frozen donor lysate usable (no viability issue); doesn't cover full allele diversity.
- **Virtual XM:** usable at and after organ allocation; for sensitised and non-sensitised.
- **ABOi titres:** gel/card method; double dilution 1:1, 1:2, 1:4, 1:8, 1:16, 1:32…; done when ABO-compatible kidney unavailable.

## Ch 3 — Immunosuppression in Renal Transplant (book pp. 688–696)

- **ATG + basiliximab** = commonest induction agents (India + worldwide); induction not mandatory.
- **Daclizumab** = humanised anti-CD25 (basiliximab = chimeric).
- **Meta-analysis:** 9 RCTs, ATG vs basiliximab → no patient/graft survival difference.
- **ATG brand:** thymoglobulin (rATG, Genzyme-Sanofi), 25 mg vial; premedicate 30 min before infusion.
- **ATG side effects mechanism:** polyclonal → cross-reacts with other haematopoietic cells → anaemia, thrombocytopenia, leukopenia.
- **Table 3.4 rATG vs basiliximab extras:** infection 85.8% vs 75.2%; malignancy 5/141 (3.54%) vs 1/137 (0.73%).
- **Basiliximab:** otherwise free of major side effects.
- **Signal 2:** steroids act on cytokines/signal 2; sirolimus/everolimus block G1→S (cyclin/CDK).
- **Maintenance purpose:** maintain tolerance + prevent anti-HLA antibody formation.
- **CNI history:** backbone ≈30 y; cyclosporine from late 1970s; tacrolimus in renal transplant from 1997.
- **Table 3.6 extras:** volume overload; neurotoxicity = peripheral neuropathy; nephrotoxicity equal (+) for CsA and Tac.
- **MMF GI effects:** diarrhoea 1/3; vomiting 20%; more infection-prone than CNIs; MMF 500 mg tabs, EC-MPS 360 mg tabs.
- **MMF MoA:** reversible IMPDH inhibitor; antiproliferative on T + B cells; inhibits antibody formation.
- **USRDS:** ≈23% discharged without steroids.
- **Early steroid withdrawal RCTs (day 7):** comparable graft function at 1 y but ↑ BPAR.
- **mTOR MoA:** bind cytoplasmic FKBP → complex inhibits mTOR → G1→S block.
- **Sirolimus extras:** anti-atherogenic; promotes tolerance; ↓ chronic allograft nephropathy; ↓ fertility includes amenorrhoea, menorrhagia.
- **Banff borderline:** i1 = ≤25% interstitial inflammation; i2/i3 = >25%.
- **Banff III:** transmural arteritis and/or arterial fibrinoid change + medial smooth-muscle necrosis with lymphocytic inflammation.
- **ABMR treatment principles:** deplete DSA-producing B cells; remove DSA; prevent complement activation; ↓ endothelial injury.
- **Commonest ABMR regimen:** alternate-day PLEX → IVIG 100–200 mg/kg ± single-dose rituximab after last PLEX; observational study: PLEX + IVIG superior to PLEX alone.
- **Late ABMR:** plasmapheresis controversial; rituximab also needs severe active disease on biopsy.
- **Bortezomib** = proteasome inhibitor. **Eculizumab** = humanised anti-C5 mAb blocking MAC; not effective for C4d-negative active or chronic ABMR.

## Ch 4 — Recipient with Peripheral Vascular Disease (Atherosclerotic Vessels, Orthotopic Transplant) (book pp. 697–702)

- **X-ray KUB:** rough idea of calcification, especially internal iliac.
- **History:** CV risk factors include smoking/tobacco, DM, HTN.
- **Prosthetic graft enoxaparin dose** by Cockcroft–Gault GFR (cut-off 30 ml/min).
- **OKT history:** Gil-Vernet et al 1978 — retroperitoneal approach to splenic hilum via lumbotomy; originally for HTN from left renal artery stenosis.

**Table 4.1 — OKT series (rows not in condensed):**

| Author | Year | n | Indication | Result |
|---|---|---|---|---|
| Gil-Vernet | 1989 | 139 | Alternative to elective surgery | Vascular 2.8%, urinary 2.8%, graft loss 5% |
| Paduch | 2001 | 5 | Iliac atherosclerosis 3; retained bilateral iliac fossa grafts 2 | 100% (6 mo–5 y) |
| Rodrigues | 2004 | 4 | Bilateral CIA occlusion | 100% (9 days–14 mo) |
| Musquera | 2010 | 223 | Iliac atherosclerosis 41.7%; retained iliac fossa grafts 28.9%; elective 4.5% | Vascular 13/84, urinary 16/84 (19.1%); 1-y 86.4% |
| Hevia | 2014 | 9 | Unsuitable iliac 67%; LUT abnormality/diversion 33% | Early compl 33.3%, late 22.2%; 1-y 88.9% |
| Chan | 2019 | 3 | IVC thrombosis/stenosis | Early compl 100% (2 Clavien 2, 1 Clavien 3a) |
| Medina | 2022 | 21 | As above | Early compl 66.67% (23.81% Clavien 3b); 2 arterial thromboses + 1 hypoperfusion → graft nephrectomy; 12-mo 84.9% |

- **Musquera vascular complications** printed 9.6% **[⚠ Book: 13/84 = 15.5%, not 9.6%]**.
- **Atherosclerotic RAS prevalence:** 27% at autopsy.
- **FMD:** unknown aetiology; medium/small arteries; commoner in females <40 y; HTN = commonest manifestation; untreated may be asymptomatic.
- **FMD bilateral:** left kidney generally less affected.
- **RELIVE study details:** 8922 donors 1963–2007 (Minnesota, UAB, Mayo Rochester); FMD donors older + female; baseline eGFR 79 vs 88 ml/min/1.73 m² (p <0.001); mean follow-up 15.5 ± 8.9 y; HTN 22.2% vs 19.8%; proteinuria 20.6% vs 13.7%; CVD 13.3% vs 13.5%; no FMD donor reached eGFR <30 or ESRD.
- **Mayo study:** 2250 donors, 38 FMD (14 bilateral); at 16.6 y comparable BP + protein excretion; recipient outcomes comparable.
- **FMD acceptance:** written consent from donor + recipient.

## Ch 6 — Transplantation in Abnormal Urinary Tract (book pp. 709–720)

- **Kelly (1966):** first transplant into abnormal bladder, 12 y after first successful kidney transplant.
- **Valve bladder pathophysiology:** in-utero high pressure → detrusor hypertrophy + glomerular damage → dysplasia; polyuria + bladder insensitivity + incomplete emptying → decompensation (high-capacity atonic or hypercontractile) + high-grade VUR.
- **Overnight catheter drainage:** ≈8 h during sleep.
- **Mitrofanoff:** for poor CIC compliance with a sensate urethra; lap/robotic possible.
- **Ileum advantages:** easy to configure, abundant length, robust vascularity, good compliance, moderate mucus, fewer complications than stomach/colon. Majority prefer augmentation pre-transplant.
- **Prune belly incidence:** 1 in 29,000–40,000 live births.
- **PBS category II bladder:** unobstructed, 2–8× normal capacity; smooth thick wall; abnormal muscle:collagen ratio (EM: disorganised smooth muscle); ureters dilated, tortuous, redundant.
- **Low-capacity poor-compliance bladder:** transplant into it "doomed to fail".
- **AUS = treatment of choice** for low detrusor LPP incontinence; unaffordable → bladder neck closure + Mitrofanoff.
- **Video-UDS:** ideal but rarely available in India.
- **Gastrocystoplasty properties:** less permeable to urinary solutes, no chloride absorption, less mucus.
- **Extrapulmonary TB:** 20–25% of all TB; GUTB = 4% of extrapulmonary.
- **Primary VUR:** high grades associated with renal hypoplasia/dysplasia; another study → no benefit of surgical correction over prophylaxis.
- **Neglected urethral stricture → ESRD:** rare, usually non-oliguric.
- **Prostate size** does not correlate with symptoms or UDS-proven BOO.

## Ch 7 — Liver Disease in Kidney Transplant Recipient (book pp. 721–730)

- **HBV:** hepatotropic DNA virus, ≈8 genotypes. **HCV:** single-stranded RNA, Flavivirus, 6 genotypes.
- **CHB global burden:** 296 million; 820,000 deaths/y; >90% of viral-hepatitis deaths/disability from CHB + CHC. **[⚠ Book: printed "269 million" — WHO figure is 296 million]**
- **India HBV:** intermediate endemicity, 2–4% prevalence; 10–15% of global HBV pool; 40 million carriers; 15–25% develop cirrhosis.
- **Indian dialysis:** HBV spread via dialyser reuse, multidose heparin/iron vials; HCV 20–80%; another study HBV 3.4–4.3%.
- **Chronic HBV definition:** viral positivity + raised transaminases after 6 months. Dialysis-acquired infection → poor viral clearance.
- **HBV vaccine in dialysis:** 3–4 doses; protection 73–92%. No HCV vaccine because of high mutagenic potential.
- **HBV histology:** lymphocytic portal inflammation, interface hepatitis, spotty lobular inflammation, bridging/confluent necrosis.
- **Liver fibrosis scores:** Knodell, Ishak, METAVIR; biopsy used only if non-invasive tests inconclusive.
- **FibroScan:** range 2–75 kPa; normal 2–7; cut-off 17.6 kPa → NPV 92%; steatosis by CAP.
- **MELD (book):** creatinine, bilirubin, sodium, INR; used for deceased-donor allocation.
- **2013 US PHS guideline:** all living donor candidates tested for anti-HCV + HCV RNA (NAT).
- **HBsAg+ recipient:** pegylated interferon not used. Many reports of successful HBsAg+ donor → HBsAg− recipient.
- **SLKT numbers:** 777 SLKT in 2020 (OPTN). **First successful SLKT: Margreiter 1983.**
- **Irreversible kidney criteria:** interstitial fibrosis >30% with arteriosclerosis.
- **ESLD + AKI (OPTN 2017):** GFR ≤25 for >6 weeks documented every 7 days; or combination meeting 6-week duration.
- **Primary hyperoxaluria:** autosomal recessive; presents with multiple stones or early graft failure. **PH1:** LDH converts excess glyoxylate → oxalate; prevalence 1–3 per million. **PH2:** ESRD in 20–30%. **PH3:** early symptomatic nephrolithiasis in first months–years of life.
- **SLKT West vs Asia:** West deceased donors, moved sequential → simultaneous; Asia/India >90% living-related.
- **Fong et al (OPTN/UNOS 2002–2008):** 4275 cirrhotics in renal failure — 2774 LT alone vs 1501 SLKT → SLKT better 5-y graft + patient survival.
- **ATC 2017:** sequential liver–kidney equivalent to SLKT.
- **Lunsford et al (2004–2014):** 145 SLKT, 15 LT alone; 20% early graft loss.
- **Unek (Turkey, 2001–2009):** single living donor for both organs; 6 patients (5 PH1, 1 CHB); donors young females (median 27.5 y); right kidney after liver engraftment; mean operative time 591 min; hospital stay 11.4 days; all donors well.
- **Taiwan (different living donors):** 5 SLKT — 1 hyperacute renal rejection, 1 re-explored for bleeding, 1 biliary stenosis.
- **Living-donor cohort (2742):** 47 CKD 3–5 → 25 LT alone vs 22 SLKT → similar survival; 57% of LT-alone survivors stabilised renal function (creatinine 1.8 ± 0.6) → LT alone not inferior.
- **HBV drugs:** not genotype-specific; lamivudine, adefovir little used (resistance); HBIg almost abandoned; stopping → reactivation, decompensation.
- **Interferon for HCV:** 48 weeks → abandoned.
- **DAA class extras:** NS3/4A → simeprevir, telaprevir (resistance common → combination only); NS5A → pibrentasvir; NS5B → dasabuvir.

## Ch 8 — Vascular and Lymphatic Complications of Kidney Transplant (book pp. 731–744)

- **TRAS Doppler accuracy:** Doppler screening sensitivity 60–100%; PSV >2.5 m/s → sensitivity 70–80%, specificity 67–100%; combined criteria → specificity 87–100%.
- **TRAS physiology:** RAAS activation → Na/fluid retention → refractory HTN.
- **TRAS PTA:** failure commoner with complex, long-segment, ostial or multiple-segment stenoses; PTA alone vs PTA + stent → similar graft survival.
- **RAT:** "silent" cause of graft loss. Drugs: cyclosporine, sirolimus, OKT3; also atherosclerosis, ↓ cardiac output. Debated risk factors: deceased donor, multiple arteries.
- **RVT:** "most dreaded/dramatic" complication; thrombus seldom seen on USG; grey-scale → enlarged graft, peri-graft haematoma.
- **Mycotic pseudoaneurysm bacteria:** Staphylococcus, Pseudomonas, Klebsiella (fungi: Candida, Aspergillus).
- **Bleeding causes extra:** drain-site/abdominal-wall bleeder; missed perihilar/retroperitoneal graft vessels.

## Ch 9B — Post-transplant Ureteric Stricture (book pp. 750–754)

- **Nitinol stent for poor-risk recipients:** described by Burgos (no proven results).
- **Gold standard reconstruction:** re-anastomosis of graft to available recipient urological structures.
- **Endoureterotomy tools:** cold knife, Acucise, holmium laser.
- **Late stricture causes extra:** fibrosis from immunosuppressants; lymphocele; longer graft ischaemia time.

## Ch 9C — Post-transplant Ureteric Stones (book pp. 755–757)

- **Metabolic findings list:** hypocitraturia (commonest), hyperparathyroidism, hypophosphataemia, hypercalcaemia.
- **Trend:** incidence may ↑ as more living-donor kidneys with known asymptomatic stones are used.
- **Bench removal options:** ureteroscopy, nephrolithotomy, pyelolithotomy/pyelonephrolithotomy.

## Ch 10 — Pediatric Renal Transplantation (book pp. 758–762)

- **Why it matters:** CKD impairs growth + neurocognitive development; long lifespan ahead.
- **Outcomes:** historically inferior to adults, now comparable.

**Table 10.1 — Aetiology of ESRD in children:**

| Aetiology | % |
|---|---|
| Congenital anomalies | 38.3 |
| FSGS | 7.4 |
| Glomerulonephritis | 5.1 |
| Other/unknown | 49.2 |

- **Other paediatric ESRD causes:** renal dysplasia, obstructive uropathy, neurogenic bladder, primary hyperoxaluria, secondary GN, reflux nephropathy.
- **Living donor advantages:** ↓ ischaemia time, better recipient preparation, HLA crossmatching.
- **Graft failure (DD vs LD) extra rows:** 6 months 1.9 vs 0.8%; 3 y 6.4 vs 2.7%.
- **Steroid side effects driving avoidance:** metabolic bone deformity, HTN, glucose intolerance/diabetes, hyperlipidaemia, cataract.
- **Cardiovascular complications:** among most feared; LVH risk; paediatric donors → small-vessel thrombosis.
- **Growth/bone problems:** skeletal deformity, bone pain, fracture, osteonecrosis, growth failure, ectopic calcification.
- **Paediatric RAS:** presents as ↓ urine output + ↑ creatinine.

## Ch 11 — Surgical Technique of Kidney Transplant Including Graft Nephrectomy (book pp. 763–770)

- **Pelvic Gibson:** curvilinear lower-quadrant; relatively painless; modified Gibson = muscle-splitting → exposure of iliac vessels + bladder dome.
- **Artery- vs vein-first:** individual choice.
- **Book reperfusion order:** release renal artery clamp then venous clamp **[⚠ Book: usual practice releases the venous clamp before the arterial clamp]**.
- **IIA advantage:** trunk usable at various lengths → good for short graft artery.
- **Heparin:** insufficient evidence that heparin ↑ serious bleeding.
- **Thompson retractor:** time-consuming to set up.

## Ch 12 — Access for Renal Replacement Therapy (book pp. 771–780)

**Table 12.1 — Distribution of complications (% of complications per access):**

| Access | Thrombosis | Stenosis | Infection | Bleeding | Flow problem |
|---|---|---|---|---|---|
| AVF | 36 | 28 | 15 | 15 | 7 |
| AVG | 45 | 26 | 6 | 21 | 2 |
| Chronic CVC | 18 | 8 | 47 | 8 | 18 |

- **Patency extra rows (Table 12.2, Morris):** BC 70% at 4 y; autologous saphenous vein interposition 22–60% at 2 y.
- **Leg vessels:** only when all others exhausted (femoro-femoral, femoro-saphenous with superficialisation).
- **Basilic vein transposition:** conventional single incision or multiple incisions.
- **End-to-end disadvantages:** needs equal diameters, ischaemia, thrombosis extension, acute angles.
- **DUS venous parameters extra:** straight segment; continuity with deep upper-arm veins; patent segments without stenosis/thrombosis. **Arterial:** patent palmar arch, reasonable wall.
- **Wall shear stress:** ↑ from 1–6 to 10–70 dyn/cm² after AVF.
- **Outward remodelling mediators:** eNOS → NO; excess NO + free radicals → MMPs → ECM + elastic fibre breakdown; eccentric medial hypertrophy; laminar WSS → ↑ Klf-2.
- **NIH mediators:** turbulent WSS (↓ Klf-2, ↓ NO), uraemia, hypoxia (↑ HIF-1α), inflammation, surgical stress → SMC + myofibroblast migration.
- **Other stenosis sites:** puncture sites, venous valves.
- **Maturing AVF (1 month):** Qa 400–600 ml/min, outflow diameter 4–6 mm, depth 6–8 mm → reassess after 4 weeks.
- **Antithrombotics:** aspirin + clopidogrel or warfarin → ↑ bleeding, no benefit.
- **Hypercoagulable states affecting maturation:** factor V Leiden, protein C/S, antithrombin III, anticardiolipin IgG, factor VIII, homocysteine.
- **True aneurysm:** all 3 layers dilated; degenerative ± outflow stenosis. Generalised outflow vein enlargement is normal.
- **Venous hypertension:** ipsilateral neck/face/breast/chest-wall oedema; severe → venous ulceration.
- **Perivascular drug delivery list:** sirolimus, paclitaxel, simvastatin, 1,25-(OH)₂ vitamin D₃, vonapanitase, bevacizumab; mechanical devices ↓ turbulence.
- **AVG materials:** ePTFE, polycarbonate urethane, polyurethane, multi-material.
- **CVC complications full list:** arterial puncture, bleeding, pneumothorax, haemothorax, haemomediastinum, atrial perforation, air embolus, arrhythmias, primary failure.
- **PD relative contraindications extra:** large anterior abdominal-wall hernias, physical disability, learning disability.
- **PD:** progressive ↑ in 5-y survival on PD vs HD reported; complications include catheter displacement/obstruction.

## Ch 13 — Robotic Kidney Transplant (book pp. 781–784)

- **RAKT origin:** introduced in USA for morbidly obese previously denied KT.
- **Long/mid-term series:** 10-y series of 239 morbidly obese RAKT → minimal SSI; 126 RAKT vs 378 OKT → ↓ blood loss, smaller incisions, ↓ pain, ↓ wound complications, fewer symptomatic lymphoceles.
- **Meta-analysis exact values:** SSI RR 0.15 (p <0.001); lymphocele RR 0.20 (p = 0.03); pain MD −1.38 points (p <0.001); incision MD −8.51 cm (p <0.001); LOS MD −1.69 days (p = 0.03).
- **Lap KT (Modi 2010):** not reproduced elsewhere (steep learning curve).
- **Platform:** da Vinci S/X/Xi.
- **Single-port RAKT (Kaouk et al):** 9 patients.

## Ch 14 — Donor with Medical Conditions (book pp. 785–793)

- **India context:** ≈200,000 ESKD patients/y wait for KT; <10% transplanted; >80% of transplants are living-donor.
- **Prediabetes WHO definition:** intermediate hyperglycaemia = IFG, IGT (after 75 g OGTT), or both.
- **DM:** commonest cause of ESRD worldwide (↑ risk ×3); risk higher if overweight + family history.
- **US donor data 1987–2003:** 126 ESRD among 56,458 donors; median time to ESRD 10.4 y.
- **Diabetic donor:** assess CV risk factors (obesity, HTN, hyperlipidaemia) + target-organ damage.
- **HTN definition extra:** home BP >140/90 or need for medication also counts.
- **Hypertensive donors:** observational data variable — some ↓ kidney function, others no difference.
- **Proteinuria meta-analysis:** 10-fold ↑ ACR → 3× ESRD risk over median follow-up 4–16 y.
- **Urine protein composition:** HMW (mainly albumin, not normally filtered) + LMW serum proteins (filtered, tubularly reabsorbed) + urinary-tract-secreted proteins.
- **KDIGO gold standard:** 24-h urine (cumbersome, often inaccurate); ACR on early-morning sample, 2-stage testing.
- **Albuminuria categories:** normal AER <10 mg/day in young adults (↑ with age); 30–300 mg/day = moderately ↑ (microalbuminuria); >300 = severely ↑ (macroalbuminuria).
- **AER 30–300:** meets CKD criteria; lifetime ESRD risk very low in older persons with normal GFR, no smoking/DM/HTN.
- **Obesity consequences:** insulin resistance, DM, HTN, heart disease, stroke, sleep apnoea, proteinuria, glomerulopathy; obese LDN → similar LOS.
- **BMI >35:** very limited safety data.
- **Non-visible haematuria (NVH):** suggested term; 1–21% of general population (↑ with age); persistence unrelated to exercise, trauma, sex, menstruation.
- **Dutch study (49 PANVH patients):** normal biopsy → no proteinuria/worsening over 11 y; 29 abnormal biopsies → proteinuria 10, HTN 14, worsening function 4.
- **Japanese study (242 living donors):** PANVH 8.3% pre- vs 15.3% post-donation; haematuria predicted proteinuria (median FU 2.3 y).
- **TBMN genetics:** AD; COL4A3/COL4A4 (α3/α4 type IV collagen); biallelic mutation → AR Alport; biopsy must report FSGS or IgAN.
- **IgAN:** progressive even without HTN/proteinuria. **BTS:** glomerular pathology precludes donation.
- **Elderly donor work-up extras:** full gynaecological evaluation; bowel function; PSA mandatory in elderly males.
- **Elderly LDN (>60 y):** operative time, blood loss, LOS same as younger donors.
- **Young donors 18–21 y:** relative CI → more time to develop DM, HTN, obesity → CKD; careful psychological assessment.

## Ch 16 — Donor with Vascular Anomalies (Multiple Arteries, Venous Anomalies, Aneurysms) (book pp. 802–809)

- **Multiple renal veins on right:** up to 30%.
- **End-to-side (smaller into larger) theory:** smallest combined channel diameter → more prone to stenosis; small-artery thrombus/hyperplasia may propagate → ischaemia of whole kidney.
- **Raman minor anomalies:** include retroperitoneal venous anomalies and confluence of large gonadal/lumbar veins (>5 mm) with main/branch renal veins.
- **Outcomes:** DGF data variable (some studies ↑ risk); meticulous technique + experience decisive.

## Ch 17 — Laparoscopic Donor Nephrectomy and its Complications (book pp. 810–820)

- **Open LDN:** usually 11th-rib-excising flank incision → incisional hernia + neuropathic flank pain.
- **Laparoscopic vs open extras:** better respiratory function.
- **RLDN:** less used due to unfamiliarity; replicates open DN → easily taught; retroperitoneum = potential space.
- **Multiple right veins:** two veins → common cuff with one TA firing, or fire twice.
- **Double IVC:** authors' series 4 RLDN, good outcomes.
- **DVT:** rare; possibly more common after right DN.
- **Paralytic ileus:** uncommon after RLDN (no small-bowel handling).
- **Learning curve:** high-volume centres → shorter; Takagi series = 1895 donors.

## Ch 18 — Deceased Organ Donation (Brain Death Certification, HOTA Rules, DCD, Multi-organ Harvesting) (book pp. 821–830)

- **DBD rate India:** still <1 pmp; Spain 47.02 pmp (2022).
- **NOTTO 2022:** ≈50,000 waiting vs 15,561 transplants.
- **ESRD incidence India:** crude 151 pmp; age-adjusted 232 pmp.

**NOTTO — deceased donors / organ transplants per year:**

| Year | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 |
|---|---|---|---|---|---|---|---|---|---|---|
| Donors | 340 | 408 | 666 | 930 | 773 | 875 | 715 | ≈350 | 552 | 904 |
| Transplants | 837 | 1030 | 1659 | 2265 | 2110 | 2254 | 2060 | 984 | 1619 | 2765 |

- **Peak year 2016:** 930 donors, 2265 transplants, 2.43/donor; 2020 dip (COVID); ≈100 donors in 2010.
- **Regional transplants (absolute):** South 4641, North 4201, West 2311, East 928, North-East 36 **[⚠ Book: printed "0.02%" — 36 of ≈12,100 ≈ 0.3%]**.
- **Regional reasons:** North has most ICU beds but more living donation; East → few transplanting hospitals; South/West → infrastructure, proactive govt/NGOs.
- **THOA scope:** regulates removal, storage, transplantation; consent; registration of centres + tissue banks; defines brain death, organ, tissue. Before THOA → organ trafficking.
- **Registration:** transplant centre / tissue bank / retrieval centre need specialised services, skilled manpower, equipment; renew every 5 y.
- **Penalties overall:** up to Rs 1 crore fine + 10 y jail.
- **Donor profile:** West → many elderly donors (fewer road deaths); **Tamil Nadu → medico-legal cases = 76% of donations.**
- **Marginal donor:** does not meet standard criteria (older, comorbid, trauma/disease).
- **Keitel et al 2004:** ECD = 25.4% of transplants.
- **DCD history:** Barnard's first human heart transplant (1967) used a DCD donor → controversy → **Harvard brain-death criteria 1968** → DBD became standard; DCD abandoned, later revived (organ shortage, equivalent kidney outcomes; now liver, pancreas, lungs).
- **UK DCD:** 44% of deceased donation (2021–22).
- **Maastricht 1995:** 1st International Workshop on Non-Heart-Beating donors; modified version at 6th International Conference on Organ Donation, Paris 2013 (location + controlled vs uncontrolled).
- **2022 DCD position paper (8 societies):** ISOT, ISCCM, Society of Neuro-Critical Care, Indian Academy of Neurology, Indian Association of Palliative Care, Liver Transplantation Society of India, Indian Society for Heart and Lung Transplantation, Indian Academy of Paediatrics.
- **No-touch time:** excludes autoresuscitation; Academy of Medical Royal Colleges → observe minimum 5 min.
- **Apnoea test** = ultimate test (respiratory centre death).
- **NOTTO structure:** formed 2014; 5 ROTTOs + ≈20 SOTTOs.
- **Public vs private:** private sector does 80–85% of deceased donations, but 75–80% of deceased donors are RTA (medico-legal → govt hospitals) → make all 540 medical college hospitals (or ≥280 govt medical colleges) retrieval centres.
- **Key points:** 28 y since law → >15,000 lives saved; Ayushman Bharat + state schemes expected to ↑ donation.

# 8. Endourology

## Ch 1 — Renal Colic in a Young Lady (book pp. 833–839)

- **Index case:** 30 y, L mid-ureteric 7.8 × 7.4 × 9.9 mm, HU 903.
- **Creatinine ↑ (contralateral):** reflex vascular constriction + ureteral spasm.
- **PS USG:** sens 45%/spec 94% ureteric, 45%/88% renal; X-ray KUB sens 45–75%, spec 80–85%.
- **USG adds:** posterior acoustic shadowing; jet → focus on bladder.
- **Stone-protocol NCCT:** 120 kVp.
- **Ultra-low-dose CT (<1 mSv):** sens/spec 70–80%.
- **DECT** separates uric acid, CaP, cystine, struvite, CaOx.
- **CTU adds:** 3D PCS reconstruction, post-op urinoma/collection.
- **UWT cut-offs:** 2.71 / 3.49 / 3.8 mm; ↑ UWT → oedema, polyps, longer OT, ↓ SFR, ↓ ESWL success.
- **MIMIC calculator:** spontaneous passage nomogram; 4171 pts, 71 sites, 7 countries.
- **MET non-guideline drugs:** deflazacort, tadalafil (no high-level evidence); nifedipine not supported; α-blocker combinations poor evidence. Multiple/recurrent stones affect MET.
- **Hydrotherapy:** impacted stone → ↑ pressure → TGF → afferent constriction ("flogging a tired horse"); urinoma.
- **Analgesia:** oral ibuprofen > ketorolac; IM diclofenac > IV ibuprofen, IV ketorolac.
- **NSAIDs** may affect function if already reduced.
- **Antibiotic sensitivity:** FQ, 2nd/3rd-gen cephalosporins, carbapenems; no post-op antibiotics if sterile. TLC/CRP predict spontaneous passage, not antibiotic indication.
- **DJ duration:** PS 1–3 weeks; Urology notes ≈3–4 weeks.
- **Pregnancy MET** more successful (physiological dilatation); 2nd trimester pneumatic also safe.
- **Animal protein** ≤1 g/kg/day.
- **High-risk follow-up** ≥4 y; discharge if non-progressive.

## Ch 4 — Ureteric Calculus during Pregnancy (book pp. 859–863)

- **Incidence:** 1/200–1/2000 pregnancies (≈ non-pregnant women).
- **Other risks of untreated stone:** obstructive uropathy, HTN, ↑ caesarean, GDM, recurrent abortion.
- **Commonest presentation:** ureteric colic; some present with UTI first; incidental on obstetric USG.
- **Index case antibiotic:** amoxicillin-clavulanate.
- **Gadolinium:** only if significantly improves diagnosis + outcome. EAU: X-ray not denied if needed.

| Period (Table 4.1) | Effect | Threshold |
|---|---|---|
| 0–2 wk (all or none) | Death or nothing | 50–100 mGy |
| 2–8 wk | Growth restriction | 200–250 mGy |
| 8–15 wk | IQ loss | 25 points per 1000 mGy **[⚠ Book: printed "1Q-point"]** |
| 8–15 wk | Microcephaly | 200 mGy |
| 16–25 wk | Severe intellectual disability (low risk) | 250–280 mGy |

| Examination (Table 4.2) | Foetal dose (mGy) |
|---|---|
| Head/neck CT, mammography, chest X-ray | ≤0.01 (very low) |
| Abdominal X-ray | 0.1–3.0 |
| Lumbar spine X-ray | 1.0–10 |
| IVP | 5–10 |
| Barium enema | 1.0–20 |
| CT chest/CTPA | 0.01–0.66 |
| Tc-99m bone scan | 4–5 |
| ¹⁸F PET/CT | 10–50 |

- **AUA:** conservative for <1 cm non-obstructive stones; warn MET off-label.
- **Drugs:** paracetamol 500 mg; small-dose morphine; metoclopramide 5–10 mg before food; pantoprazole 20/40 mg.
- **CCB** used in pregnancy for preterm labour + gestational HTN.
- **DJ indications extra:** complex anatomy, transplant kidney, obstetric concerns.
- **Frequent stent change reason:** physiological HN → migration; hypercalciuria + hyperuricosuria → rapid encrustation. Prolonged stent → bacteriuria, blockage.
- **ACOG 2nd trimester** → ↓ premature contractions, spontaneous abortion.
- **Ho:YAG:** no energy to foetus, minimal periureteric thermal effect. **Ultrasonic:** 23–25 kHz, noise >98 dB → theoretical foetal ear harm. **EHL:** very high peak pressure → uterine contractions.
- **Lithotripsy outcomes:** no ↑ foetal deformity, premature delivery, low birth weight.
- **SWL contraindication basis:** animal studies — low birth weight, intraparenchymal damage.
- **Long-term untreated:** CKD, HTN.

## Ch 5 — Upper Tract Obstruction and Infection in Diabetic Patients (book pp. 864–873)

- **Index case:** 50 y diabetic; HR 120, RR 22, SpO₂ 94%, T 100 °F, BP 100/68 → qSOFA borderline.
- **Team:** urologist (lead), intensivist, diabetologist, ID specialist, nephrologist. **"Golden hour"** sets outcome.
- **qSOFA mortality prediction:** specificity 0.82 (0.76–0.86), sensitivity 0.46 (0.39–0.53).
- **PCT** very specific for bacterial infection; **CRP** first-line, follow-up.
- **Diabetics complicated UTI:** ↑ uric acid stones, CAUTI, nosocomial + fungal infection.
- **Survival ↓ ≈8% per hour** delay over next 6 h.
- **Community-acquired definition:** no antibiotics in 3 months, no hospitalisation/surgery/catheter; FQ with high urinary levels (cipro, levo).
- **Second culture:** different organism → multiple strains. **Third culture** positive → persistence vs reinfection.
- **DKA** → serum acetone. Stop OHAs → avoid hypoglycaemia.
- **Renal blood supply:** renal → 4–5 segmental → lobar → interlobar → arcuate → interlobular → afferent → glomerulus → efferent → peritubular capillaries or vasa recta.
- **Papillary tip ischaemia:** vasa recta taper to apex (marginal supply) + hypertonic environment.
- **RPN mechanisms:** interstitial inflammation compresses vasa recta; DM, TB → vasculitis; haemoglobinopathy, analgesic nephropathy, acute obstruction → medullary ischaemia.
- **RPN spectrum:** recovery → partial necrosis → calcified unseparated tissue → retained papilla → sloughed papilla.
- **RPN incidence non-DM:** <0.3%.
- **RPN types:** papillary form, medullary form, calyceal blunting after sloughing.
- **USG cavity:** irregular contour, extends to arcuate arteries.
- **CT signs:** **signet ring** (contrast-filled calyx around attached necrotic tip); **lobster claw** (contrast in excavated fornix); **ring shadow** (detached papilla in contrast cavity); poorly perfused papilla in nephrographic phase; calcified papilla; contracted kidney.
- **Backflow types:** pyelotubular, pyelointerstitial, pyelolymphatic, pyelovenous, pyelosinus.
- **Triphasic response to unilateral obstruction:** 1–2 h ↑ pressure + ↑ RBF (PGE2, NO); 3–4 h pressure ↑, RBF ↓; final both ↓ (afferent constriction, flow shifts to juxtamedullary).
- **Decompress when:** adequate antibiotic blood level + some circulatory stability.
- **DJ favoured:** most have mild HN, few trained in supine PCN, proning moribund patient hard.
- **Persistent obstruction:** DJ placed → add PCN; PCN placed → add PCN or DJ.
- **RPN URS also if** filling defect on RGP at stent placement/removal.
- **RPN timing rationale:** ≥2 weeks → ureteric dilatation ↓ intrarenal pressure.
- **Prevention:** treat UTI at cystitis stage; low-dose prophylaxis if no treatable cause.

## Ch 6 — Ureteric Calculus in Young Man (book pp. 874–879)

- **Index case:** 28 y, 15 mm R upper ureteric stone, low-grade fever 3 days, father had stones.
- **Upper ureteric stones** almost always migrate from kidney; in situ only with stricture.
- **Colic** unrelated to physical activity (vs musculoskeletal).
- **USG perinephric collection** ↔ severity of block.
- **DJ:** initial hyperperistalsis → aperistalsis.
- **Long-standing obstruction:** fat stranding at impaction site; infected HN → pyonephrosis.
- **PS impaction:** catheter/wire won't pass; treat if not expelled in 4 weeks.
- **Surgical impaction signs:** mobility, ease of dislodging, oedema, polyps, wire passage at first attempt.
- **CT impaction predictors:** larger size/volume, ↑ HU of ureter distal to stone, ↑ wall HU ratio under/above, ↑ HN grade.
- **Embedded stone:** long-standing or post-treatment fragments.
- **Yallappa meta-analysis (6600 pts):** ≈75% of <5 mm, 62% of >5 mm pass; mean ≈17 days (6–29).
- **SWL:** no distal obstruction; **Hsiao** → less effective with moderate–severe HN.
- **PCNL:** no fURS expertise or distal ureter inaccessible; supine allows ECIRS; dilated PCS eases access.
- **High-frequency laser** → higher ureteric injury than low frequency.
- **Mertz manoeuvre:** closed fist pushes abdomen upward + medially → straightens ureter.
- **Pre-stent-removal imaging:** USG, KUB, low-dose NCCT.
- **Stricture work-up:** CT-IVU with delayed films or URS + retrograde contrast.

## Ch 7 — Basic Evaluation and Lifestyle Modification in Incidentally Detected Stone (book pp. 880–888)

- **Index case:** 30 y executive, bilateral multiple 5–6 mm stones.
- **XRD:** interplanar d-spacings (Å) + intensities; weak for small samples and drug stones.
- **FTIR:** attenuated total reflectance; small samples, drug stones; overlapping bond signals → combine with XRD. Synthetic libraries more accurate than patient-derived.
- **Polarising microscopy:** misses small portions; technician dependent.
- **MicroCT:** non-destructive, ≈1000× clinical CT resolution, ≈ FTIR accuracy.
- **Metabolic evaluation also:** strong family history, pathological fractures, cannot tolerate repeat procedures.
- **Water-depletion occupations:** drivers, primary school teachers, construction workers.
- **Urine pH:** >7.5 → infection **[⚠ Book: Table 7.2 says >7.0]**.
- **PTH in EDTA:** stable 24 h whole blood, 48 h plasma at room temp. 2nd-gen assay = iPTH; 3rd-gen = whole/bio-intact PTH.
- **Crystals:** apatite amorphous; uric acid amorphous shards/plates.
- **RTA serum:** hypokalaemia, low bicarbonate.
- **24-h urine analytes:** volume, pH, Ca, oxalate, uric acid, citrate, Na, K, sulphate, P, Mg, creatinine. 2nd collection after 7 days Ca, Na, oxalate restriction.
- **PS adequacy:** men 20–25, women 15–20 mg/kg/day.

| Extra EAU limit (Table 7.2) | Value |
|---|---|
| RTA pH | Fasting morning >5.8 + 24-h >6.2 |
| Acidic arrest | Consistently <5.5 |
| Specific weight | >1.010 |
| Creatinine | 7–13 mmol F; 13–18 mmol M **[⚠ Book: printed 126–234 / 234–324 mg]** |
| Uric acid mg | ≈670 F, ≈840 M **[⚠ Book: printed 72 / 90 mg]** |
| Citrate mg | ≈330 M, ≈365 F **[⚠ Book: printed 30.6 / 34.2 mg]**; PS <2.5 mmol |
| Magnesium mg | ≈73 **[⚠ Book: printed 54 mg]** |
| Phosphate | >35 mmol (≈1085 mg) **[⚠ Book: printed 630 mg]** |
| Ammonium | >50 mmol (900 mg) |
| Cystine mg | ≈190 **[⚠ Book: printed "Cysteine 14.4 mg"]** |

- **Book error cause:** mg values = mmol × 18 (wrong factor).

| Diet trigger (Table 7.3) | Action |
|---|---|
| Volume <2 L | ↑ Fluid |
| Na >200 mEq | Restrict salt |
| Oxalate >45 mg | ↓ Oxalate foods |
| Ca >250 mg | Ca restriction **[⚠ Book: contradicts normal Ca 1–1.2 g advice]** |
| Uric acid >700 mg | ↓ Animal protein |
| Low pH/citrate/K | ↑ Citrus |

- **Ca load test diet:** 1 week low Ca + low Na (avoid dairy, spinach, broccoli, fortified oatmeal, smoked fish, salted nuts, pizza, canned food).
- **Fasting urine Ca normal** <0.11 mg/dl GF; **4-h Ca high** >0.2 mg/dl GF.
- **Intestinal Ca absorption:** ↑ primarily in absorptive; ↑ secondarily in renal + resorptive.
- **Resorptive PTH** **[⚠ Book: printed "Stimulated" — should be primarily]**.
- **CaOx lithogenic risk factors:** hypercalciuria >250 mg/d, hypocitraturia <320 mg/d, hyperoxaluria >40 mg/d, hyperuricosuria >600 mg/d, hypomagnesuria <50 mg/d, volume <2 L/d.
- **Hypercalciuria >8 mmol** **[⚠ Book: printed "8 mmol/day"]**.
- **Primary hyperoxaluria:** also alkaline citrate; lumasiran = RNAi, SC.
- **Hyperuricosuria thresholds:** >4 mmol/day; hyperuricaemia >380 µmol/L.
- **Thiazide skin cancer:** non-melanoma + some melanomas.

| Lumasiran | Dose |
|---|---|
| Loading (monthly × 3) | <20 kg 6 mg/kg; >20 kg 3 mg/kg |
| Maintenance | <10 kg 3 mg/kg monthly; 10–20 kg 6 mg/kg 3-monthly; >20 kg 3 mg/kg 3-monthly **[⚠ Book: interval omitted]** |

- **Brushite:** pH 6.5–6.8, Ca >8 + phosphate >35 mmol/d; not UTI related → HCTZ/chlorthalidone, exclude RTA/HPT.
- **Carbonate apatite:** L-methionine 200–500 mg TID; hypercalciuria → HCTZ.
- **RTA:** Ca >8 → thiazide; hypocitraturia → citrate/NaHCO₃.
- **Granulomatous disease:** steroids, hydroxychloroquine, ketoconazole.
- **Nephrocalcinosis causes:** HPT, primary/enteric hyperoxaluria, RTA, MSK, sarcoidosis, idiopathic hypercalciuria + hypocitraturia, Dent's, Bartter's.
- **Uric acid indication** **[⚠ Book: printed "Calcium excretion >8 mmol/day" — copy error; should be pH <5.5]**; hyperuricosuria >4 mmol → allopurinol 100 mg.
- **Ammonium urate:** pH >6.5 → treat UTI; L-methionine → pH 5.8–6.2.
- **Infection stones:** percutaneous chemolysis; methionine 200–500 mg OD–TID.
- **Tiopronin** side effect → nephrotic syndrome.
- **2,8-DHA:** febuxostat alternative.

| Stone (Table 7.11) | Risk factors | Diet |
|---|---|---|
| CaOx | Hypercalciuria, high protein/Na/oxalate/vit C, small-bowel disease, low volume | ↓ Meat, ↓ salt, Ca 1200 mg |
| Uric acid | Obesity, acidic urine, purines | ↓ Meat, citrus |
| Struvite | Recurrent UTI, alkaline urine | ↑ Fluids |
| CaP | UTI, alkaline urine, excess citrate, HPT | ↑ Fluids |

- **Lifestyle:** specific weight <1.010 **[⚠ Book: printed "<1,010 g/day"]**; avoid sugar-sweetened soda, dark cola, punch.

| Myth (Ch 7) | Fact |
|---|---|
| Milk causes stones | Dietary Ca binds gut oxalate → ↓ risk |
| Avoid calcium | → 2° HPT + bone loss; DRI 1000 mg; avoid >2500 or <500 mg/d |
| Tomatoes cause stones | 100 g tomato ≈5 mg oxalate; choose <100 mg/serving; low-oxalate: watermelon, papaya, apple, plantain |
| Drink 4–5 L | Aim urine ≥2500 ml/day |
| Beer/barley water | No evidence; alcohol dehydrates |
| Stones dissolve | Only small uric acid stones |
| Vitamin C safe | DRI 75 mg F, 90 mg M; avoid >1000 mg/day |
| Cranberries prevent | High oxalate → may ↑ risk |
| Water hardness | Not associated |
| Tea/coffee | No ↑ risk |
| Leafy greens | 65–750 mg oxalate/serving → restrict in hyperoxaluria |
| Ramadan fasting | No difference |
| Stop non-veg | 100 g chicken 27 g protein, mutton 25 g, fish 22 g; ≈1 g/kg/day allowed |

## Ch 8 — Renal Stone in Anomalous Kidney (book pp. 889–895)

- **Index case:** 45 y, prior open pyelolithotomy in L pelvic kidney; 3 × 2.2 cm pelvic stone + 5 mm lower pole; vessels from L common iliac; dense sigmoid adhesions.
- **Embryology:** ureteric bud + metanephric mesenchyme; kidney develops in sacral region → ascends + rotates medially; complete failure of ascent → pelvic kidney.
- **Ectopic kidney incidence:** 1:2200–3000.
- **Non-rotation:** calyces posterior; axis may tilt → horizontal kidney.
- **Associations:** VUR; reproductive, cardiac, skeletal anomalies; persistent foetal blood supply.
- **RIRS success:** 75.0–84.7%. Stones >2 cm in true pelvis → LA-PCNL/lap pyelolithotomy.
- **USG:** puncture window for USG-guided PCNL; probe pressure displaces bowel.
- **CT:** sens up to 98%, spec 96–100% **[⚠ Book: printed "contrast-enhanced CT" as initial — standard is NCCT]**.
- **Pelvis orientation** **[⚠ Book: anterolateral vs "facing laterally" later]**.
- **Challenges also:** crossed ectopia, proximity to major vessels.
- **Table 8.1 factors:** stone (size, location, staghorn, HU); anatomical (location, vessels, viscera, PUJO, orientation); patient (previous surgery, obesity, comorbidity, choice, sex).
- **SWL:** pelvic stones <1.5 cm or declines surgery.
- **LA-PCNL history:** Eshghi 1985 first; Holman and Toth 1998 — 15 transperitoneal cases.
- **LA-PCNL:** recurrence higher than L-PL; absorbable sutures fix sheath.
- **Yin et al:** laparoscopy + fURS for inaccessible calyces **[⚠ Book: printed "inaccessible calcium"]**.
- **Lap pyelolithotomy approaches:** transperitoneal (clear view of aberrant vessels); retroperitoneal (no peritoneal urine contamination); transmesenteric (quickest view).
- **RIRS:** 3 cm pelvic stone = relative contraindication; lower complication rate **[⚠ Book: printed "over rate of complications"]**.
- **RIRS challenges:** abnormal orifice, narrow/tortuous ureter, narrow PUJ, high insertion, poor fragment evacuation, acute IPA.
- **Pre-stenting** **[⚠ Book: printed "presenting"]** → straightens tortuosity.
- **Scope length problem:** shaft outside → poor deflection, scope damage → single-use scopes advantage.
- **RIRS don'ts also:** large-calibre or old scopes, inexperienced surgeon. Complications also ureteric stricture, urinoma.
- **AUA metabolic evaluation:** recurrent formers, pelvic kidney stones, interested first-time formers.

## Ch 9 — Stone in Calyceal Diverticulum (book pp. 896–902)

- **Index case:** 10 mm mid-calyceal stone; SWL failed at 6 months; CTU → middle posterior CD, HU 700.
- **Incidental in ≤1% of IVUs.** Meta-analysis: 49% upper pole, 21% lower pole.
- **Congenital theory:** failure at 4th and 5th ureteric bud branching **[⚠ Book: printed "ureteric bid"]**. Acquired theory not supported by pathology.
- **Wulfsohn type I:** minor calyx/infundibulum; **type II:** pelvis/major calyx — larger, symptomatic, central, rare.
- **Dretler II** (closed mouth, short neck) → RIRS.
- **Metabolic anomalies** similar to random stone formers → evaluate symptomatic CD.
- **Simple cyst:** cuboidal epithelium. Other mimics: TB cavity, papillary necrosis, tumour.
- **Stones in ≈10–50% of CDs** **[⚠ Book: Key points say 96%]**.
- **Delayed CT diagnosis** → ↓ success, ↑ treatments.
- **Management order:** diagnosis → retrograde → percutaneous → marsupialisation.
- **Approach factors:** pole, anterior/posterior, burden, number, size, sepsis, ectopic kidney, age.
- **Anterior and posterior CD** similar RIRS outcomes.
- **Blue spritz test:** blue streak from CD opening after dye instillation + washout.
- **Infundibulotomy vessels:** near papilla/fornix random → radial incisions. TFL equally good.
- **PCNL ideal:** large, non-dependent, posterior, hard stone; cavity can be ablated.
- **Neoinfundibulum** (neck not found) — reported, not advised; nephrostomy across it × 1 week.
- **Streem & Yost:** SWL SFR up to 58%, symptom-free 86%. Dretler I → SWL clearance 20%.
- **Marsupialisation also:** recurrence, non-communicating CD, ectopic kidney; obliterate with fat or excise; intra-op USG localises **[⚠ Book: printed "Fig. 9.5" — should be Fig. 9.7]**.
- **Main advance:** miniaturisation; robotics unlikely to surpass.

## Ch 10 — Asymptomatic Lower Calyceal Calculus (book pp. 903–909)

- **Index case:** 53 y, 6 mm R inferior calyceal stone on health-check USG.
- **Asymptomatic stone prevalence:** 8–46%. Primary = screening find; secondary = post-op residual.
- **DD also:** dystrophic calcification, renal artery calcification.
- **<1 cm natural history:** 0–59.4% symptomatic; ED visit 15–20% over 50 months.
- **Spontaneous passage:** 11–20%.
- **Progression predictors also:** location, hyperuricaemia.
- **Serial imaging goals:** size, location change, HUN, passage. ALARA.
- **Ludwig et al.:** 11–19% needed intervention, none in first 2 y.
- **Immediate intervention complication rate:** 20%. Progression 33–46%. 62% safe on watchful waiting; growth 1 mm/y → events.

| Residual (secondary) | Outcome |
|---|---|
| Post-SWL (<4 mm) | ≈45% symptoms/re-intervention |
| Post-PCNL (2 mm) | 43% symptomatic, 26% intervention |
| Post-URS (<4 mm) | 20% symptomatic, 22% passed |

- **Initial watchful waiting** 2–3 y; intervene after symptomatic episode.
- **Prophylactic intervention** for non-inferior calyceal stones in high-risk, not inferior.
- **High-risk also:** reconstruction, paediatric/familial/recurrent, hyperuricaemia, metabolically active.
- **CTU first also:** seamen, oil-rig workers.
- **Pre-intervention contrast:** IPA, infundibular length + width.
- **SWL contraindicated:** pregnancy, anticoagulation; children — confirm non-struvite.
- **Scar:** DMSA-proven.
- **fURS:** no prospective RCT yet; aided by digital disposable scopes, relocation baskets, TFL.
- **mPCNL/microPCNL:** suspected infection, acute IPA, failed retrograde access.
- **Residual ≤5 mm:** 50% symptomatic within 5 y.
- **Incidental stone removal:** time to relapse ↑ 75%; adds only 25.6 min.
- **Digital tomosynthesis:** ERD 0.9 mSv, 74 HD images; ≈ MDCT (2.68 mSv); X-ray 0.59 mSv.
- **Low-dose CT:** ERD 1.9 ± 0.6 mSv.
- **Transcutaneous ultrasonic propulsion:** expel/relocate stones without anaesthesia.
- **MagSToNE:** magnetic wire + superparamagnetic particle gel via fURS; > basketing (porcine).
- **SWL advances:** twin head, tandem/dual pulse, wide focal zone, acoustic tracking; burst wave lithotripsy.
- **PUrE RCT** (ongoing): fURS vs PCNL vs SWL for lower pole.

## Ch 13 — Pediatric Vesical Calculi (book pp. 931–936)

- **Bladder stones** = 5% of all urinary calculi. Central India 1999 → 80% of paediatric urolithiasis = bladder.
- **Sushruta** (600 BC, Sushruta Samhita) described bladder-stone surgery.
- **Bimodal:** young children (endemic) + elderly (BOO). Primary stones <10 y, solitary, rarely recur.
- **Afro-Asian stone belt:** N Africa → Middle East → Balkans → India, Japan, Thailand, Indonesia.
- **Penile tugging:** trigonal irritation via S2–4 reflex arc.
- **Laminated stone:** ammonium acid urate nucleus → CaOx/CaP/urate layers. Western bladder stones: CaOx, struvite, uric acid.
- **Aetiology:** prolonged breastfeeding; millet diet (high carb, low protein + phosphate); ↑ uric acid from high metabolic rate; deficiency vit A, B1, B6, Mg.
- **Secondary-cause tests:** MCU, MRI spine, cystometry.
- **Litholapaxy** coined by Oliver Wendell Holmes ("crushing and flushing"); cystolithotrity = mechanical fragmentation.
- **Mini-nephroscope** takes up to 6 Fr instrument **[⚠ Book: printed "7.5 French or optimal"]**.
- **PCCL:** first 1988 (Gopalakrishnan); largest series 117 children, 100% stone-free; Dhabalia self-retaining trocar-dilator.
- **Robot-assisted cystolithotomy** also an option.
- **Open drawbacks also:** wound infection, dehiscence.
- **Prevention (children):** restrict salt, selective protein, ↑ citrate, appropriate Ca, exercise.

## Ch 14 — Post-Ureteroscopy Stricture (book pp. 937–941)

- **First rigid ureteroscope 1980:** 50 cm, dual channel, 12 Fr.
- **DJ stenting** associated with stricture.
- **Laser vs pneumatic meta-analysis:** 8 studies, 1555 pts.
- **Stricture by site:** proximal 0.9%, mid 1.1% **[⚠ Book: printed "1,1%"]**, distal 0.7%.
- **Not associated:** BMI, DM, vascular disease, pelvic RT, operative time. Pre-op HN ↑ risk.
- **Table 14.1:** patient (male, older, impaction, large); equipment (laser, UAS, larger scope); surgeon (experience, long OT).
- **Diagnostic URS** with 4.5 Fr scope — some centres.
- **Prevention:** endoluminal sonography detects submucosal stones; smaller proximal ureter on CT predicts UAS injury; silodosin ↓ grade ≥2 injury; avoid ureteral mucosa **[⚠ Book: printed "urethral mucosa"]**.
- **Pathogenesis extra:** irrigant temperature; UAS removal → ischaemia-reperfusion (free radicals).
- **18-month follow-up triggers:** large/impacted proximal stone, injury, renal impairment, stricture on endoscopy, post-op pain/fever.
- **Traxer:** seen on UAS withdrawal; 5 grades; coexisting → highest. **PULS** = post-ureteroscopic lesion scale.
- **Population study (329,776 URS):** stricture 3% → 21% endoscopic, 5.5% reconstruction, 2.1% nephrectomy.
- **>2 cm** → recurrence. **[⚠ Book: Flowchart 14.2 image repeats Flowchart 14.1]**.

## Ch 15 — Miscellaneous Stone Presentations (book pp. 942–955)

- **Transplant stone incidence:** 0.4–4% (PS: 0.5–3%); CaOx commonest; de novo or donor-gifted.
- **Gerber/Nakada (n = 18) presentation:** UTI/pyelonephritis 39%, routine imaging 28%, haematuria 22%, AKI 5.6%, pain 5.6%.
- **AFU Transplantation Committee (n = 95):** 55% incidental on USG; 27% initial stent, 21% PCN. Presentation 1.6–3.5 y post-transplant.
- **Transplant risk factors:** ureteric obstruction, BOO, augmented bladder; HPT, hypercalcaemia, hyperuricaemia; cyclosporine (weak).
- **Ureter reimplant:** Lich–Gregoir near dome **[⚠ Book: printed "Gregor Lich"]**; 0° or 70° telescope; dilate through cystoscope sheath (UAS buckles).
- **Boissier meta-analysis (37 studies, 553 pts):** mean stone 11 mm; SFR 82% — open 96%, antegrade URS 95%, PCNL 86%, retrograde URS 81%, SWL 75%.
- **SWL in graft:** multiple sessions — Challacombe 8/13, Yuan 4/5; subcapsular haematoma risk.
- **PCNL in graft:** first described by Hulbert. **Krambeck (n = 13):** stone 1.36 cm, 77% SF single procedure, 1 recurrence at 5.3 y, creatinine 2.0 → 1.7. **Ji (n = 11):** 16.5 Fr mini-PCNL, all SF.
- **Sarier (3758 transplants, 22 endoscopic):** fURS → UTI 4.5%, second look 9%, no recurrence at 30.2 months. **Gerber/Nakada fURS:** retrograde access 89%, 61% SF single treatment.
- **PUJO diagnosis:** renogram meaningful only if stone not at PUJ; stone moulded to PUJ → PUJO unlikely.
- **Two-stage renogram** after stent removal at 6–12 weeks; delayed pyeloplasty harder (peripelvic fibrosis).
- **Retrograde endopyelotomy + RIRS clearance** ≈80%; antegrade better.
- **Pyeloplasty + pyelolithotomy tips:** robotic scope via port; basket failure → in-situ laser; ultrasonic lithotripsy + suction.
- **Stones + PUJO metabolic:** hypercalciuria commonest; also hyperoxaluria, hypocitraturia.
- **Kyphoscoliosis index case:** Cobb 60°, VC 75%, LVEF 52%, 2 cm stone 1200 HU, prior spinal TB.
- **Kyphoscoliosis severity:** moderate 25–100°, severe >100°; causes congenital, neuromuscular, post-traumatic, idiopathic.
- **Kyphoscoliosis PCNL:** mostly infection stones; CT-guided PCNL (Matlaga).
- **Gourmas (n = 9):** SF 55.5% single, 66.6% two-stage, 89% with auxiliaries; 1 angioembolisation.
- **Chaudhry (n = 15):** SFR 60%; Cobb 24° SF vs 43° non-SF.
- **Chen:** mini 18 Fr vs standard 24 Fr → SFR 55 vs 67% (NS).
- **SWL in kyphoscoliosis:** Neuwirth 50%, Lazare 73%. **Resorlu RIRS (n = 8):** 75%; unfavourable — convex side stone, narrow IPA.
- **Obesity index case:** BMI 48, 1.5 cm stone, HU ≈800.
- **Obesity stone risk:** ↑ urinary Ca, Na, oxalate, uric acid; low pH. CT gantry weight limit.
- **SWL in obese:** blast-path effect, abdominal compression; ↑ renal haematoma.
- **RIRS vs SWL retreatment:** 9% vs 36%; option of pre-stenting under LA.
- **Supine PCNL in obese:** longer tracts, similar complications.
- **Prophylactic drugs** need more frequent dosing in obese.

## Ch 16 — Chronic Retention (book pp. 956–963)

- **Index case:** 60 y, prostate 92 ml (median lobe), pre-void 1032 ml, PVR 642 ml, creatinine 2.7; 16 Fr Foley ≈2 L drained; laser enucleation.
- **AUA 300 ml** chosen → bladder becomes palpable. Excludes acute/transient and neurological, oncological, iatrogenic causes.
- **Drugs ↑ outlet resistance:** antihistamines, α-agonists, antipsychotics. **↓ contractility:** anticholinergics, antispasmodics, TCAs, CCBs, NSAIDs, opioids, β-agonists, antipsychotics.
- **High-risk CUR eGFR:** 45–59 or lower.
- **Constipation** can precipitate CUR.
- **Slow decompression alternative:** clamp after ≈750 ml. Anecdotal bilateral upper-tract haematuria + oliguria.
- **POD incidence:** 0.5–52%. **Harrison** protocol; Na overload → fluids 75% on day 2, less day 3. Under-replacement → intracellular dehydration; over-replacement → prolonged polyuria.
- **UDS timing (PS):** 3–5 or 14 days.
- **"Bladder spasms"** as recovery sign — no evidence.
- **Index UDS:** Pdet 150 cmH₂O sustained, poor flow → BOO **[⚠ Book: done at 4 weeks vs text ≥6 weeks]**; **[⚠ Book: Fig 16.2C titled "BCI (BOOI)" — should be BCI]**.
- **Meta-analysis (10 studies):** DUA → poorer IPSS + Qmax gain; QoL + PVR similar.
- **Bethanechol:** post-op, postpartum, non-obstructive retention.
- **Women DUA:** urethral dilatation (weak evidence); no bladder neck incision.
- **Detrusor dysfunction:** ischaemia + partial denervation.
- **TAC-302:** neurite outgrowth, phase 2 ↑ BCI. **ASP-8302:** M3 positive allosteric modulator. Intradetrusor muscle-derived cells ↓ PVR.
- **Summary timing** **[⚠ Book: summary 2–6 weeks vs text ≥6 weeks]**.

## Ch 17 — Clot Retention (book pp. 964–970)

- **Gross haematuria** ≈4% of urological emergencies; untreated → rupture/perforation.
- **Aetiology extra:** post-HoLEP, UTUC/renal tumour, trauma, anticoagulants, recurrent UTI.
- **Labs extra:** BT, CT, PT.
- **Clot USG:** large clots oval, fill lumen; free fluid (trauma, hepatic dysfunction).
- **Index case:** 3 × 3 cm posterior wall mass.
- **Simple manoeuvres:** aspiration with 50/20 cc syringe, pinching tubing (10 cm segment folded, held by 3 fingers + thumb each hand) **[⚠ Book: Fig 17.6 caption printed "??"]**.
- **CATCH-22:** Clarebrough et al., 2018; Clot + 1 L = ≥1 L saline after last clot. (Urology notes: C = call for help, H = hydration.)
- **80% of nosocomial UTIs** catheter-related.

| Haematuria grade | Descriptors |
|---|---|
| I | Clear pink, light peach, pigmentless |
| II | Light/pale red, peach rosé |
| III | Cherry, grapefruit, Kool-aid |
| IV | Berry, fruit punch, raspberry, wine |
| V | Frank blood, ketchup, magenta, mauve, tomato |

- **Shifting to ward:** bag below symphysis.
- **Refractory clots:** HoLEP morcellator; streptokinase; mechanical wall suction.
- **Decompressive haematuria** → slow decompression if bleeding.
- **Dutasteride** (type I + II isoenzymes **[⚠ Book: printed "receptors"]**) → bleeding effect equivocal. Goserelin single dose ↓ vascular density.
- **HoLEP/KTP** ≈ TURP morbidity; PVP < bipolar TURP bleeding.
- **Helmstein** 1966 (epidural; originally bladder cancer); repeatable, temporary.
- **Others:** oral pentosan polysulphate; prostaglandins (cyclophosphamide cystitis; spasms, costly); silver nitrate equivocal.

## Ch 18 — Voiding LUTS in Young Man (book pp. 971–977)

- **Index case:** 40 y, adenoma 35 g, minimal IPP.
- **"LUTS" coined 1994.**
- **EPIC:** 64.3% ≥1 LUTS. **EpiLUTS:** lifetime 72.3% men, 76.3% women.
- **Most bothersome (men):** incomplete emptying, urge incontinence, nocturia **[⚠ Book: lists "sense of incomplete void" as storage — it is post-micturition]**.
- **BPE aetiology:** hormones, ↑ sympathetic activity, adenoma morphology.
- **IPSS:** 8 questions (7 symptom + 1 QoL).
- **Qmax <10:** PPV 70%; bell curve virtually excludes obstruction; straining pattern → hypoactivity.
- **PSA use:** baseline screening, volume estimate, drug choice, outcome prediction; esp. family history.
- **Non-invasive tests:** penile cuff test (pneumatic cuff, flow + pressure in one void); BWT, DWT, UEBW, IPP, prostatic artery RI, prostatic urethral angle; NIRS experimental.
- **Lifestyle extra:** replace diuretic antihypertensives, avoid constipation, distraction for urgency.
- **5-ARI** **[⚠ Book: printed "higher placebo"]**; Urology notes PSA >1.6 for combination.
- **Newer drugs (trials):** naftopidil, isosorbide dinitrate, botulinum toxin, NX-1207, lonidamine; preclinical — cetrorelix, S-nitrosothiols, cannabinoid agonists.
- **iTIND:** 3 nitinol struts, tulip-shaped, temporary.
- **Rezum:** RF convective vapour, 18G needle.
- **PUL vs WVTT retreatment:** 10.7% vs 4.4%.
- **Aquablation:** non-thermal; haemostasis by traction/cautery; size-independent time; ≈ TURP.
- **PAE:** inferior LUTS relief; very high-risk only.
- **Bilateral HN + renal impairment** → medical then surgery once contractility confirmed.

| Procedure | REj | DV | ED |
|---|---|---|---|
| TURP | 38.2–89% | 18.3–54% | 13–14% |
| HoLEP | 50–76.6% | 16.7% | 5.2–7.9% |
| PVP | 21.4–49.9% | – | 0–20.9% |
| TUNA | 0–5.6% | 13% | 5.8% |
| TUMT | 9.2–24% | – | 0–18.2% |
| PUL | – | 2.9% (AE 2.9%) | – |
| Aquablation | 10% | – | – |
| PAE | 24.1% | – | – |

- **Painful ejaculation:** TURP 0–2%, HoLEP 3.3%, PVP 5.4% **[⚠ Book: table rows misaligned]**.
- **Musculus ejaculatorius** → sperm into prostatic urethra. BPH tissue makes little semen.
- **"Genital sphincter" (Gosling & Thompson)** → supramontanal/paracollicular sparing.
- **Modified ThuLEP:** spare 1.5 cm above verumontanum + two apical hills.
- **EP-TURP/EP-PVP:** only small–intermediate prostates.
- **Network meta-analysis:** WVTT/PUL → inferior relief vs TURP, sexual function preserved.

## Ch 19 — Forgotten DJ Stent (book pp. 978–986)

- **Index case:** 16 y, stent 1 y, encrusted in kidney, ureter, bladder.
- **DJ stent:** first Zimskind et al. 1967; "Double J" coined by Finney et al. 1978.
- **Agarwal et al causes:** poor compliance + unawareness > belief stent permanent/dissolves > no insurance.
- **Encrustation mechanism:** urease → ammonia → alkaline → Ca, Mg, phosphate on stent **[⚠ Book: printed "stone surface"]**.
- **Other risk factors:** metabolic (hypercalciuria, hyperoxaluria, hypocitraturia, hyperuricosuria), malignancy, pregnancy, CRF.
- **Dakkak et al:** bladder 68.2% > ureter 59% > kidney 36.4%.
- **Nawaz et al:** encrustation 10.5%, migration 3.5%, breakage 4.5%. Other series: fragmentation 20%, fever 16%, sepsis 8%, transfusion 4%.
- **Fragmentation:** depolymerisation ↓ tensile strength.
- **Colonisation:** ≈100% chronic, 69% temporary → bacteriuria 45% → UTI 11%; sepsis → 30% shock, mortality 30–40%. **RRT** up to 5.2%.
- **KUB score** predicts multiple/multimodal surgery, OT >180 min.

| Score | Kidney/bladder coil | Ureter |
|---|---|---|
| 1 | Calcification <5 mm, coil not filled | Single <5 mm |
| 2 | >5 mm, coil not filled | Single >5 mm |
| 3 | Coil filled, extends <5 mm | Multiple, <50% length |
| 4 | Coil filled, extends >5 mm (staghorn) **[⚠ Book: printed "<5 mm"]** | Multiple, ≥50% length |

- **FECal (Alex et al):** I linear on one pigtail; II circular on one pigtail; III II + linear ureteral; IV circular both pigtails; V diffuse bulky both + ureter.
- **Guner et al:** KUB > FECal for predicting procedures. V-GUES D = proximal + ureteral ± distal.
- **Bultitude et al:** difficult cystoscopic removal 14.3% at 2 months, 42.8% at 4 months.
- **Lam et al** mean 2.7; **Mohan-Pillai** mean 2.5 procedures. **Thomas et al:** semirigid + flexible, cut stent with holmium.
- **Agarwal 3-step:** X-ray shown, discharge card stamp, stent diary + calls.
- **Paper records** → 22.4% failure. **Ather et al** computerised tracking 12.5% → 1.2%.
- **Drug-eluting coatings:** antimicrobial (triclosan, quinolones, silver, nitrofurazone, teicoplanin, heparin); anti-inflammatory (ketorolac, indomethacin, dexamethasone, simvastatin); anti-proliferative (paclitaxel).
- **Biodegradable stent:** pre-clinical; materials PLGA, PLA, PGA, PCL, PDX; magnesium alloys promising. Hurdles: unpredictable degradation, strength, obstruction by debris.
- **Osman et al:** 14 y UK NHS litigation → forgotten stent frequent claim.

## Ch 20 — Residual Stones Post-surgery (book pp. 987–995)

- **Index case:** 64 y, staghorn 32 × 25 × 11 mm, 1200 HU; multi-tract PCNL → observed **[⚠ Book: recurrent formers listed as high-risk — inconsistent]**.
- **Medical** **[⚠ Book: says α-blockers, citrate, thiazides all aid passage — only α-blockers do]**.
- **Krambeck et al:** 80 pts, 19.2 y → 32 (36.8%) symptomatic, 8 (25%) renal insufficiency **[⚠ Book: 32/80 = 40%]**.
- **Altunrende (430 PCNL, 38 CIRF):** stable/decreased 71.1% **[⚠ Book: progression "in two years" vs 3-y follow-up]**.
- **Raman et al:** 42 (8%) RFs; 11 (61%) of symptomatic needed surgery.
- **Emmott et al (n = 658):** RF >4 mm → earlier recurrence.
- **SIRS:** 729 PCNL → 13% SIRS; RFs independent risk for recurrent UTI (p = 0.046) **[⚠ Book: printed "p < 0.046"]**.
- **Stone-free definitions:** <1, <2, <4 mm; slice 2 or 4 mm.
- **2021 study:** no progression difference >4 vs smaller **[⚠ Book: contradicts Emmott]**.
- **Cost:** second-look nephroscopy ≈$2,475 vs long-term ≈$4,674 → chase RF only if >4 mm.
- **QoL:** RFs don't worsen QoL; re-intervention → lower QoL **[⚠ Book: contradicted by counterpoint]**.
- **Imaging radiopaque:** KUB at 4 weeks, then 3 and 6 months.
- **PCN tract** later usable for mini/ultra-mini PCNL. Medical therapy if no progression at 3–6 months.
- **Professions:** armed forces, pilots, heavy manual workers, frequent travellers.
- **High-risk also:** nephrocalcinosis, MSK, bleeding/perforation in PCNL.
- **Oxalate-rich foods:** spinach, rhubarb, beets, nuts, chocolate. CaP advice **[⚠ Book: "reduce acidic foods" — wrong; avoid over-alkalinisation]**.
- **Percussion therapy** not established; RF depends on composition/technique, not tract size.

# 9. General Urology

## Ch 1 — 45 Years Man with Milky Urine (book pp. 1003–1010)
- **History:** **Charaka (300 BC) "Shuklameha"**; **Hippocrates (400 BC)** described.
- **Chyle:** short-chain FAs → portal blood; medium/long-chain → chylomicrons (+ albumin, fibrin). Route: lacteals → retroperitoneal lymphatics → thoracic duct → blood.
- **Chyle always abnormal** in urine. Severe → malnutrition, anasarca.
- **DDx features:** pyuria purulent ± buttermilk; phosphaturia flakes/powder; proteinuria foamy; lipiduria Maltese cross (four arrowhead quadrilaterals); caseouria cheesy.
- **3 layers on standing:** top fatty, middle pinkish clot, bottom blood debris.
- **Dissolution test:** ether/chloroform/xylol. **Heat + acetic acid** (protein) negative.
- **Chylomicrons:** dark-ground illumination.
- **Urinary TG:** photoelectric colorimeter; heavy chylurics **700–900 mg/dl**; clear urine **30–90 mg/dl**.
- **Other parasites (unproven):** *Eustrongylus gigas*, *Taenia echinococcus*, malaria, *Taenia nana*, *Ascaris*, *S. haematobium*, *Cercomonas hominis* **[⚠ Book: printed "Ceronomas"]**.
- **Non-parasitic:** congenital lymphangioma; retroperitoneal tumours, lymphoma; retroperitoneal lymphangitis → thoracic duct stenosis; post-radiation, **post-robotic pyeloplasty**; **diabetes**.
- **Obstructive theory:** obliterative lymphangitis → hypertension → varicosities, valve loss → backflow to upper lumbar nodes.
- **Regurgitative theory:** toxins from dying worms → weak walls/valves → backlog in cisterna chyli.
- **Unilateral involvement:** in **>50% intestinal trunks drain directly into lumbar trunk/thoracic duct on one side**.
- **Haemogram:** often only mild eosinophilia (most lack active filariasis).
- **Fistula imaging rewarding in only 40%.**
- **CECT:** dilated lymphatics = non-enhancing hypodensities mistaken for nodes. **IVU** usually normal.
- **MRI T1:** small nodular hypointensities.
- **Lymphoscintigraphy:** obstruction, enhanced flow, backflow; tracer in collecting system often not discernible.
- **Cystoscopy:** "white-out"; Sudan red III → orange-pink urine (expensive).
- **Pyelo-lymphatic backflow grades:** mild single calyx; moderate ≥2; severe most calyces. Forcible → intravasation + bacteraemia. **Gadolinium MR uretero-pyelography:** cumbersome.
- **Drug actions:** DEC larvicidal; albendazole microtubule inhibitor; ivermectin blocks neurotransmission; penicillin cell wall.
- **Non-response predictors:** higher grade, prior drugs, **higher urinary cholesterol**.
- **RPIS mechanism:** inflammatory oedema (immediate) + fibrosis (permanent).
- **Sclerosant strengths:** silver nitrate 0.1–1%; povidone iodine 0.2–5%; **potassium bromide 10–25%**; dextrose 50%; hypertonic saline 3%.
- **CHYLURIA:** Clot retention, Hypoproteinaemia/Haematochyluria, Yields easily to stress, Loss of weight, UTIs, Refractory to sclerotherapy, Immune compromise, Anasarca. Also psychological disturbance.
- **Disconnection rationale:** hilar stripping = skeletonise hilar vessels; fasciectomy = removes perirenal tissue; nephropexy prevents ptosis pain.
- **Auxiliary:** lymphatic → gonadal vein anastomosis; omental wrap drains stripped ureter.
- **Lymphovenous procedures:** **Cockett + Goodwin** retroperitoneal LVA; **Zhao** transinguinal spermatic LVA; **Hou** inguinal node–saphenous vein.

## Ch 4 — 60 Years Old Man with Fournier Gangrene (book pp. 1023–1027)
- **Eponym:** **Jean Alfred Fournier, French venereologist, 1883** (young men; genital trauma as predisposition).
- **Extent:** genitalia, perineum, perianal region, lower abdominal wall. **[⚠ Book: printed "Scarp's fascia" — Scarpa's]**
- **Putrid smell:** anaerobic (Bacteroides) pus; synergistic endotoxin necrosis.
- **Other predispositions:** older age, poor hygiene, circumcision, paraphimosis, PVD, CKD.
- **Organisms:** *E. coli*, Enterococci, *Klebsiella*, *S. aureus*, Streptococci, *Bacteroides*.
- **DDx (early):** gangrenous balanitis (diabetic men), gangrenous diabetic vulvitis, gangrenous inguinal lymphogranulomatosis, chancroid, acute genital ulcers.
- **Work-up:** CRP, PCT, ABG, blood cultures; 4-hourly sugar.
- **Testis supply:** gonadal artery from aorta; scrotum from pudendal arteries **[⚠ Book: "pudendal, branch of femoral" — external pudendal from femoral, internal pudendal from internal iliac]**.
- **Unfavourable labs:** ↑ urea, ↓ albumin, ↓ haematocrit.
- **LRINEC** = Laboratory Risk Indicator for Necrotizing Fasciitis; clinical assessment takes precedence.
- **Simplified FGSI:** 3 parameters — K, creatinine, haematocrit (not validated).
- **Uludağ FGSI:** FGSI + dissemination score (anorectal / pelvic / beyond pelvis) + age index (<or >60 y).

## Ch 5 — Radiation Cystitis: How to Approach (book pp. 1028–1031)
- **Causes:** RT for gynae, bladder, prostate cancer; modern RT (linac, conformal, IMRT) still causes damage. **[⚠ Book: title "Appraoch"]**
- **Acute:** rapidly dividing mucosal cells; rarely urge incontinence; oxybutynin.
- **Late incidence up to 47%**; bladder cancer RT = majority. (PS: latency corrected to ≈6 months–many years.)
- **Path sequence:** endarteritis → ischaemia → necrosis/sloughing → fibrosis → neovascularisation + telangiectasia → friable vessels.
- **3 phases:** acute (weeks; GAG loss, oedema, pseudocarcinomatous hyperplasia) → latent (months–years) → late (↑ collagen, ↓ smooth muscle, haemorrhage).
- **Other grading: LENT-SOMA.** **[⚠ Book: printed "Grade 1V"]**
- **Intravesical extras:** placental extract, pentoxifylline. **WF10 = tetrachlorodecaoxide.**
- **HBOT mechanism:** neoangiogenesis, ↓ fibroblastic reaction.
- **Alum:** aluminium ammonium/potassium sulphate; AEs encephalopathy + renal failure.
- **Fulguration:** laser or electrocoagulation; **open internal iliac ligation**.
- **Newer:** amniotic bladder therapy (membrane injected into detrusor); green-light photocoagulation; Ich Nieu Khang; oral cranberry + hyaluronic acid + chondroitin; tacrolimus.
- **Case:** rectal cancer chemoRT 3 y earlier; 50 cc clot; mirabegron 25 mg; catheter out after 3 days. **[⚠ Book: summary "> 1–20 years" vs text 6 months–20 years]**

## Ch 6 — Discharging Flank Sinus: Etiology and Approach (book pp. 1032–1034)
- **[⚠ Book: printed "nephron cutaneous fistula" — nephrocutaneous]**
- **Females ↑:** smaller muscle mass + ↑ pyelonephritis.
- **Path:** Gerota's + perinephric fat = first barriers → posterior flank muscles → lumbar skin; usually painless → neglected.
- **Blood tests:** usually normal; Mantoux/QuantiFERON.
- **Radiology findings:** cortical atrophy, HN ± stone, renal/perirenal/parietal abscess, tract.
- **Direct = simple; indirect = complex.**
- **Surgery in 90%.** NSS rarely reported (diffuse involvement, ↓ function, difficult). Lap/robotic only in experienced hands.
- **GUTB** still common aetiology.

## Ch 7 — Urosepsis Following Endourological Procedures (book pp. 1035–1039)
- **Old definition:** urosepsis = SIRS + culture-proven UTI. **SOFA** operationalises; **qSOFA** bedside.
- **TURP infective complications 1–26%**; prophylaxis ↓ bacteriuria **26% → 9%**. TURP risk: ↑ op time, prolonged post-op or pre-op catheter, complicated DM, **age >65**.
- **Stone surgery:** infection = commonest complication.
- **Fever timing:** immediate (hours: inflammation, drug/blood reaction, malignant hyperthermia); early 0–3 d (UTI, MI, pneumonia, superficial thrombosis); late 4–30 d (SSI, leak, abscess, fistula); delayed >4 weeks unrelated.
- **5W detail:** wind = pneumonia, aspiration, PE; walking = VTE.
- **Table 7.1 extras:** fever >38.5 °C; WBC >11,000; prolonged capillary refill, skin mottling; altered mentation.
- **PCT:** normally only thyroid C cells; parenchymal organs can't cleave to calcitonin; interferon (viral) attenuates; **half-life 24–35 h**.
- **Other biomarkers:** MR-proADM (hyperdynamic circulation → shock); IL-18 (poor outcome); **Midkine** (neurite growth-promoting factor 2; CV failure) **[⚠ Book: printed "Midline"]**; leptin (SIRS vs sepsis); MCP-1. **[⚠ Book: "serum acetate" — lactate]**
- **Risk factors extra:** poor nutrition, malignancy, liver/renal dysfunction, distant infection, voiding dysfunction, chronic bacteriuria, genital/GI tract involvement.
- **EAU general measures:** isolate MDR, prudent antibiotics, ↓ stay, early catheter removal, closed drainage, hand hygiene.
- **Sepsis ≈1% despite negative MSU culture**; pelvic urine/stone culture better but slow.
- **PCNL pre-op antibiotics** (Urology notes: 5–7 days). Amplatz: instrument 4 Fr smaller than sheath.
- **Furosemide** (Urology notes: only at end of RIRS with catheter in).
- **AUA 2019:** prophylaxis for all tissue-breaching procedures.
- **Table 7.4:** cystoscopy/URS → FQ, 2nd-gen ceph, TMP-SMX; PCNL → 2nd/3rd-gen ceph, TMP-SMX, aminopenicillin/BLI; alternatives include 1st-gen ceph, amoxiclav. **[⚠ Book: "European Society of Urology" — likely EAU/AUA 2008; it is prophylaxis, not urosepsis]**
- **Case:** RIRS + DJ for 1.2 cm upper calyceal stone; TLC 21,000. **[⚠ Book: POD number missing]**

## Ch 8 — Specimen Handling, Grossing and Processing of Nephrectomy and Prostatectomy Specimen (book pp. 1040–1046)
- **Ink fixed with 5% acetic acid.**
- **Fresh tissue for FISH/NGS:** snap-frozen at **−80 °C** (better DNA/RNA than FFPE).
- **Formalin vapour toxic** (eyes, skin, airway); fixation prevents autolysis + bacterial decomposition.
- **Processing:** dehydration (alcohol/acetone) → clearing (xylene) → infiltration (paraffin) → embedding (cooling plate).
- **Microtomy: 2–3 µm** ribbons; water bath **[⚠ Book: printed ≈70 °C — normally 40–45 °C]**.
- **H&E:** haematoxylin basic → nuclei purple; eosin acidic → cytoplasm pink; mount in DPX.
- **Frozen section:** cryostat <−20 °C (PS: −30 °C, 10 µm).
- **Requisition extras:** syndromic features, family history, capsular breach, spillage; RP: PSMA PET/MRI, BRCA-related family history, Grade Group, prior ADT/RT.
- **Staging size cut-offs:** 4, 7, 10 cm.
- **Gross types:** ccRCC golden yellow variegated; papillary pale grey-brown, friable **[⚠ Book: "unencapsulated" — usually pseudocapsule]**; MCN-LMP completely cystic; chromophobe tan-brown ± central scar.
- **Tumour type** = independent prognostic factor; **sarcomatoid/rhabdoid adverse regardless of stage/type**.
- **Perinecrotic tumour often higher grade.**
- **pT3b** IVC below diaphragm; **pT3c** IVC above diaphragm or caval wall invasion.
- **Renal sinus involvement >90% of tumours ≥7 cm** **[⚠ Book: comparison symbol missing]**. **[⚠ Book: "separating parenchyma and pelvis" — should be sinus]**
- **PCS involvement:** ↓ OS + RFS.
- **IVC thrombus:** ≥2 blocks. **Adrenal risk ↑:** large upper-pole + vascular involvement.
- **Interface parenchyma** = internal IHC control.
- **Renal vein with thrombus:** amputate in cross-section, or trim distal wall separately if mobile. **[⚠ Book: cites Fig 8.4 (partial nephrectomy)]**
- **Frozen section partial:** PSM doesn't always recur; bed cautery destroys cells; higher false negatives (Urology notes: optional).
- **RP fixation:** 20× formalin 24 h; large glands → inject with 23G needle.
- **Prostate volume** by water displacement; posterior surface flatter. (PS: 3–4 mm slices, apex/base parasagittal.)
- **Why submit whole prostate:** multifocal, poorly circumscribed, often not grossly visible.
