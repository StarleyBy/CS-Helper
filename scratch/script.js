

// ══ WIZARD ════════════════════════════════════════════════════
let wizInd = null, wizSev = null;

const PROTOCOLS = {
asthma:{
  label:'Asthma Exacerbation',
  mild:    [{d:'Salbutamol inhaler + monitor. Short burst prednisone if not responding.',r:'Prednisone 40 mg PO daily × 5 days if no improvement with bronchodilator',ev:'A',ref:'GINA 2024'}],
  moderate:[{d:'Prednisone 40–60 mg PO daily × 5–7 days',r:'Prednisone 40–60 mg PO daily × 5–7 days',ev:'A',ref:'GINA 2024'},{d:'IV if unable to swallow',r:'Methylprednisolone 40–80 mg IV q12–24h',ev:'A',ref:'GINA 2024'}],
  severe:  [{d:'IV methylprednisolone + immediate escalation',r:'Methylprednisolone 80 mg IV q24h or 40 mg IV q12h',ev:'A',ref:'GINA 2024 / BTS'},{d:'No taper for courses <3 weeks',r:'No taper required if <3 weeks',ev:'A',ref:'GINA'}],
  lifethreatening:[{d:'ICU + IV steroids + consider Mg2+ and intubation readiness',r:'Methylprednisolone 125 mg IV q6h; consider IV hydrocortisone 100 mg q6h alternative',ev:'A',ref:'BTS Critical Asthma 2023'}]
},
copd:{
  label:'COPD Exacerbation',
  mild:    [{r:'Prednisone 40 mg PO daily × 5 days',ev:'A',ref:'GOLD 2024 — REDUCE trial: 5 days non-inferior to 14 days'}],
  moderate:[{r:'Prednisone 40 mg PO daily × 5 days',ev:'A',ref:'GOLD 2024'},{d:'No taper required',r:'Abrupt cessation after 5 days is appropriate',ev:'A',ref:'REDUCE trial, NEJM 2013'}],
  severe:  [{r:'Prednisone 40 mg PO or methylprednisolone 40 mg IV daily × 5 days',ev:'A',ref:'GOLD 2024'},{d:'Extend to 7–14 days only if not improving',r:'If not improving: extend to max 14 days (no additional benefit beyond this)',ev:'B',ref:'GOLD 2024'}],
  lifethreatening:[{d:'IV steroids + NIV/intubation per ARDS pathway',r:'Methylprednisolone 40–80 mg IV daily; combine with NIV or invasive ventilation as clinically indicated',ev:'B',ref:'GOLD 2024 / ATS'}]
},
covid:{
  label:'COVID-19',
  mild:    [{d:'No oxygen requirement — steroids NOT indicated (harm in mild disease)',r:'No corticosteroid therapy indicated in mild COVID-19 without oxygen requirement',ev:'A',ref:'RECOVERY Trial — increased mortality in non-O₂-requiring patients'}],
  moderate:[{r:'Dexamethasone 6 mg PO or IV daily × 10 days (if requiring supplemental O₂)',ev:'A',ref:'RECOVERY Trial, NEJM 2021 — NNT ~25 for supplemental O₂ group'}],
  severe:  [{r:'Dexamethasone 6 mg IV daily × 10 days (or until discharge if sooner)',ev:'A',ref:'RECOVERY Trial — NNT ~8 for mechanically ventilated patients'},{d:'Alternative if dexamethasone unavailable',r:'Hydrocortisone 50 mg IV q8h or methylprednisolone 32 mg/day',ev:'A',ref:'WHO REACT meta-analysis 2020'}],
  lifethreatening:[{r:'Dexamethasone 6 mg IV daily × 10 days + consider baricitinib or tocilizumab in cytokine storm',ev:'A',ref:'RECOVERY 2021; ACTT-2 / WHO Solidarity trials'}]
},
op:{
  label:'Organizing Pneumonia (OP/COP)',
  mild:    [{r:'Prednisone 0.5 mg/kg/day × 4–6 weeks, then taper over 6 months',ev:'B',ref:'ATS/ERS ILD Guidelines'}],
  moderate:[{r:'Prednisone 0.75–1 mg/kg/day (max 60 mg) × 4–8 weeks, then slow taper over 6–12 months',ev:'B',ref:'ATS/ERS; Travis WD et al.'}],
  severe:  [{d:'IV induction then oral',r:'Methylprednisolone 1 mg/kg IV daily × 3–5 days → Prednisone 1 mg/kg/day × 4–8 weeks → slow taper 6–12 months',ev:'B',ref:'ATS/ERS ILD Guidelines 2022'}],
  lifethreatening:[{r:'Methylprednisolone 1000 mg IV × 3 days → Prednisone 1 mg/kg/day; consider IVIG if no improvement',ev:'C',ref:'Expert consensus'}]
},
ici_lung:{
  label:'ICI Pneumonitis',
  mild:    [{r:'Withhold ICI. Prednisone 1 mg/kg/day if Grade 2 persists after 1–2 weeks monitoring',ev:'B',ref:'ESMO/SITC ICI Toxicity 2023'}],
  moderate:[{r:'Hold ICI. Prednisone 1–2 mg/kg/day; taper over 4–6 weeks',ev:'B',ref:'ESMO 2023; SITC 2021'}],
  severe:  [{r:'Permanently discontinue ICI. Methylprednisolone 2 mg/kg IV daily; if no improvement at 48 h: add infliximab 5 mg/kg or IVIG',ev:'B',ref:'ESMO 2023 Grade 3–4'}],
  lifethreatening:[{r:'ICU. MP 2 mg/kg IV + infliximab 5 mg/kg IV stat + IVIG 2 g/kg over 5 days',ev:'C',ref:'Expert consensus; ESMO 2023 Grade 4'}]
},
gca:{
  label:'Giant Cell Arteritis (GCA)',
  mild:    [{d:'No truly mild GCA — high risk of irreversible blindness',r:'Prednisone 1 mg/kg/day (minimum 40–60 mg/day) × 4 weeks, then slow taper',ev:'A',ref:'ACR/EULAR GCA 2021'}],
  moderate:[{r:'Prednisone 1 mg/kg/day (max 60 mg) × 4 weeks, then taper over 12–18 months',ev:'A',ref:'ACR/EULAR GCA 2021'},{d:'Tocilizumab allows faster taper',r:'Consider tocilizumab 162 mg SC weekly or 8 mg/kg IV q4 weeks to enable faster GC taper',ev:'A',ref:'GiACTA Trial, NEJM 2017'}],
  severe:  [{d:'Visual symptoms / imminent blindness',r:'Methylprednisolone 500–1000 mg IV × 3 days FIRST, THEN prednisone 1 mg/kg/day; ophthalmology emergency',ev:'B',ref:'ACR/EULAR GCA 2021; BSR 2020'}],
  lifethreatening:[{r:'IV MP 1000 mg × 3 days immediately; ophthalmology and vascular surgery on standby',ev:'B',ref:'ACR/EULAR 2021 — irreversible vision loss may occur within hours'}]
},
pmr:{
  label:'Polymyalgia Rheumatica (PMR)',
  mild:    [{r:'Prednisone 12.5–15 mg/day; taper by 2.5 mg every 4 weeks to 10 mg, then 1 mg every 4–8 weeks',ev:'A',ref:'EULAR PMR 2015 / ACR 2021'}],
  moderate:[{r:'Prednisone 15–25 mg/day × 4 weeks, then reduce by 2.5 mg/4 weeks to 10 mg, then 1 mg/4–8 weeks. Total duration 12–24 months',ev:'A',ref:'EULAR PMR 2015'}],
  severe:  [{d:'Severely elevated inflammatory markers, functional dependency',r:'Prednisone 25 mg/day initially; check CRP/ESR monthly; consider IL-6 inhibitor if refractory',ev:'B',ref:'EULAR 2015; ACR PMR 2021'}],
  lifethreatening:[{d:'If concurrent GCA suspected',r:'Treat as GCA (1 mg/kg/day ± IV pulse). Vascular imaging urgently.',ev:'B',ref:'ACR/EULAR 2021'}]
},
sle:{
  label:'SLE / Systemic Lupus Erythematosus',
  mild:    [{r:'Prednisone 0.25–0.5 mg/kg/day (max 30 mg/day); taper once stable',ev:'B',ref:'EULAR SLE 2023'}],
  moderate:[{r:'Prednisone 0.5 mg/kg/day (max 40 mg) × 4–6 weeks, then taper to maintenance ≤5 mg/day',ev:'B',ref:'EULAR SLE 2023; ACR 2019'}],
  severe:  [{d:'Nephritis, CNS, haematological crisis',r:'Methylprednisolone 500 mg IV × 3 days → Prednisone 1 mg/kg/day (max 60 mg); add HCQ baseline',ev:'B',ref:'EULAR SLE 2023; KDIGO 2024 (nephritis)'}],
  lifethreatening:[{d:'Severe CNS, thrombocytopenia (<20k), DAH',r:'Methylprednisolone 1000 mg IV × 3 days; consider IVIG 2 g/kg, plasma exchange, or belimumab/rituximab',ev:'B',ref:'EULAR 2023; SLICC 2021'}]
},
anca:{
  label:'ANCA-Associated Vasculitis',
  mild:    [{r:'Prednisone 0.5–1 mg/kg/day + rituximab or cyclophosphamide induction',ev:'A',ref:'ACR/EULAR ANCA 2022 — steroids always combined with steroid-sparing agent'}],
  moderate:[{r:'Prednisone 1 mg/kg/day (max 60 mg) + rituximab 375 mg/m² × 4 or CYC; PEXIVAS taper: <5 mg by 3 months',ev:'A',ref:'PEXIVAS Trial NEJM 2020; ACR/EULAR 2022'}],
  severe:  [{d:'GN, pulmonary haemorrhage, mononeuritis multiplex',r:'Methylprednisolone 500–1000 mg IV × 3 days → Prednisone 1 mg/kg/day. Add plasma exchange if DAH or rapidly progressive GN',ev:'A',ref:'PEXIVAS NEJM 2020; ACR/EULAR 2022'}],
  lifethreatening:[{d:'Alveolar haemorrhage, dialysis-dependent',r:'MP 1000 mg IV × 3 days + rituximab + consider plasma exchange (7 sessions over 14 days)',ev:'B',ref:'ACR/EULAR 2022; MEPEX trial'}]
},
myositis:{
  label:'Inflammatory Myositis (DM/PM)',
  mild:    [{r:'Prednisone 0.5 mg/kg/day; add MTX or AZA early as steroid-sparing',ev:'B',ref:'EULAR/ACR Myositis 2019'}],
  moderate:[{r:'Prednisone 1 mg/kg/day (max 80 mg) × 4–6 weeks; add MTX 15–25 mg/week or AZA 2–3 mg/kg/day',ev:'B',ref:'EULAR 2019'}],
  severe:  [{d:'Rapidly progressive ILD, dysphagia, rhabdomyolysis',r:'Methylprednisolone 500–1000 mg IV × 3 days → Prednisone 1 mg/kg/day; add IVIG 2 g/kg if refractory',ev:'B',ref:'EULAR 2019; ACR 2022 update'}],
  lifethreatening:[{r:'MP 1000 mg IV × 3 days + IVIG 2 g/kg; consider rituximab or tacrolimus for ILD; monitor CK, CRP, pulmonary function',ev:'C',ref:'Expert consensus; EULAR 2019'}]
},
ra:{
  label:'Rheumatoid Arthritis (Bridge Therapy)',
  mild:    [{r:'Prednisone 5–10 mg/day as bridge to DMARD; target ≤5 mg/day within 3 months',ev:'A',ref:'EULAR RA 2022; ACR RA 2021'}],
  moderate:[{r:'Prednisone 10–15 mg/day × 4–6 weeks, then reduce as DMARD takes effect. Avoid long-term >5 mg/day.',ev:'A',ref:'EULAR RA 2022 — GC not recommended as monotherapy'}],
  severe:  [{d:'Active synovitis, erosive disease, bridging to biologic',r:'Prednisone 15–20 mg/day; consider IM triamcinolone 80 mg if unable to take PO; aim to taper within 3–6 months',ev:'A',ref:'EULAR 2022'}],
  lifethreatening:[{d:'Systemic vasculitis / pericarditis complicating RA',r:'Methylprednisolone 500–1000 mg IV × 3 days; treat as systemic vasculitis',ev:'B',ref:'EULAR 2022'}]
},
ms:{
  label:'Multiple Sclerosis Relapse',
  mild:    [{d:'Minor relapse may not require treatment — discuss with neurologist',r:'Consider methylprednisolone 1000 mg IV × 3 days or 500 mg IV × 5 days if functionally significant',ev:'A',ref:'AAN/ECTRIMS — speeds recovery, does not alter long-term disability'}],
  moderate:[{r:'Methylprednisolone 1000 mg IV daily × 3–5 days (no taper required)',ev:'A',ref:'AAN 2018; ECTRIMS 2014. PO MP 625 mg/day non-inferior (COPOUSEP trial)'}],
  severe:  [{r:'Methylprednisolone 1000 mg IV × 5 days; if incomplete response at 3 weeks consider plasma exchange (5–7 sessions)',ev:'A',ref:'AAN; Keegan BM et al. (plasma exchange)'}],
  lifethreatening:[{d:'Tumefactive MS, Marburg variant',r:'MP 1000 mg IV × 5 days + plasma exchange 5–7 sessions + neurological ICU support',ev:'C',ref:'Expert consensus'}]
},
adem:{
  label:'Autoimmune Encephalitis / ADEM',
  mild:    [{r:'Methylprednisolone 1000 mg IV × 3–5 days → Prednisone 1 mg/kg/day × 4 weeks → taper over 3–6 months',ev:'B',ref:'Expert consensus; AAN guideline (autoimmune encephalitis) 2021'}],
  moderate:[{r:'MP 1000 mg IV × 5 days → Prednisone 1 mg/kg/day × 4–6 weeks → 6-month taper',ev:'B',ref:'AAN 2021; ECTRIMS'},{d:'Add IVIG if incomplete response',r:'If no response at day 5: IVIG 2 g/kg over 5 days or plasma exchange',ev:'B',ref:'AAN 2021'}],
  severe:  [{r:'MP 1000 mg IV × 5 days + IVIG 2 g/kg simultaneously; ICU monitoring',ev:'B',ref:'AAN 2021'}],
  lifethreatening:[{r:'Triple therapy: MP 1000 mg IV × 5 days + IVIG 2 g/kg + plasma exchange. Rituximab or mycophenolate for refractory cases.',ev:'C',ref:'Expert consensus; AAN 2021'}]
},
uc:{
  label:'Ulcerative Colitis (ASUC)',
  mild:    [{r:'Prednisone 40 mg PO daily; consider budesonide 9 mg/day for mild-moderate',ev:'A',ref:'ECCO IBD 2023'}],
  moderate:[{r:'Prednisone 40 mg PO daily; if not responding in 3–5 days: hospitalise for IV therapy',ev:'A',ref:'ECCO 2023'}],
  severe:  [{d:'Truelove & Witts severe criteria: >6 bloody stools/day + systemic features',r:'Hydrocortisone 100 mg IV q6h × 3–5 days (Truelove & Witts protocol)',ev:'A',ref:'ECCO 2023; Truelove & Witts 1955 (landmark)'},{d:'Day 3 rescue if not responding',r:'If no response by day 3: add ciclosporin 2 mg/kg/day or infliximab 5 mg/kg; colectomy if day 7 failure',ev:'A',ref:'ECCO 2023; Ho et al.'}],
  lifethreatening:[{d:'Toxic megacolon, perforation risk',r:'Hydrocortisone 100 mg IV q6h + emergent colorectal surgery consult; colectomy if megacolon or perforation',ev:'A',ref:'ECCO 2023; BSG guidelines'}]
},
crohn:{
  label:"Crohn's Disease Active Flare",
  mild:    [{r:'Prednisone 40 mg PO daily × 4 weeks; taper 5 mg/week. Or budesonide 9 mg/day for ileocaecal disease (fewer systemic AE)',ev:'A',ref:'ECCO 2023'}],
  moderate:[{r:'Prednisone 40–60 mg/day × 4–8 weeks; taper by 5 mg/week. Add azathioprine or methotrexate as steroid-sparing',ev:'A',ref:'ECCO 2023 — GC not for maintenance in Crohn'}],
  severe:  [{r:'Prednisone 60 mg/day or methylprednisolone 40 mg IV/day; biological therapy (infliximab, adalimumab) strongly recommended to avoid steroid dependency',ev:'A',ref:'ECCO 2023'}],
  lifethreatening:[{d:'Septic complications, obstruction, fistula',r:'IV methylprednisolone 40–60 mg/day; surgical consult urgently; NPO + nutrition support',ev:'B',ref:'ECCO 2023; ESPEN'}]
},
shock:{
  label:'Septic Shock',
  mild:    [{d:'Septic shock by definition requires vasopressors — no mild category',r:'Not applicable: septic shock always requires vasopressors. Steroids indicated if NE >0.25 mcg/kg/min.',ev:'A',ref:'Surviving Sepsis Campaign 2021'}],
  moderate:[{d:'Vasopressor-dependent (NE 0.1–0.25 mcg/kg/min)',r:'Hydrocortisone 200 mg/day IV continuous infusion or 50 mg IV q6h',ev:'B',ref:'Surviving Sepsis 2021 (Class 2B); ADRENAL trial NEJM 2018'}],
  severe:  [{r:'Hydrocortisone 200 mg/day IV + Fludrocortisone 50 mcg PO/NG daily',ev:'A',ref:'APROCCHSS Trial NEJM 2018 — mortality benefit with HC+Fludro in refractory septic shock'},{d:'Duration: until vasopressors weaned',r:'Continue until vasopressor-free × 24h, then taper over 48h',ev:'A',ref:'Surviving Sepsis 2021'}],
  lifethreatening:[{r:'HC 200 mg/day IV + fludrocortisone 50 mcg/day. If not responding: consider adrenal crisis (check cortisol/ACTH stim). Methylene blue for catecholamine-refractory vasoplegia.',ev:'A',ref:'APROCCHSS; Surviving Sepsis 2021'}]
},
vasoplegia:{
  label:'Vasoplegic Syndrome (Post-CPB)',
  mild:    [{r:'NE first-line. If NE >0.1 mcg/kg/min: add vasopressin 0.03 U/min. Hydrocortisone 200 mg/day IV if refractory.',ev:'B',ref:'Bojar RM 6th ed; Post-cardiac surgery vasoplegia consensus'}],
  moderate:[{r:'Hydrocortisone 200 mg/day IV (50 mg q6h or continuous). Add vasopressin 0.03 U/min. Consider methylene blue 1.5 mg/kg IV if persistent.',ev:'B',ref:'Bojar RM; Consensus statement on vasoplegia 2019'}],
  severe:  [{r:'Hydrocortisone 300 mg/day IV + vasopressin 0.04 U/min + methylene blue 1.5–2 mg/kg IV. Exclude adrenal crisis (random cortisol). Wean as vasopressors reduce.',ev:'B',ref:'Post-cardiac surgery SIRS/vasoplegia management; Bojar 6th ed'}],
  lifethreatening:[{r:'Triple vasopressor + HC 300 mg/day + methylene blue. If post-protamine: epinephrine + diphenhydramine for anaphylaxis component. Venoarterial ECMO if unresponsive.',ev:'C',ref:'Expert consensus; Bojar RM'}]
},
adrenal_crisis:{
  label:'Adrenal Crisis',
  mild:    [{d:'Pre-crisis / sick-day rules',r:'Double oral hydrocortisone for duration of illness. If vomiting (unable to take oral): IM hydrocortisone 100 mg immediately then seek emergency care.',ev:'A',ref:'Endocrine Society AI CPG 2016'}],
  moderate:[{r:'Hydrocortisone 100 mg IV bolus → 50 mg IV q6–8h + 0.9% NaCl 500 mL–1 L IV',ev:'A',ref:'Endocrine Society 2016; ESE 2020'}],
  severe:  [{r:'Hydrocortisone 100 mg IV bolus IMMEDIATELY (do not wait for cortisol result) → 200 mg/24h IV continuous or 50 mg IV q6h. 0.9% NaCl 1 L over 30–60 min. Treat precipitant.',ev:'A',ref:'Endocrine Society AI CPG 2016'},{d:'Monitoring',r:'BGL hourly; Na/K q4–6h; BP continuous. Transition to oral HC when clinically stable (typically 24–48h).',ev:'A',ref:'Endocrine Society 2016'}],
  lifethreatening:[{r:'Hydrocortisone 100 mg IV bolus stat + 200 mg/24h continuous + 2 L 0.9% NaCl. 50% glucose if BGL <3.5. ICU level care. Identify and treat precipitant (sepsis, MI, surgery).',ev:'A',ref:'Endocrine Society 2016; ESE 2020'}]
},
transplant_reject:{
  label:'Cardiac Transplant Rejection (Acute Cellular)',
  mild:    [{d:'Grade 1R — if haemodynamically stable',r:'Intensify oral immunosuppression; prednisone increase to 1 mg/kg/day × 3–5 days then taper to maintenance',ev:'B',ref:'ISHLT 2010; IHLST 2016 update'}],
  moderate:[{d:'Grade 2R',r:'Methylprednisolone 500 mg IV × 3 days → Prednisone 1 mg/kg/day × 2 weeks → taper to maintenance over 4–6 weeks',ev:'B',ref:'ISHLT 2010'}],
  severe:  [{d:'Grade 2R/3R with haemodynamic compromise',r:'Methylprednisolone 1000 mg IV × 3 days; consider ATG or OKT3 for steroid-refractory rejection; mechanical support if required',ev:'B',ref:'ISHLT 2010; Kobashigawa JA'}],
  lifethreatening:[{d:'Haemodynamic compromise / AMR',r:'MP 1000 mg IV × 3 days + IVIG 2 g/kg + plasma exchange (5–7 sessions) for AMR. IABP/VA-ECMO bridge to recovery or retransplant.',ev:'C',ref:'ISHLT 2010; AMR consensus 2017'}]
},
anaphylaxis:{
  label:'Anaphylaxis',
  mild:    [{d:'Epinephrine is ALWAYS first-line. Steroids are adjunct only.',r:'Hydrocortisone 200 mg IV (adjunct to epinephrine); may prevent biphasic reaction',ev:'B',ref:'WAO Anaphylaxis Guidelines 2020 — steroids not first-line, evidence for biphasic prevention uncertain'}],
  moderate:[{r:'Epinephrine IM 0.5 mg FIRST, then hydrocortisone 200 mg IV or methylprednisolone 125 mg IV',ev:'B',ref:'WAO 2020; EAACI 2021'}],
  severe:  [{r:'Epinephrine infusion + hydrocortisone 200 mg IV q6h. Observe minimum 24h for biphasic reactions.',ev:'B',ref:'WAO 2020; EAACI 2021 — biphasic reactions occur in 1–20%'}],
  lifethreatening:[{d:'Refractory anaphylaxis / cardiovascular collapse',r:'Epinephrine infusion + hydrocortisone 200 mg q4h + consider IVIG 2 g/kg for refractory cases. VA-ECMO if cardiac arrest.',ev:'C',ref:'Expert consensus; WAO 2020'}]
}
};

function selInd(ind, el) {
  wizInd = ind;
  document.querySelectorAll('#wp1 .wiz-opt').forEach(e => e.classList.remove('sel'));
  el.classList.add('sel');
  const nb = document.getElementById('wizNextInd');
  nb.style.opacity = '1'; nb.style.pointerEvents = 'auto';
}

function selSev(sev, el) {
  wizSev = sev;
  document.querySelectorAll('#wp2 .sev-btn').forEach(e => e.classList.remove('sel'));
  el.classList.add('sel');
  const nb = document.getElementById('wizNextSev');
  nb.style.opacity = '1'; nb.style.pointerEvents = 'auto';
}

function wizNext(step) {
  if (step === 0) {
    const infx = document.getElementById('wInfx').value;
    if (infx === 'yes') {
      if (!confirm('\u26a0\ufe0f Active untreated infection detected. High-dose systemic steroids are relatively contraindicated without concomitant antimicrobial treatment. Proceed only after confirming antimicrobial therapy is initiated or the clinical benefit clearly outweighs risk. Continue?')) return;
    }
  }
  if (step === 1 && !wizInd) return;
  if (step === 2) { showProtoResult(); }
  document.querySelectorAll('.wiz-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.wiz-step').forEach((s, i) => {
    s.classList.remove('active');
    if (i <= step) s.classList.add('done');
  });
  const nextPanel = document.getElementById('wp' + (step + 1));
  const nextStep  = document.getElementById('ws' + (step + 1));
  if (nextPanel) nextPanel.classList.add('active');
  if (nextStep) { nextStep.classList.remove('done'); nextStep.classList.add('active'); }
}

function wizBack(step) {
  document.querySelectorAll('.wiz-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.wiz-step').forEach((s, i) => {
    s.classList.remove('active', 'done');
    if (i < step - 1) s.classList.add('done');
  });
  const prevPanel = document.getElementById('wp' + (step - 1));
  const prevStep  = document.getElementById('ws' + (step - 1));
  if (prevPanel) prevPanel.classList.add('active');
  if (prevStep) prevStep.classList.add('active');
}

function wizReset() {
  wizInd = null; wizSev = null;
  document.querySelectorAll('.wiz-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.wiz-step').forEach(s => s.classList.remove('active','done'));
  document.getElementById('wp0').classList.add('active');
  document.getElementById('ws0').classList.add('active');
  document.querySelectorAll('#wp1 .wiz-opt').forEach(e => e.classList.remove('sel'));
  document.querySelectorAll('#wp2 .sev-btn').forEach(e => e.classList.remove('sel'));
  const nb1 = document.getElementById('wizNextInd'), nb2 = document.getElementById('wizNextSev');
  nb1.style.opacity = '0.4'; nb1.style.pointerEvents = 'none';
  nb2.style.opacity = '0.4'; nb2.style.pointerEvents = 'none';
}

function showProtoResult() {
  const proto = PROTOCOLS[wizInd];
  if (!proto) return;
  const regimens = proto[wizSev] || proto.moderate || [];
  const wt = parseFloat(document.getElementById('wWt').value) || 70;
  const preg = document.getElementById('wPreg').value;
  const liver = document.getElementById('wLiver').value;
  const dm = document.getElementById('wDM').value;

  let html = '<h3>' + proto.label + ' &mdash; ' + wizSev.charAt(0).toUpperCase() + wizSev.slice(1) + ' severity</h3>';

  // Pregnancy warning
  if (preg === 'yes') {
    html += '<div class="box box-purple"><strong>\ud83e\udd30 Pregnancy:</strong> Hydrocortisone and prednisolone are preferred (high placental 11\u03b2-HSD2 inactivation). Avoid dexamethasone/betamethasone unless intentional foetal therapy. Monitor for gestational DM and pre-eclampsia.</div>';
  }
  if (liver === 'severe') {
    html += '<div class="box box-amber"><strong>\u26a0\ufe0f Severe hepatic impairment:</strong> Use prednisolone directly (not prednisone). Hydrocortisone and methylprednisolone are also safe alternatives. Avoid prednisone.</div>';
  }
  if (dm === 'yes') {
    html += '<div class="box box-red"><strong>\ud83d\udcca Diabetes mellitus:</strong> Anticipate significant postprandial hyperglycaemia. Monitor BGL 4\u20136-hourly. Consider NPH insulin at lunchtime with morning GC dosing, or basal-bolus regimen for IV/divided doses.</div>';
  }

  regimens.forEach((reg, i) => {
    html += '<div class="regimen-block">';
    if (reg.d) html += '<div class="reg-label">Option ' + (i+1) + (reg.d ? ' \u2014 ' + reg.d : '') + '</div>';
    html += '<div style="font-size:14px;margin:4px 0">' + reg.r + '</div>';
    html += '<div style="margin-top:6px"><span class="ev-pill ev-' + (reg.ev||'C') + '">Level ' + (reg.ev||'C') + '</span> <span style="font-size:11px;color:var(--muted)">' + (reg.ref||'') + '</span></div>';
    // Weight-based annotation
    if (reg.r.includes('mg/kg') && wt) {
      const match = reg.r.match(/([\d.]+)\s*mg\/kg/);
      if (match) {
        const calc = (parseFloat(match[1]) * wt).toFixed(0);
        html += '<div style="font-size:11.5px;color:var(--cyan);margin-top:4px">\ud83e\udeb6 For ' + wt + ' kg: ' + calc + ' mg/day</div>';
      }
    }
    html += '</div>';
  });

  html += '<div class="box box-cyan" style="margin-top:12px"><strong>\u26a0\ufe0f Clinical disclaimer:</strong> These regimens are illustrative summaries based on published guidelines. They do not replace clinical judgement or specialist input. Always verify with current guidelines and local protocols before prescribing.</div>';

  document.getElementById('wizResultContent').innerHTML = html;
}

// ══ STEROID DATA ═══════════════════════════════════════════════
const GC = {
  Hydrocortisone:     { equiv: 20, gc: 1, mc: 1 },
  Cortisone:          { equiv: 25, gc: 0.8, mc: 0.8 },
  Prednisone:         { equiv: 5, gc: 4, mc: 0.8 },
  Methylprednisolone: { equiv: 4, gc: 5, mc: 0.5 },
  Triamcinolone:      { equiv: 4, gc: 5, mc: 0 },
  Dexamethasone:      { equiv: 0.75, gc: 25, mc: 0 },
  Betamethasone:      { equiv: 0.6, gc: 27.5, mc: 0 }
};

// ══ TAB SWITCH ════════════════════════════════════════════════
const tabs=document.querySelectorAll('.tab');
const tgs=document.querySelectorAll('.tg');
function gt(i,b){
  tabs.forEach(t=>t.classList.remove('active'));
  tgs.forEach(t=>t.classList.remove('active'));
  tabs[i].classList.add('active');
  b.classList.add('active');
  window.scrollTo({top:0,behavior:'smooth'});
}

// ══ CONVERTER ════════════════════════════════════════════════
function convertSteroid() {
  const from = document.getElementById('convFrom').value;
  const dose = parseFloat(document.getElementById('convDose').value);
  const to   = document.getElementById('convTo').value;
  if (!dose || dose <= 0) return;

  const fromData = GC[from] || GC.Prednisone;
  const toData   = GC[to]   || GC.Dexamethasone;
  const predEquiv = dose / fromData.equiv * 5;
  const result   = dose / fromData.equiv * toData.equiv;

  const div = document.getElementById('convResult');
  div.style.display = 'block';
  document.getElementById('convMainResult').textContent =
    to + ': ' + result.toFixed(2) + ' mg/day';
  document.getElementById('convDetails').innerHTML =
    'Prednisone-equivalent: ' + predEquiv.toFixed(1) + ' mg/day<br>' +
    from + ' ' + dose + ' mg &rarr; Prednisone-equiv ' + predEquiv.toFixed(1) +
    ' mg &rarr; ' + to + ' ' + result.toFixed(2) + ' mg<br>' +
    '<small>GC potency: ' + from + ' ' + fromData.gc + 'x | ' + to + ' ' + toData.gc +
    'x (relative to hydrocortisone)</small>';
}

// ══ HPA CALCULATOR ════════════════════════════════════════════
function calcHPA() {
  const drug    = document.getElementById('hpaDrug').value;
  const dose    = parseFloat(document.getElementById('hpaDose').value);
  const weeks   = parseFloat(document.getElementById('hpaDuration').value);
  const timing  = document.getElementById('hpaTiming').value;

  if (!dose || !weeks) return;

  const drugData  = GC[drug] || GC.Prednisone;
  const predEquiv = dose / drugData.equiv * 5;

  let risk = 'low', explanation = [];

  if (weeks < 3) {
    risk = 'low';
    explanation.push('Duration <3 weeks — HPA suppression unlikely in most patients. Exceptions: repeated courses, evening dosing, megadoses, Cushingoid phenotype — use clinical judgement.');
  } else if (predEquiv < 10) {
    risk = 'low';
    explanation.push('Dose below 10 mg prednisone-equiv/day — low suppression risk.');
  } else if (predEquiv >= 20 || (predEquiv >= 10 && timing !== 'morning' && timing !== 'altday')) {
    risk = 'high';
    explanation.push('Dose ≥20 mg prednisone-equiv OR divided/evening dosing ≥10 mg for >3 weeks — significant HPA suppression expected.');
  } else {
    risk = 'intermediate';
    explanation.push('10–20 mg prednisone-equiv for >3 weeks — intermediate HPA suppression risk.');
  }

  if (timing === 'altday') {
    risk = risk === 'high' ? 'intermediate' : 'low';
    explanation.push('Alternate-day dosing reduces HPA suppression risk by one category.');
  }
  if (timing === 'evening') {
    explanation.push('Evening dosing maximally suppresses the nocturnal CRH surge — highest HPA suppression risk for a given dose.');
  }

  let pjpNote = '';
  if (predEquiv >= 20 && weeks >= 4) {
    pjpNote = '<br><span style="color:var(--amber);font-weight:700">⚠️ PJP Prophylaxis indicated:</span> ≥20 mg prednisone-equiv/day for ≥4 weeks → Cotrimoxazole 480 mg/day. Also screen HBV (HBsAg, HBcAb) and TB (IGRA) before continuing long-term therapy.';
  } else if (predEquiv >= 10 && weeks >= 4) {
    pjpNote = '<br><span style="color:var(--muted)">Consider PJP prophylaxis if additional immunosuppressant co-administered (rituximab, mycophenolate, alkylating agents).</span>';
  }
  const labels = { low: '🟢 Low Risk', intermediate: '🟡 Intermediate Risk', high: '🔴 High Risk' };
  const colours = { low: 'risk-low', intermediate: 'risk-mid', high: 'risk-high' };
  const advice = {
    low: 'Taper generally not required for HPA reasons. Can discontinue or reduce rapidly.',
    intermediate: 'Taper recommended. Test with morning cortisol before stopping. Consider Synacthen test.',
    high: 'Structured taper mandatory. Morning cortisol on reaching <5 mg/day. Synacthen test before complete cessation. Patient should carry steroid card.'
  };

  const div = document.getElementById('hpaResult');
  div.style.display = 'block';
  document.getElementById('hpaMainResult').innerHTML =
    '<span class="' + colours[risk] + '">' + labels[risk] + '</span>';
  document.getElementById('hpaDetails').innerHTML =
    'Prednisone-equivalent: <strong>' + predEquiv.toFixed(1) + ' mg/day</strong> × ' + weeks + ' weeks<br>' +
    explanation.join(' ') + '<br><br><strong>Recommendation:</strong> ' + advice[risk] + pjpNote;
}

// ══ STRESS DOSE ═══════════════════════════════════════════════
function calcStressDose() {
  const risk    = document.getElementById('sdRisk').value;
  const surgery = document.getElementById('sdSurgery').value;
  const dose    = parseFloat(document.getElementById('sdDose').value);
  const div     = document.getElementById('sdResult');
  div.style.display = 'block';

  let regimen = '', note = '';

  if (risk === 'low') {
    regimen = 'Continue usual corticosteroid dose. No additional stress dosing required.';
    note = 'Low HPA suppression risk — adrenal reserve expected to be adequate.';
  } else {
    const protocols = {
      minor:    'Continue usual dose. No additional supplementation required. Monitor for hypotension.',
      moderate: 'Hydrocortisone 50 mg IV at induction + 25 mg IV q8h × 24 h, then resume usual dose.',
      major:    'Hydrocortisone 100 mg IV at induction + 50 mg IV q8h × 48–72 h, then taper to usual dose over 1–3 days.',
      cardiac:  'Hydrocortisone 100 mg IV at induction + 50 mg IV q6–8h × 48–72 h. Many contemporary centres use a more conservative protocol: 100 mg induction + 50 mg q8h × 24 h only. Resume usual dose when stable. ⚠️ Protocols vary significantly between institutions — verify with local cardiac surgery / anaesthesia guidelines.'
    };
    regimen = protocols[surgery];
    note = 'Source: Endocrine Society Perioperative Management of Adrenal Insufficiency CPG 2024. Hydrocortisone preferred (has mineralocorticoid activity). Taper to usual dose as quickly as clinical condition allows.';
  }

  document.getElementById('sdMainResult').textContent = surgery.charAt(0).toUpperCase() + surgery.slice(1) + ' surgery:';
  document.getElementById('sdDetails').innerHTML =
    '<strong style="color:var(--cyan)">' + regimen + '</strong><br><br>' + note;
}

// ══ WEIGHT-BASED DOSE ════════════════════════════════════════
function calcWtBased() {
  const weight   = parseFloat(document.getElementById('wbWeight').value);
  const drug     = document.getElementById('wbDrug').value;
  const protocol = parseFloat(document.getElementById('wbProtocol').value);
  if (!weight) return;

  const drugData = GC[drug] || GC.Prednisone;
  // protocol is mg/kg/day in prednisone-equivalent
  const predEquivMg = weight * protocol;
  const actualMg = predEquivMg / 5 * drugData.equiv;
  const tablets5 = Math.round(actualMg / 5);

  const div = document.getElementById('wbResult');
  div.style.display = 'block';
  document.getElementById('wbMainResult').textContent =
    actualMg.toFixed(1) + ' mg/day of ' + drug;
  document.getElementById('wbDetails').innerHTML =
    'Prednisone-equivalent: <strong>' + predEquivMg.toFixed(1) + ' mg/day</strong> (' + protocol + ' mg/kg/day)<br>' +
    drug + ': ' + actualMg.toFixed(1) + ' mg/day' +
    (drug === 'Prednisone' ? ' ≈ ' + tablets5 + ' × 5 mg tablets daily' : '') + '<br>' +
    '<small>Based on actual (not ideal) body weight. For obese patients, consider using ideal body weight to avoid excessive dosing.</small>';
}

// ══ TAPER GENERATOR ══════════════════════════════════════════
const condCfg = {
  fast:      { noTaper:true, note:'Short burst: abrupt discontinuation appropriate in most patients. Resume inhaled GC as prescribed. If repeated courses or Cushingoid features present, assess clinically.' },
  gca:       { stepFn:d=>d>30?5:d>15?2.5:d>5?1:0.5, daysFn:d=>d>20?14:28, minDose:0,
               note:'GCA: very slow taper over 12–24 months (ACR/EULAR 2021). Monitor CRP/ESR monthly. Tocilizumab permits faster taper. Minimum treatment duration 12 months.' },
  pmr:       { stepFn:d=>d>15?2.5:d>10?2.5:d>5?1:0.5, daysFn:d=>d>10?28:56, minDose:0,
               note:'PMR: taper 2.5 mg/4 weeks to 10 mg, then 1 mg/4–8 weeks (EULAR 2015). ~50% relapse during taper. Monitor ESR/CRP monthly. Total duration 12–24 months.' },
  sle:       { stepFn:d=>d>30?5:d>15?2.5:d>5?1:0.5, daysFn:d=>28, minDose:5,
               note:'SLE often requires long-term low-dose maintenance (5 mg/day). Complete discontinuation may not be achievable. Hydroxychloroquine as steroid-sparing baseline.' },
  anca:      { stepFn:d=>d>20?5:d>10?2.5:d>5?1:0.5, daysFn:d=>14, minDose:0,
               note:'ANCA vasculitis (PEXIVAS): target <5 mg/day by 3 months (ACR/EULAR 2022). Rituximab or azathioprine as steroid-sparing agent.' },
  op:        { stepFn:d=>d>40?10:d>20?10:d>10?5:2.5, daysFn:d=>28, minDose:0,
               note:'Organizing pneumonia: taper slowly over 6–12 months. High relapse rate with rapid taper. CT at 3 and 6 months.' },
  transplant:{ stepFn:d=>d>20?5:2.5, daysFn:d=>14, minDose:5,
               note:'Transplant protocols vary by centre and organ. Do not modify without transplant team approval. Rejection risk with rapid taper.' },
  standard:  { stepFn:d=>d>40?10:d>20?5:d>10?2.5:d>5?1:0.5, daysFn:d=>d>20?7:d>10?14:28, minDose:0,
               note:'General-purpose taper. Adjust speed based on disease activity, symptoms, and HPA recovery.' }
};

function genTaper() {
  const drug      = document.getElementById('tapDrug').value;
  const startDose = parseFloat(document.getElementById('tapStart').value);
  const duration  = parseInt(document.getElementById('tapDuration').value);
  const condition = document.getElementById('tapCondition').value;
  if (!startDose || !duration) return;
  const drugData = GC[drug] || GC.Prednisone;
  const cfg = condCfg[condition] || condCfg.standard;
  const predEquivStart = startDose / drugData.equiv * 5;

  if (cfg.noTaper) {
    document.getElementById('tapResult').style.display = 'block';
    document.getElementById('tapContent').innerHTML =
      '<div class="result-main" style="color:var(--green)">No taper required in most cases</div>' +
      '<div class="box box-green" style="margin-top:10px">' + cfg.note + '</div>' +
      '<div class="box box-amber"><strong>Exceptions requiring individual assessment:</strong> Repeated courses within 3 months · Cushingoid phenotype · Evening or divided dosing · High-dose megabursts (&gt;80 mg/day). If in doubt: measure morning cortisol.</div>';
    return;
  }

  if (duration < 3 && condition === 'fast') {
    document.getElementById('tapResult').style.display = 'block';
    document.getElementById('tapContent').innerHTML =
      '<div class="result-main" style="color:var(--green)">No taper required</div>' +
      '<p>Course duration <3 weeks: can discontinue abruptly. HPA suppression unlikely.</p>';
    return;
  }

  // Generate schedule steps
  let schedule = [];
  let current = predEquivStart;
  let week = 0;
  week += duration;

  const getStep = (dose, cond) => cfg.stepFn(dose);
  const getDays = (dose, cond) => cfg.daysFn(dose);

  schedule.push({ week: week, dose: current, note: 'Starting dose (on this dose for ' + duration + ' weeks)' });

  let safetyLimit = 0;
  while (current > 0 && safetyLimit < 60) {
    safetyLimit++;
    const step = getStep(current, condition);
    const days = getDays(current, condition);
    const weeks = Math.round(days / 7);
    const next = Math.max(0, Math.round((current - step) * 10) / 10);
    week += weeks;
    if (next <= 0) {
      schedule.push({ week: week, dose: 0, note: 'STOP' });
      break;
    }
    schedule.push({ week: week, dose: next, note: weeks + (weeks === 1 ? ' week at this dose' : ' weeks at this dose') });
    current = next;
  }

  // Convert back to actual drug doses
  let html = '<div class="result-main">' + drug + ' tapering schedule — ' + schedule.length + ' steps</div>';
  html += '<div class="result-sub" style="margin-bottom:12px">Starting: ' + startDose + ' mg/day ' + drug +
    ' (' + predEquivStart.toFixed(1) + ' mg prednisone-equiv). Estimated total duration: ~' + (week - duration) + ' weeks to complete taper.</div>';
  html += '<div class="tw" style="margin:0"><table class="taper-table">';
  html += '<thead><tr><th>Week</th><th>' + drug + ' dose</th><th>Prednisone-equiv</th><th>Notes</th></tr></thead><tbody>';

  schedule.forEach(s => {
    const actualDose = s.dose === 0 ? 0 : (s.dose / 5 * drugData.equiv);
    const cls = s.dose === 0 ? 'color:var(--red)' : s.dose <= 10 ? 'color:var(--amber)' : '';
    html += '<tr><td>Week ' + s.week + '</td><td style="' + cls + ';font-weight:700">' +
      (s.dose === 0 ? 'STOP' : actualDose.toFixed(1) + ' mg/day') + '</td><td>' +
      (s.dose === 0 ? '' : s.dose.toFixed(1) + ' mg/day') + '</td><td>' + s.note + '</td></tr>';
  });

  html += '</tbody></table></div>';
  html += '<div class="box box-amber" style="margin-top:10px"><strong>Note:</strong> This is an algorithmic estimate. Taper speed should be adjusted based on disease activity, HPA recovery, and patient symptoms. Consider measuring morning cortisol when reaching doses below 5 mg prednisone-equivalent/day.</div>';

  if (cfg.note) html += '<div class="box box-blue" style="margin-top:8px"><strong>Protocol note:</strong> ' + cfg.note + '</div>';
  html += '<div class="box box-amber" style="margin-top:6px"><strong>⚠️ Illustrative taper estimate only — not a prescription.</strong> Adjust based on disease activity, HPA recovery, and specialist input. Check morning cortisol when reaching &lt;5 mg prednisone-equivalent/day.</div>';
  document.getElementById('tapResult').style.display = 'block';
  document.getElementById('tapContent').innerHTML = html;
}
