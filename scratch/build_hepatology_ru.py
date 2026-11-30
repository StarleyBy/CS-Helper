# -*- coding: utf-8 -*-
import os

html_content = """<!DOCTYPE html>
<html lang="ru">
<head>
<!--
metadata:
  title: "Гепатология и печеночная дисфункция в кардиохирургии и ОРИТ"
  tags: [hepatology, cirrhosis, jaundice, meld, ascites, sbp, hrs, encephalopathy, coagulopathy, rotem, icu]
  visible: true
-->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Печеночная дисфункция и цирроз в кардиохирургии и ОРИТ — Справочник врача</title>
<style>
/* ─── TOKENS ───────────────────────────────────────────────────── */
:root {
  --bg:#070d1a;--bg2:#0d1627;--bg3:#111e35;--bg4:#162440;
  --rim:rgba(255,255,255,0.07);--glass:rgba(255,255,255,0.025);
  --text:#e2eaf8;--muted:#7b90b8;--dim:#4a5a78;

  --gold:#f0c040;--gold2:#c99a20;
  --red:#e85555;--red-dim:rgba(232,85,85,0.15);
  --green:#42c47a;--green-dim:rgba(66,196,122,0.12);
  --blue:#4c9fff;--blue-dim:rgba(76,159,255,0.12);
  --amber:#f59e0b;--amber-dim:rgba(245,158,11,0.12);
  --teal:#2dd4bf;--teal-dim:rgba(45,212,191,0.12);
  --purple:#a78bfa;--purple-dim:rgba(167,139,250,0.12);

  --r:14px;--r2:22px;
}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--text);font-family:'Segoe UI', system-ui, -apple-system, sans-serif;font-size:14.5px;line-height:1.7;overflow-x:hidden}
::selection{background:rgba(240,192,64,.3);color:#fff}

/* ─── HEADER ───────────────────────────────────────────────────── */
.header{position:sticky;top:0;z-index:300;background:rgba(7,13,26,.95);backdrop-filter:blur(20px);border-bottom:1px solid var(--rim)}
.header-inner{display:flex;align-items:center;padding:12px 24px;gap:12px}
.logo{font-size:17px;font-weight:800;color:var(--gold);line-height:1.1}
.logo small{display:block;font-weight:400;font-size:10px;color:var(--muted)}

/* TAB GRID */
.tab-grid-wrap{
  background:var(--bg2);
  border-bottom:2px solid var(--rim);
  padding:14px 20px;
  position:sticky;top:53px;z-index:200;
}
.tab-grid{
  display:grid;
  grid-template-columns:repeat(10,1fr);
  gap:6px;
  max-width:1440px;
  margin:0 auto;
}
.tg-btn{
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  gap:5px;
  background:var(--bg3);
  border:1px solid var(--rim);
  border-radius:12px;
  padding:10px 6px 8px;
  cursor:pointer;
  transition:all .18s;
  min-height:64px;
}
.tg-btn:hover{border-color:rgba(240,192,64,.4);background:rgba(240,192,64,.06)}
.tg-btn.active{background:rgba(240,192,64,.14);border-color:var(--gold);box-shadow:0 0 0 1px var(--gold)}
.tg-icon{font-size:18px;line-height:1}
.tg-label{font-size:9.5px;font-weight:600;color:var(--muted);text-align:center;line-height:1.3;letter-spacing:.01em}
.tg-btn.active .tg-label{color:var(--gold)}
.tg-btn:hover .tg-label{color:var(--text)}

@media(max-width:860px){
  .tab-grid-wrap{padding:10px 12px;top:49px}
  .tab-grid{grid-template-columns:repeat(5,1fr)}
  .tg-btn{padding:8px 4px 6px;min-height:56px;border-radius:10px}
  .tg-icon{font-size:16px}
  .tg-label{font-size:9px}
}
@media(max-width:400px){
  .tab-grid{gap:4px}
  .tg-btn{min-height:52px;padding:6px 3px}
  .tg-icon{font-size:15px}
  .tg-label{font-size:8.5px}
}

.page{max-width:1440px;margin:0 auto;padding:28px 24px 80px}
.tab{display:none}.tab.active{display:block}

.sh{margin-bottom:28px}
.sh h2{font-size:28px;font-weight:800;color:var(--gold);display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.sh p{color:var(--muted);font-size:13.5px;margin-top:5px;max-width:800px}

/* ─── GRID HELPERS ─────────────────────────────────────────────── */
.g2{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:20px}
.g3{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
.g4{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.g12{display:grid;grid-template-columns:1fr 2fr;gap:20px}
.g21{display:grid;grid-template-columns:2fr 1fr;gap:20px}

/* ─── CARD ──────────────────────────────────────────────────────── */
.card{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);padding:24px;position:relative;overflow:hidden}
.card::before{content:'';position:absolute;inset:0;background:var(--glass);pointer-events:none}
.card-title{font-size:18px;margin-bottom:14px;display:flex;align-items:center;gap:10px}
.card-accent-red .card-title{color:var(--red)}
.card-accent-green .card-title{color:var(--green)}
.card-accent-blue .card-title{color:var(--blue)}
.card-accent-amber .card-title{color:var(--amber)}
.card-accent-teal .card-title{color:var(--teal)}
.card-accent-purple .card-title{color:var(--purple)}
.card-accent-gold .card-title{color:var(--gold)}
.card p,.card li{color:var(--muted);font-size:14px;line-height:1.7}
.card ul,.card ol{padding-left:18px}
.card li{margin-bottom:5px}
.card-accent-red{border-top:3px solid var(--red)}
.card-accent-green{border-top:3px solid var(--green)}
.card-accent-blue{border-top:3px solid var(--blue)}
.card-accent-amber{border-top:3px solid var(--amber)}
.card-accent-teal{border-top:3px solid var(--teal)}
.card-accent-purple{border-top:3px solid var(--purple)}
.card-accent-gold{border-top:3px solid var(--gold)}

/* ─── PEARL / ALERT ─────────────────────────────────────────────── */
.pearl{background:rgba(240,192,64,0.07);border:1px solid rgba(240,192,64,0.25);border-left:4px solid var(--gold);border-radius:0 var(--r) var(--r) 0;padding:14px 18px;margin:20px 0;font-size:13.5px;color:var(--text)}
.pearl strong{color:var(--gold)}
.alert-red{background:var(--red-dim);border-left:4px solid var(--red);border-radius:0 var(--r) var(--r) 0;padding:14px 18px;margin:20px 0;font-size:13.5px;color:var(--text)}
.alert-red strong{color:var(--red)}
.alert-blue{background:var(--blue-dim);border-left:4px solid var(--blue);border-radius:0 var(--r) var(--r) 0;padding:14px 18px;margin:20px 0;font-size:13.5px;color:var(--text)}
.alert-blue strong{color:var(--blue)}
.alert-green{background:var(--green-dim);border-left:4px solid var(--green);border-radius:0 var(--r) var(--r) 0;padding:14px 18px;margin:20px 0;font-size:13.5px;color:var(--text)}
.alert-green strong{color:var(--green)}

/* ─── TABLE ──────────────────────────────────────────────────────── */
.tbl-wrap{overflow-x:auto;border-radius:var(--r);border:1px solid var(--rim);margin:16px 0}
table{width:100%;border-collapse:collapse;font-size:13px}
th{background:var(--bg3);color:var(--gold);font-weight:600;padding:10px 14px;text-align:left;border-bottom:1px solid var(--rim);letter-spacing:.03em}
td{padding:9px 14px;border-bottom:1px solid var(--rim);color:var(--muted);vertical-align:top}
tr:last-child td{border-bottom:none}
tr:hover td{background:rgba(255,255,255,0.02)}
.up{color:var(--red)}.dn{color:var(--green)}.nc{color:var(--muted)}
td strong{color:var(--text)}

/* ─── BADGE ──────────────────────────────────────────────────────── */
.badge{display:inline-block;font-size:10px;font-weight:700;padding:2px 8px;border-radius:40px;letter-spacing:.06em;margin-right:4px;margin-bottom:4px}
.badge-red{background:var(--red-dim);color:var(--red)}
.badge-green{background:var(--green-dim);color:var(--green)}
.badge-blue{background:var(--blue-dim);color:var(--blue)}
.badge-amber{background:var(--amber-dim);color:var(--amber)}
.badge-teal{background:var(--teal-dim);color:var(--teal)}
.badge-gold{background:rgba(240,192,64,0.12);color:var(--gold)}
.badge-purple{background:var(--purple-dim);color:var(--purple)}

.divider{height:1px;background:var(--rim);margin:32px 0}

/* ─── PARAMETER STRIP (glance card) ─────────────────────────────── */
.glance-strip{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0}
.glance-pill{background:var(--bg3);border:1px solid var(--rim);border-radius:40px;padding:8px 16px;font-size:12.5px;color:var(--muted);display:flex;align-items:center;gap:8px}
.glance-pill b{color:var(--text)}
.glance-pill .arrow-up{color:var(--red)}
.glance-pill .arrow-dn{color:var(--green)}

/* ─── EFFECT TREE ────────────────────────────────────────────────── */
.tree{font-family:'Courier New', Courier, monospace;font-size:13px;line-height:1.9;background:var(--bg);border:1px solid var(--rim);border-radius:var(--r);padding:18px 22px;color:var(--muted);overflow-x:auto;white-space:pre}
.tree .node{color:var(--text)}
.tree .up{color:var(--red)}.tree .dn{color:var(--green)}

/* ─── INTERACTIVE SIM ────────────────────────────────────────────── */
.sim-panel{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);padding:24px;margin-bottom:24px}
.sim-top{display:grid;grid-template-columns:1fr auto;gap:20px;align-items:start}
.canvas-wrap{background:var(--bg);border:1px solid var(--rim);border-radius:var(--r);overflow:hidden;min-height:280px;display:flex;align-items:center;justify-content:center}
canvas{display:block;max-width:100%;height:auto}
.sliders{display:flex;flex-direction:column;gap:16px;min-width:230px}
.mode-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}
.mode-btn{background:var(--bg3);border:1px solid var(--rim);border-radius:10px;padding:8px 10px;font-size:11.5px;font-weight:600;color:var(--muted);cursor:pointer;text-align:center;transition:all .15s}
.mode-btn:hover{border-color:var(--gold);color:var(--text)}
.mode-btn.active{background:rgba(240,192,64,.14);border-color:var(--gold);color:var(--gold)}
.sl-row{display:flex;flex-direction:column;gap:6px}
.sl-label{display:flex;justify-content:space-between;font-size:12px;font-weight:600;color:var(--text)}
.sl-label span:last-child{font-family:'Courier New', Courier, monospace;color:var(--gold)}
input[type=range]{width:100%;accent-color:var(--gold);height:4px;cursor:pointer}
.diag-box{margin-top:16px;background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:14px 18px}
.diag-box .dline{font-size:12.5px;margin-bottom:6px;color:var(--muted)}
.diag-box .dline b{color:var(--gold)}
.diag-box .dline:last-child{margin-bottom:0}

/* ─── DECISION TREE TOOL ─────────────────────────────────────────── */
.dt-panel{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);padding:24px}
.dt-q{font-size:16px;color:var(--text);margin-bottom:16px;font-weight:600}
.dt-opts{display:flex;flex-direction:column;gap:8px;margin-bottom:16px}
.dt-opt{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:10px 16px;cursor:pointer;font-size:14px;color:var(--muted);transition:all .15s;text-align:left;width:100%}
.dt-opt:hover{border-color:var(--gold);color:var(--text)}
.dt-result{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:16px 20px;margin-top:8px}
.dt-result.res-ok{border-color:var(--green);background:var(--green-dim)}
.dt-result.res-caution{border-color:var(--amber);background:var(--amber-dim)}
.dt-result.res-no{border-color:var(--red);background:var(--red-dim)}
.dt-trail{font-size:11.5px;color:var(--dim);margin-bottom:14px;line-height:1.6}
.dt-restart{margin-top:14px;background:var(--bg4);border:1px solid var(--rim);border-radius:var(--r);padding:8px 16px;cursor:pointer;color:var(--muted);font-size:12.5px}
.dt-restart:hover{color:var(--gold);border-color:var(--gold)}

/* ─── CALCULATORS ────────────────────────────────────────────────── */
.calc-card{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:18px 20px}
.calc-card h4{font-size:13.5px;color:var(--gold);margin-bottom:12px}
.calc-row{display:flex;align-items:center;gap:8px;margin-bottom:10px;font-size:12.5px}
.calc-row label{flex:1;color:var(--muted)}
.calc-row input{width:90px;background:var(--bg);border:1px solid var(--rim);border-radius:6px;padding:5px 8px;color:var(--text);font-family:'Courier New', Courier, monospace;font-size:12.5px}
.calc-out{margin-top:10px;padding:10px 12px;background:var(--bg);border-radius:8px;font-family:'Courier New', Courier, monospace;font-size:14px;color:var(--gold);text-align:center}
.calc-out .unit{font-size:10px;color:var(--dim);display:block;margin-top:2px}

.formula{font-family:'Courier New', Courier, monospace;background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:12px 18px;margin:12px 0;font-size:13px;color:var(--teal);display:block}

/* ─── KEY POINTS LIST ────────────────────────────────────────────── */
.kp-list{list-style:none;padding:0;margin:0}
.kp-list li{display:flex;gap:10px;align-items:flex-start;padding:10px 0;border-bottom:1px solid var(--rim);font-size:14px;color:var(--muted)}
.kp-list li:last-child{border-bottom:none}
.kp-list .dot{width:8px;height:8px;border-radius:50%;flex-shrink:0;margin-top:7px}

/* ─── FLOW / ALGORITHM DIAGRAM ───────────────────────────────────── */
.flow{display:flex;flex-direction:column;align-items:center;gap:4px;margin:16px 0}
.flow-step{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:10px 18px;font-size:13px;color:var(--text);text-align:center;min-width:220px}
.flow-step.warn{border-color:var(--red);background:var(--red-dim);color:var(--red)}
.flow-arrow{color:var(--dim);font-size:16px;line-height:1}

.footnote{text-align:center;font-size:12px;color:var(--dim);padding:40px 20px 0;border-top:1px solid var(--rim);margin-top:60px}

/* ─── RESPONSIVE ─────────────────────────────────────────────────── */
@media(max-width:900px){
  .g12,.g21{grid-template-columns:1fr}
  .sim-top{grid-template-columns:1fr}
  .sliders{flex-direction:column}
  .header-inner{padding:10px 16px}
  .page{padding:20px 16px 60px}
  .sh h2{font-size:24px}
}
</style>
</head>
<body>

<header class="header">
  <div class="header-inner">
    <div class="logo">
      🟡 Гепатология в кардиохирургии и ОРИТ
      <small>Печеночная дисфункция, «шоковая печень», застойная гепатопатия, цирроз и желтуха — Руководство дежурного врача</small>
    </div>
  </div>
</header>

<div class="tab-grid-wrap">
  <div class="tab-grid" id="tabGrid">
    <button class="tg-btn active" onclick="gt(0,this)"><span class="tg-icon">⚡</span><span class="tg-label">Экспресс-оценка</span></button>
    <button class="tg-btn" onclick="gt(1,this)"><span class="tg-icon">🟡</span><span class="tg-label">Дифдиагноз желтухи</span></button>
    <button class="tg-btn" onclick="gt(2,this)"><span class="tg-icon">📊</span><span class="tg-label">Тяжесть цирроза и ОПечН</span></button>
    <button class="tg-btn" onclick="gt(3,this)"><span class="tg-icon">💧</span><span class="tg-label">Асцит и СБП</span></button>
    <button class="tg-btn" onclick="gt(4,this)"><span class="tg-icon">🩸</span><span class="tg-label">Варикозные кровотечения</span></button>
    <button class="tg-btn" onclick="gt(5,this)"><span class="tg-icon">🧠</span><span class="tg-label">Печеночная энцефалопатия</span></button>
    <button class="tg-btn" onclick="gt(6,this)"><span class="tg-icon">🫘</span><span class="tg-label">ГРС и ОПП</span></button>
    <button class="tg-btn" onclick="gt(7,this)"><span class="tg-icon">🩹</span><span class="tg-label">Коагулопатия и процедуры</span></button>
    <button class="tg-btn" onclick="gt(8,this)"><span class="tg-icon">💊</span><span class="tg-label">Лаборатория, ЛС и абстиненция</span></button>
    <button class="tg-btn" onclick="gt(9,this)"><span class="tg-icon">🧮</span><span class="tg-label">Калькуляторы и шкалы</span></button>
  </div>
</div>

<main class="page">

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 0: AT A GLANCE -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab active" id="t0">
  <div class="sh">
    <h2>⚡ Печеночная дисфункция и цирроз — Экспресс-оценка</h2>
    <p>Клинический алгоритм для дежурного реаниматолога и кардиохирурга: экспресс-дифференциация желтухи, быстрая стратификация тяжести печеночной недостаточности, синдромы ОРИТ («шоковая печень», застойная гепатопатия, постперфузионный гемолиз) и распознавание неотложных декомпенсаций.</p>
  </div>

  <div class="g21">
    <div class="card card-accent-gold">
      <div class="card-title">🩺 Клиническое мышление дежурного врача в кардиореанимации</div>
      <p>Большинство экстренных вызовов к пациенту с патологией печени укладывается в типичные синдромные сценарии. Точная идентификация клинического сценария определяет всю дальнейшую тактику:</p>
      <div class="glance-strip">
        <div class="glance-pill">🩸 <b>ЖКТ-кровотечение (варикозное / язвенное)</b></div>
        <div class="glance-pill">🧠 <b>Спутанность сознания / печеночная энцефалопатия</b></div>
        <div class="glance-pill">🌡️ <b>Лихорадка + напряженный асцит (подозрение на СБП)</b></div>
        <div class="glance-pill">🫘 <b>Острое повреждение почек (рост креатинина / олигурия)</b></div>
        <div class="glance-pill">🩹 <b>Коагулопатия / кровотечение перед инвазивной процедурой</b></div>
        <div class="glance-pill">🟡 <b>Остро возникшая желтуха / билирубинемия после ИК</b></div>
        <div class="glance-pill">💔 <b>Острая ПЖ-недостаточность / СНСВ («шоковая печень» / застой)</b></div>
      </div>
      <div class="pearl"><strong>Первый вопрос при любом из этих клинических сценариев:</strong> развилась ли острая декомпенсация хронической печеночной недостаточности (ACLF: кровотечение, инфекция/СБП, ОПП, энцефалопатия) или мы имеем дело с вторичным кардиогенным органным повреждением (ишемический гепатит при синдроме малого сердечного выброса, застойная гепатопатия при дисфункции правого желудочка, массивный гемолиз после ИК)? В кардиохирургии и ОРИТ печеночная дисфункция практически всегда отражает состояние системной гемодинамики и органной перфузии — лечите пациента и гемодинамику в целом, а не изолированную цифру в лабораторном бланке!</div>
    </div>

    <div class="card card-accent-blue">
      <div class="card-title">📋 Компенсированный vs Декомпенсированный цирроз</div>
      <div class="tbl-wrap" style="margin:0">
        <table>
          <tr><th></th><th>Компенсированный</th><th>Декомпенсированный</th></tr>
          <tr><td><strong>Определение</strong></td><td>Отсутствие клинических осложнений: нет асцита, варикозных кровотечений, энцефалопатии и печеночной желтухи</td><td>Появление любого из признаков: асцит, кровотечение из ВРВП, печеночная энцефалопатия, выраженная желтуха</td></tr>
          <tr><td><strong>Медиана выживаемости</strong></td><td>~12 лет</td><td>~2 года</td></tr>
          <tr><td><strong>Значение на дежурстве</strong></td><td>Любая новая декомпенсация — тревожный маркер (sentinel event): немедленная госпитализация в ОРИТ, поиск триггера</td><td>Каждое повторное событие (вторичная декомпенсация) резко ухудшает периоперационный прогноз и выживаемость</td></tr>
        </table>
      </div>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g3">
    <div class="card">
      <div class="card-title">Причины дисфункции печени в кардиохирургии</div>
      <ul>
        <li><strong>Застойная гепатопатия</strong> («мускатная печень», кардиальный цирроз) при тяжелой правожелудочковой недостаточности (ПЖ-недостаточность), трикуспидальной недостаточности, констриктивном перикардите</li>
        <li><strong>Ишемический гепатит («шоковая печень»)</strong> при синдроме малого сердечного выброса (СНСВ), кардиогенном шоке, остановке сердца, длительном ИК</li>
        <li><strong>Постперфузионный гемолиз и синдром билирубинемии после ИК</strong> и массивного гемолиза (разрушение эритроцитов роликовым насосом, оксигенатором, отсосом)</li>
        <li>Алкогольная болезнь печени (стеатогепатит, алкогольный цирроз)</li>
        <li>Метаболически-ассоциированная жировая болезнь печени (МАЖБП / MASLD / НАЖБП)</li>
        <li>Хронические вирусные гепатиты (B, C, Delta)</li>
        <li>Лекарственные гепатопатии (амиодарон, антибиотики, парацетамол)</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Типичные триггеры острой декомпенсации в ОРИТ</div>
      <ul>
        <li>Инфекции (спонтанный бактериальный перитонит, пневмония на ИВЛ, ИМВП, сепсис)</li>
        <li>Кровотечения из верхних отделов ЖКТ (ВРВП, острые эрозии и стресс-язвы)</li>
        <li>Гиповолемия / форсированный диурез (избыток петлевых диуретиков)</li>
        <li>Запор (задержка аммиака и бактериальных метаболитов в кишке)</li>
        <li>Седативные препараты, бензодиазепины, опиоиды (кумуляция при печеночной дисфункции)</li>
        <li>Электролитные сдвиги (гипокалиемия, метаболический алкалоз, гипонатриемия)</li>
        <li>Нефротоксины, НПВП, рентгеноконтрастные вещества</li>
        <li>Тромбоз воротной вены (ТВВ), тромбоз печеночных вен</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Желтуха — экспресс-триаж за 30 секунд</div>
      <div class="tree">Общий билирубин ↑
    │
    ├─ Прямой (конъюгированный) ↑↑ → Паренхиматозная / холестатическая
    │        → «Шоковая печень», застой, сепсис, ЛС, механический блок
    │        → Печеночные ферменты (АЛТ, АСТ, ЩФ, ГГТ) + УЗИ ОБП
    │
    └─ Непрямой (неконъюгированный) ↑↑ → Гемолиз / с-м Жильбера
             → Постперфузионный гемолиз после ИК, парапротезная фистула, гематомы
             → Гаптоглобин (↓), ЛДГ (↑), ретикулоциты (↑), мазок крови</div>
    </div>
  </div>

  <div class="alert-red" style="margin-top:20px"><strong>Красные флаги, требующие немедленной эскалации терапии:</strong> Кровавая рвота («кофейной гущей») или мелена у пациента с подозрением на варикозные вены пищевода, остро возникшая спутанность сознания с «хлопающим» тремором (астериксис), лихорадка на фоне напряженного асцита (подозрение на СБП), быстро прогрессирующее ОПП (риск ГРС), синдром малого сердечного выброса с лактат-ацидозом и многократным скачком трансаминаз АЛТ/АСТ > 1000 Ед/л (ишемический гепатит), либо активное кровотечение с выраженной коагулопатией перед экстренным хирургическим вмешательством. Все эти состояния подробно разобраны в соответствующих тематических вкладках справочника.</div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 1: JAUNDICE WORKUP -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t1">
  <div class="sh">
    <h2>🟡 Желтуха — Диагностический алгоритм и специфика кардиохирургии</h2>
    <p>Двухэтапная дифференциальная диагностика: сначала фракция билирубина (неконъюгированный против конъюгированного), затем биохимический профиль печеночных ферментов (гепатоцеллюлярный против холестатического), с учетом гемодинамики, искусственного кровообращения и гемолиза.</p>
  </div>

  <div class="card card-accent-gold">
    <div class="card-title">Метаболизм билирубина — топическая локализация блока</div>
    <div class="tree">Распад гема (селезенка, РЭС) → Неконъюгированный билирубин (непрямой)
        │  (водонепроницаем, прочно связан с альбумином, нет фильтрации почками)
        ▼
   Захват гепатоцитами + конъюгация (фермент УГТ1А1 / UGT1A1)
        │
        ▼
Конъюгированный билирубин (прямой) — водорастворим, фильтруется в мочу
        │
        ▼
   Экскреция в желчные пути → кишечник → стеркобилин (окрашивает кал)
                                       → уробилиноген → реабсорбция / выведение с мочой</div>
    <div class="g3" style="margin-top:16px">
      <div class="pearl" style="margin:0"><strong>↑ Неконъюгированный (непрямой):</strong> гиперпродукция (массивный механический гемолиз после ИК, парапротезная фистула, распад гематом, гемотрансфузии) или нарушение захвата/конъюгации (синдром Жильбера, Криглера-Найяра) — блок <em>выше</em> экскреторной системы печени. Моча обычной окраски, кал нормального цвета.</div>
      <div class="alert-blue" style="margin:0"><strong>↑ Конъюгированный (прямой):</strong> повреждение гепатоцитов (ишемический гепатит, токсический некроз) или билиарная обструкция/холестаз (холедохолитиаз, застойная гепатопатия, септический холестаз) — блок <em>внутри</em> или <em>ниже</em> печени. Моча темная («цвета темного пива»), кал может быть ахоличным.</div>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g3">
    <div class="card card-accent-teal">
      <div class="card-title">Надпеченочная (прегепатическая)</div>
      <p><strong style="color:var(--text)">Механизм:</strong> гиперпродукция билирубина или нарушение конъюгации при интактных желчевыводящих путях.</p>
      <ul>
        <li><strong>Постперфузионный гемолиз после ИК</strong> (механическое разрушение эритроцитов роликовым/центрифужным насосом, оксигенатором, отсосом)</li>
        <li><strong>Механический гемолиз на протезах клапанов</strong> (парапротезная фистула с высокой скоростью сдвига, тромбоз протеза)</li>
        <li>Массивные трансфузии донорских эритроцитов с укороченным сроком жизни</li>
        <li>Рассасывание обширных гематом (средостение, плевральная полость)</li>
        <li>Синдром Жильбера (доброкачественный дефект УГТ1А1, манифестирующий при периоперационном стрессе, голодании, наркозе)</li>
      </ul>
      <p style="margin-top:8px"><strong style="color:var(--text)">Диагностика:</strong> ОАК, мазок крови (шизоциты), гаптоглобин (резко снижен), ЛДГ (значительно повышена), ретикулоцитоз, свободный гемоглобин плазмы, прямая проба Кумбса.</p>
    </div>
    <div class="card card-accent-amber">
      <div class="card-title">Печеночная (гепатоцеллюлярная)</div>
      <p><strong style="color:var(--text)">Механизм:</strong> острое повреждение или гибель гепатоцитов с массивным выходом ферментов цитолиза (АЛТ/АСТ >> ЩФ).</p>
      <ul>
        <li><strong>Ишемический гепатит («шоковая печень»)</strong> при СНСВ, кардиогенном шоке, гипоперфузии на ИК, остановке кровообращения (пик АСТ/АЛТ > 1000–5000 Ед/л, АЛТ/ЛДГ &lt; 1,5)</li>
        <li>Лекарственное поражение печени (DILI: амиодарон, парацетамол, ингаляционные анестетики, антибиотики)</li>
        <li>Острая декомпенсация хронической печеночной недостаточности (ACLF)</li>
        <li>Вирусные гепатиты (A, B, C, E), тяжелый алкогольный гепатит</li>
        <li>Аутоиммунный гепатит, болезнь Вильсона-Коновалова</li>
      </ul>
    </div>
    <div class="card card-accent-red">
      <div class="card-title">Подпеченочная (холестатическая)</div>
      <p><strong style="color:var(--text)">Механизм:</strong> нарушение оттока желчи на уровне синусоидов, внутрипеченочных канальцев или магистральных протоков (ЩФ/ГГТ >> АЛТ/АСТ).</p>
      <ul>
        <li><strong>Застойная гепатопатия / кардиальный цирроз</strong> при тяжелой правожелудочковой недостаточности (высокое ЦВД, тяжелая трикуспидальная недостаточность, выпот в перикард, констриктивный перикардит)</li>
        <li><strong>Сепсис-индуцированный внутрипеченочный холестаз</strong> (цитокиновое ингибирование транспортеров желчных кислот в ОРИТ)</li>
        <li><strong>Механическая желтуха:</strong> холедохолитиаз, стриктуры протоков, опухоли (холангиокарцинома, рак головки поджелудочной железы)</li>
        <li>Острый бескаменный холецистит (типичен для критических больных в ОРИТ на фоне парентерального питания и ишемии)</li>
        <li>Первичный билиарный холангит (ПБХ), первичный склерозирующий холангит (ПСХ)</li>
      </ul>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card">
      <div class="card-title">R-коэффициент (R-ratio) — дифференциация биохимического профиля</div>
      <div class="formula">R = (ALT ÷ ALT_ULN) / (ALP ÷ ALP_ULN)</div>
      <div class="tbl-wrap" style="margin:12px 0 0">
        <table>
          <tr><th>Значение R</th><th>Биохимический профиль повреждения</th></tr>
          <tr><td><strong>R ≥ 5</strong></td><td><strong>Гепатоцеллюлярный</strong> (ишемический гепатит, токсический некроз, острый вирусный гепатит)</td></tr>
          <tr><td><strong>R ≤ 2</strong></td><td><strong>Холестатический</strong> (застойная гепатопатия, механическая обструкция, септический холестаз)</td></tr>
          <tr><td><strong>2 &lt; R &lt; 5</strong></td><td><strong>Смешанный</strong> (синдромы перехлеста, сепсис, комплексное кардиохирургическое повреждение)</td></tr>
        </table>
      </div>
    </div>
    <div class="card">
      <div class="card-title">Первичное обследование при желтухе в кардиохирургическом стационаре</div>
      <ul class="kp-list">
        <li><span class="dot" style="background:var(--gold)"></span><strong>Биохимический профиль:</strong> общий и прямой билирубин, АЛТ, АСТ, ЩФ, ГГТ, ЛДГ, гаптоглобин, сывороточный альбумин, МНО/ПВ</li>
        <li><span class="dot" style="background:var(--gold)"></span><strong>Общий анализ крови:</strong> гемоглобин, шизоцитоз (гемолиз), тромбоцитопения (гиперспленизм при портальной гипертензии), лейкоцитоз со сдвигом (сепсис, холангит)</li>
        <li><span class="dot" style="background:var(--gold)"></span><strong>УЗИ органов брюшной полости с дуплексным сканированием сосудов:</strong> метод 1-й линии — оценка диаметра холедоха (дилатация > 6–7 мм указывает на блок), структуры печени, асцита, проходимости воротной вены, диаметра НПВ и печеночных вен (застойный генез)</li>
        <li><span class="dot" style="background:var(--gold)"></span><strong>При холестазе и дилатации протоков:</strong> экстренная МРХПГ или КТ ОБП с болюсным контрастированием для верификации уровня и генеза механического блока</li>
        <li><span class="dot" style="background:var(--gold)"></span><strong>При гепатоцеллюлярном типе:</strong> вирусные серологии (HBsAg, anti-HCV, anti-HAV IgM), токсикологический скрининг, концентрация парацетамола в сыворотке при подозрении на токсичность</li>
      </ul>
    </div>
  </div>

  <div class="pearl" style="margin-top:20px"><strong>Изолированная гипербилирубинемия с нормальными уровнями АЛТ, АСТ, ЩФ и нормальной прямой фракцией</strong> у стабильного пациента чаще всего отражает доброкачественный синдром Жильбера — требует разъяснительной беседы и динамического наблюдения, а не экстренных инвазивных исследований в ночные часы.</div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 2: CIRRHOSIS SEVERITY -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t2">
  <div class="sh">
    <h2>📊 Оценка тяжести цирроза и острой печеночной недостаточности: Child-Pugh, MELD-Na, MELD 3.0 и критерии King's College</h2>
    <p>Количественные шкалы определяют прогноз выживаемости, периоперационный риск кардиохирургического вмешательства, очередность в листе ожидания трансплантации и абсолютные показания к экстренным мерам при фульминантной печеночной недостаточности.</p>
  </div>

  <div class="sim-panel">
    <div class="card-title" style="margin-bottom:14px">⚖️ Калькулятор шкалы Чайлд-Тюркотт-Пью (Child-Pugh)</div>
    <div id="cpCalc"></div>
    <div class="diag-box" id="cpResult" style="margin-top:16px">
      <div class="dline"><b>Сумма баллов:</b> <span id="cpScore">5</span> баллов — <b>Класс <span id="cpClass">A</span></b></div>
      <div class="dline"><b>Приблизительная 1-летняя выживаемость:</b> <span id="cpSurv1">100%</span> &nbsp;|&nbsp; <b>2-летняя:</b> <span id="cpSurv2">85%</span></div>
    </div>
  </div>

  <div class="sim-panel">
    <div class="card-title" style="margin-bottom:4px">🧮 Калькулятор MELD-Na (Model for End-Stage Liver Disease с натрием)</div>
    <p style="color:var(--muted);font-size:12.5px;margin-bottom:16px">Применяется для стратификации риска летальности и приоритета в листе ожидания трансплантации печени. Единицы: билирубин и креатинин в мг/дл (1 мг/дл билирубина = 17,1 мкмоль/л; 1 мг/дл креатинина = 88,4 мкмоль/л), натрий в мэкв/л (ммоль/л).</p>
    <div class="g4">
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">Общий билирубин (мг/дл)</label>
        <input type="number" id="meldBili" value="2.0" step="0.1" style="width:100%">
      </div>
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">МНО (INR)</label>
        <input type="number" id="meldINR" value="1.3" step="0.1" style="width:100%">
      </div>
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">Креатинин сыворотки (мг/дл)</label>
        <input type="number" id="meldCr" value="1.0" step="0.1" style="width:100%">
      </div>
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">Натрий сыворотки (мэкв/л или ммоль/л)</label>
        <input type="number" id="meldNa" value="137" step="1" style="width:100%">
      </div>
    </div>
    <label style="display:flex;align-items:center;gap:8px;margin-top:14px;font-size:13px;color:var(--muted)">
      <input type="checkbox" id="meldDialysis" style="width:auto"> Проведение диализа ≥2 раз за предшествующую неделю (или продленная ЗПТ ≥24 ч) — уровень креатинина фиксируется на значении 4,0 мг/дл (353,6 мкмоль/л)
    </label>
    <div class="diag-box" id="meldResult" style="margin-top:16px">
      <div class="dline"><b>Базовый MELD:</b> <span id="meldRaw">–</span></div>
      <div class="dline"><b>Скорректированный MELD-Na:</b> <span id="meldNaScore">–</span></div>
      <div class="dline"><b>Приблизительная 90-дневная летальность:</b> <span id="meldMortality">–</span></div>
    </div>
  </div>

  <div class="g2">
    <div class="card card-accent-purple">
      <div class="card-title">🧬 Шкала MELD 3.0 (обновление консенсуса UNOS/OPTN)</div>
      <ul>
        <li><strong>Устранение гендерного неравенства:</strong> у женщин мышечная масса меньше, поэтому исходный креатинин ниже, что искусственно занижало баллы MELD-Na при одинаковой тяжести почечной дисфункции. В MELD 3.0 женский пол дает дополнительную балльную прибавку.</li>
        <li><strong>Включение сывороточного альбумина:</strong> отражает нутритивный статус, степень саркопении и печеночно-клеточную недостаточность.</li>
        <li><strong>Формула MELD 3.0:</strong> учитывает пол, билирубин, МНО, креатинин, натрий, альбумин и межпараметрические взаимодействия.</li>
        <li><strong>Значение в кардиохирургии:</strong> при баллах MELD / MELD-Na > 15 летальность при кардиохирургических вмешательствах с ИК возрастает до 25–40%, при баллах > 20 плановые операции на открытом сердце, как правило, противопоказаны (рассматривается эндоваскулярное лечение TAVI/TEER или трансплантация).</li>
      </ul>
    </div>

    <div class="card card-accent-red">
      <div class="card-title">🏛️ Критерии Королевского колледжа (King's College Criteria, KCC) при острой печеночной недостаточности (ОПечН)</div>
      <p style="margin-bottom:8px">Критерии Королевского колледжа (King's College Criteria) — золотой стандарт определения абсолютных показаний к экстренной трансплантации печени при сверхострой печеночной недостаточности (фульминантный гепатит, массивный некроз гепатоцитов, «шоковая печень»):</p>
      <p style="color:var(--gold);font-weight:600;margin-bottom:4px">Парацетамол-индуцированная ОПечН:</p>
      <ul style="margin-bottom:10px">
        <li>Артериальный pH &lt; 7,30 после адекватной волемической гидратации (независимо от стадии энцефалопатии), <strong>ИЛИ</strong></li>
        <li>Триада одновременно: МНО &gt; 6,5 (ПВ &gt; 100 с) <strong>+</strong> Креатинин сыворотки &gt; 300 мкмоль/л (3,4 мг/дл) <strong>+</strong> Печеночная энцефалопатия III–IV стадии</li>
      </ul>
      <p style="color:var(--gold);font-weight:600;margin-bottom:4px">Не-парацетамоловая ОПечН (ишемический гепатит, лекарственный, вирусный):</p>
      <ul>
        <li>МНО &gt; 6,5 (ПВ &gt; 100 с), <strong>ИЛИ</strong></li>
        <li>Любые 3 из 5 следующих критериев:
          <ol style="padding-left:18px;margin-top:4px">
            <li>Возраст &lt; 10 лет или &gt; 40 лет</li>
            <li>Неблагоприятная этиология (лекарственное поражение DILI, идиопатический гепатит)</li>
            <li>Интервал от появления желтухи до манифестации энцефалопатии &gt; 7 суток</li>
            <li>МНО &gt; 3,5 (ПВ &gt; 50 с)</li>
            <li>Сывороточный билирубин &gt; 300 мкмоль/л (17,5 мг/дл)</li>
          </ol>
        </li>
      </ul>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card">
      <div class="card-title">Для чего подходит (и не подходит) шкала Child-Pugh</div>
      <ul>
        <li>Простой клинический инструмент у постели больного, не требующий сложных расчетов</li>
        <li>Ориентировочно оценивает общий прогноз и периоперационный риск (Класс A — умеренный риск кардиохирургии, Класс B — высокий риск [летальность 20–30%], Класс C — крайне высокий риск [летальность > 50%])</li>
        <li>Слабые стороны: субъективность градации асцита и энцефалопатии («эффект потолка»); не применяется для распределения органов в трансплантологии</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Для чего применяется шкала MELD-Na</div>
      <ul>
        <li>Официальный стандарт распределения донорских органов в листе ожидания трансплантации печени</li>
        <li>Объективная, строго воспроизводимая шкала на основе стандартных лабораторных тестов</li>
        <li>Диапазон баллов ограничен от 6 до 40; значения за пределами физиологических границ усекаются</li>
        <li>Прогностическое значение имеет не только абсолютный балл, но и скорость его нарастания (ΔMELD) в серийных анализах</li>
      </ul>
    </div>
  </div>

  <div class="pearl"><strong>Ни одна расчетная шкала не должна служить единственным основанием для клинического решения.</strong> Пациент класса Child-Pugh A может иметь массивное прорывное кровотечение из варикозных вен, а пациент с высокими баллами MELD на фоне стабилизированной гемодинамики может успешно перенести необходимое вмешательство при должной периоперационной защите. Используйте шкалы для объективизации тяжести и динамики, а не в качестве замены всестороннего клинического осмотра пациента.</div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 3: ASCITES & SBP -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t3">
  <div class="sh">
    <h2>💧 Асцит и спонтанный бактериальный перитонит (СБП)</h2>
    <p>Ступенчатая диуретическая терапия, техника терапевтического лапароцентеза с защитой альбумином и протокол неотложной диагностики и лечения СБП.</p>
  </div>

  <div class="g3" style="margin-bottom:20px">
    <div class="card"><div class="card-title">Степень 1 (минимальный)</div><p>Легкий — выявляется только при ультразвуковом исследовании (УЗИ).</p></div>
    <div class="card"><div class="card-title">Степень 2 (умеренный)</div><p>Умеренный — симметричное увеличение живота, притупление перкуторного звука в покатых местах.</p></div>
    <div class="card"><div class="card-title">Степень 3 (напряженный)</div><p>Выраженный / массивный — резкое растяжение передней брюшной стенки, куполообразный живот, ограничение подвижности диафрагмы, дыхательная недостаточность на ИВЛ.</p></div>
  </div>

  <div class="sim-panel">
    <div class="card-title" style="margin-bottom:4px">🧮 Калькулятор SAAG (сывороточно-асцитического альбуминового градиента)</div>
    <p style="color:var(--muted);font-size:12.5px;margin-bottom:16px">Ключевой тест для патофизиологической классификации генеза асцита. Единицы: г/дл (1 г/дл = 10 г/л).</p>
    <div class="g3">
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">Альбумин сыворотки крови (г/дл)</label>
        <input type="number" id="saagSerum" value="3.0" step="0.1" style="width:100%">
      </div>
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">Альбумин асцитической жидкости (г/дл)</label>
        <input type="number" id="saagAscites" value="1.2" step="0.1" style="width:100%">
      </div>
    </div>
    <div class="diag-box" id="saagResult" style="margin-top:16px">
      <div class="dline"><b>Значение SAAG:</b> <span id="saagValue">1.8</span> г/дл</div>
      <div class="dline"><b>Интерпретация:</b> <span id="saagInterp">≥1.1 г/дл — подтверждает наличие портальной гипертензии</span></div>
    </div>
  </div>

  <div class="g2">
    <div class="card card-accent-teal">
      <div class="card-title">SAAG ≥ 1,1 г/дл (наличие портальной гипертензии)</div>
      <ul>
        <li><strong>Цирроз печени</strong> (наиболее частая причина; общий белок асцита обычно &lt; 2,5 г/дл)</li>
        <li><strong>Кардиальный асцит / застойная сердечная недостаточность / констриктивный перикардит</strong> (характерен высокий общий белок асцита &gt; 2,5 г/дл!)</li>
        <li>Синдром Бадда-Киари (острый тромбоз печеночных вен)</li>
        <li>Тромбоз воротной вены</li>
        <li>Массивное метастатическое поражение печени</li>
      </ul>
    </div>
    <div class="card card-accent-amber">
      <div class="card-title">SAAG &lt; 1,1 г/дл (отсутствие портальной гипертензии)</div>
      <ul>
        <li>Перитонеальный канцероматоз (карциноматоз брюшины)</li>
        <li>Туберкулезный перитонит</li>
        <li>Панкреатогенный асцит (панкреатит, псевдокиста)</li>
        <li>Нефротический синдром (тяжелая гипоальбуминемия)</li>
        <li>Аутоиммунный серозит (СКВ и др.)</li>
      </ul>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card card-accent-red">
      <div class="card-title">🚨 Спонтанный бактериальный перитонит (СБП)</div>
      <p style="margin-bottom:6px"><strong style="color:var(--text)">Диагностический критерий:</strong> абсолютное количество нейтрофилов (полиморфноядерных лейкоцитов, ПМЯЛ) в асцитической жидкости <strong>≥ 250 в 1 мкл</strong> (≥ 0,25 × 10⁹/л) при отсутствии интраабдоминального хирургического источника инфекции.</p>
      <p style="margin-bottom:6px"><strong style="color:var(--text)">Показания к экстренному диагностическому лапароцентезу:</strong></p>
      <ul>
        <li>Лихорадка, боли в животе, напряжение брюшной стенки</li>
        <li>Остро возникшая или прогрессирующая печеночная энцефалопатия</li>
        <li>Необъяснимое острое повреждение почек (ОПП) или артериальная гипотензия</li>
        <li>Кровотечение из верхних отделов ЖКТ (пункция показана даже при полном отсутствии абдоминальной симптоматики)</li>
        <li>Любая экстренная госпитализация пациента с асцитом в ОРИТ</li>
      </ul>
      <div class="pearl" style="margin-top:12px"><strong>Низкий порог для диагностического лапароцентеза.</strong> СБП может протекать со стертой картиной или вообще без локальных перитонеальных симптомов. Выполнение лапароцентеза при любой необъяснимой декомпенсации — непреложный стандарт оказания помощи.</div>
    </div>

    <div class="card">
      <div class="card-title">Протокол лечения верифицированного СБП</div>
      <ul>
        <li><strong style="color:var(--text)">Эмпирическая антибактериальная терапия:</strong> цефалоспорины III поколения (<strong>цефотаксим 2 г в/в каждые 8 ч</strong> или <strong>цефтриаксон 2 г в/в 1 раз в сутки</strong>) до получения результатов бакпосева; при нозокомиальном заражении в ОРИТ — расширение спектра (пиперациллин/тазобактам или меропенем)</li>
        <li><strong style="color:var(--text)">Внутривенная инфузия 20% альбумина:</strong> <strong>1,5 г/кг в 1-е сутки и 1,0 г/кг на 3-и сутки</strong> — достоверно снижает частоту развития гепаторенального синдрома с 30% до 10% и значительно повышает выживаемость, особенно при билирубине &gt; 4 мг/дл или креатинине &gt; 1 мг/дл</li>
        <li>Контрольный лапароцентез через 48 часов при неполном клиническом ответе для подтверждения снижения цитоза нейтрофилов более чем на 25%</li>
        <li>Немедленная отмена нефротоксичных агентов, НПВП и неселективных бета-блокаторов на период активного СБП и ОПП</li>
      </ul>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card">
      <div class="card-title">Ступенчатая диуретическая терапия асцита</div>
      <ul>
        <li><strong>Ограничение натрия:</strong> поваренная соль &lt; 2 г/сутки (&lt; 88 ммоль Na/сут). Ограничение жидкости требуется только при гипонатриемии разведения (&lt; 125 ммоль/л)</li>
        <li><strong>Комбинация первого выбора:</strong> <strong>Спиронолактон + Фуросемид в соотношении 100 мг : 40 мг</strong> 1 раз в сутки утром (поддерживает нормокалиемию)</li>
        <li><strong>Титрование дозы:</strong> ступенчатое удвоение каждые 3–5 дней с сохранением соотношения 100:40 (200:80 мг, затем 300:120 мг, макс. до 400:160 мг/сут)</li>
        <li><strong>Целевой темп снижения веса:</strong> 0,5 кг/сут (без периферических отеков) или до 1,0 кг/сут (при сопутствующих отеках)</li>
        <li>Прекратить диуретики при гипонатриемии &lt; 125 ммоль/л, гипокалиемии &lt; 3,0 ммоль/л, гиперкалиемии &gt; 6,0 ммоль/л, энцефалопатии или ОПП</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Терапевтический лапароцентез большого объема (LVP)</div>
      <ul>
        <li>При напряженном асците эвакуация жидкости разгружает диафрагму и улучшает механику дыхания</li>
        <li><strong>Эвакуация асцитической жидкости &gt; 5 л требует обязательного возмещения альбумином</strong></li>
        <li><strong style="color:var(--text)">Золотое правило:</strong> <strong>8 г 20% альбумина на каждый литр удаленной асцитической жидкости</strong> (например, при удалении 6 литров вводится 48 г альбумина — около 240 мл 20% раствора)</li>
        <li>Предотвращает постпарацентезную циркуляторную дисфункцию (ППЦД / PICD), падение эффективного объема циркулирующей крови, гипотензию и развитие ГРС</li>
        <li>Временно отменить или снизить диуретики при гипотензии или нарастании креатинина</li>
      </ul>
    </div>
  </div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 4: VARICEAL BLEEDING -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t4">
  <div class="sh">
    <h2>🩸 Варикозные кровотечения — Неотложный протокол</h2>
    <p>Наиболее драматическое и прогностически неблагоприятное осложнение портальной гипертензии. Синхронное выполнение реанимационного пособия, ранней вазоактивной фармакотерапии, антибиотикопрофилактики и неотложной эндоскопии спасает жизни.</p>
  </div>

  <div class="alert-red"><strong>Презумпция варикозного источника:</strong> у любого пациента с циррозом или портальной гипертензией при развитии кровавой рвоты (гематемезиса) или мелены кровотечение считается варикозным до тех пор, пока эндоскопически не доказано обратное. Вазоактивную терапию следует начинать немедленно при подозрении, не дожидаясь начала ЭГДС!</div>

  <div class="card card-accent-gold" style="margin-top:16px">
    <div class="card-title">Синхронный стартовый комплекс неотложных мер (первые 15–30 минут)</div>
    <div class="g4">
      <div>
        <p style="color:var(--gold);font-weight:600;margin-bottom:6px">1. Реанимация и доступ</p>
        <ul>
          <li>2 катетера большого диаметра (14–16G) или катетеризация центральной вены</li>
          <li><strong>Рестриктивная трансфузия:</strong> целевой уровень Hb ~70–80 г/л (7–8 г/дл)</li>
          <li>Избегать переливания крови выше целевого (повышает портальное давление и провоцирует рецидив кровотечения!)</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--gold);font-weight:600;margin-bottom:6px">2. Вазоактивный препарат</p>
        <ul>
          <li><strong>Терлипрессин</strong> (болюс 1–2 мг в/в каждые 4 ч или инфузия 2–4 мг/сут), ИЛИ</li>
          <li><strong>Октреотид</strong> (болюс 50 мкг в/в, затем 50 мкг/час продленно)</li>
          <li>Начать немедленно, продолжать 2–5 суток после достижения гемостаза</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--gold);font-weight:600;margin-bottom:6px">3. Антибиотикопрофилактика</p>
        <ul>
          <li><strong>Цефтриаксон 1 г/сутки в/в</strong> (до 7 суток)</li>
          <li>Достоверно снижает частоту ранних рецидивов, внутрибольничных инфекций и летальность — вводить обязательно независимо от наличия асцита</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--gold);font-weight:600;margin-bottom:6px">4. Дыхательные пути и ЭГДС</p>
        <ul>
          <li>Превентивная интубация трахеи при массивной рвоте кровью или энцефалопатии для защиты от аспирации</li>
          <li>Лечебная ЭГДС в течение первых 12 часов от поступления (лигирование вен)</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card">
      <div class="card-title">Рестриктивная трансфузия — патофизиологическое обоснование</div>
      <div class="tree">Избыточная трансфузия эритроцитов (Hb &gt; 80 г/л)
    ↓
Волемическая перегрузка + спазм вен
    ↓
Давление в воротной вене резко ↑
    ↓
Срыв первичного тромба → массивный рецидив кровотечения</div>
      <ul style="margin-top:10px">
        <li>Целевой уровень Hb ~70–80 г/л (индивидуализировать при тяжелой ИБС, остром коронарном синдроме или продолжающемся профузном кровотечении)</li>
        <li>Коррекция тромбоцитопении и дефицита факторов только при продолжающемся кровотечении под контролем ТЭГ/ROTEM — см. вкладку «Коагулопатия»</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Тактика при рефрактерном / неконтролируемом кровотечении</div>
      <ul>
        <li><strong>Баллонная тампонада</strong> (зонд Блэкмора / Миннесота) — исключительно временный мост стабилизации (максимум до 24 часов из-за риска ишемического некроза и перфорации пищевода!)</li>
        <li><strong>Пищеводный саморасширяющийся металлический стент</strong> (Danis стент) — альтернативный механический мост в специализированных центрах</li>
        <li><strong>TIPS (трансъюгулярное внутрипеченочное портосистемное шунтирование)</strong> — метод окончательного гемостаза спасения (rescue TIPS) при рефрактерном кровотечении</li>
        <li><strong>Ранний упреждающий TIPS (Pre-emptive / Early TIPS)</strong> в первые 72 часа показан пациентам высокого риска рецидива: Child-Pugh C (&lt;14 баллов) или Child-Pugh B с активным кровотечением при эндоскопии</li>
      </ul>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card">
      <div class="card-title">Первичная профилактика (варикозные вены без кровотечения)</div>
      <ul>
        <li>Неселективные бета-блокаторы (карведилол 6,25–12,5 мг/сут, пропранолол или надолол), ИЛИ</li>
        <li>Эндоскопическое лигирование варикозных вен (ЭВЛ)</li>
        <li>Выбор тактики зависит от калибра вен, наличия красных знаков ("red wale marks"), переносимости бета-блокаторов и приверженности пациента</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Вторичная профилактика (после состоявшегося кровотечения)</div>
      <ul>
        <li>Комбинированная терапия: неселективный бета-блокатор <strong style="color:var(--text)">+</strong> регулярные повторные сеансы ЭВЛ — достоверно эффективнее любого метода по отдельности</li>
        <li>Повторные эндоскопические сеансы ЭВЛ каждые 2–4 недели до полной облитерации варикозных стволов</li>
        <li>Рассмотрение планового TIPS при рецидивах кровотечений на фоне комбинированной терапии</li>
      </ul>
    </div>
  </div>

  <div class="pearl"><strong>Бета-блокаторы и феномен «терапевтического окна»:</strong> Неселективные бета-блокаторы могут требовать снижения дозы или временной отмены при развитии рефрактерного асцита, тяжелой гипотензии (САД &lt; 90 мм рт.ст.), манифестации СБП с ОПП или выраженной гипонатриемии (&lt; 125 ммоль/л) — концепция так называемого «терапевтического окна». Решение о прерывании терапии принимается индивидуально, избегая резкой отмены без показаний.</div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 5: HEPATIC ENCEPHALOPATHY -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t5">
  <div class="sh">
    <h2>🧠 Печеночная энцефалопатия (ПЭ)</h2>
    <p>Прежде чем верифицировать энцефалопатию как изолированное проявление печеночной недостаточности, исключите опасные клинические маски и найдите провоцирующий фактор. ПЭ практически всегда является симптомом фонового триггерного события, требующего специфического лечения.</p>
  </div>

  <div class="card card-accent-gold">
    <div class="card-title">Клиническая классификация West Haven</div>
    <div class="tbl-wrap" style="margin:0">
      <table>
        <tr><th>Стадия</th><th>Клинические критерии</th></tr>
        <tr><td><strong>0 (минимальная / латентная)</strong></td><td>Отсутствие явных клинических симптомов; субклинические нарушения выявляются только психометрическими тестами</td></tr>
        <tr><td><strong>1</strong></td><td>Легкое снижение критики и концентрации внимания, эмоциональная лабильность, инверсия ритма сна (сонливость днем, бессонница ночью), легкий тремор</td></tr>
        <tr><td><strong>2</strong></td><td>Летаргия, апатия, дезориентация во времени, явные личностные расстройства, неадекватное поведение, отчетливый астериксис («хлопающий тремор»)</td></tr>
        <tr><td><strong>3</strong></td><td>Выраженная спутанность, дезориентация в месте и времени, сомноленция с возможностью пробуждения на голос, мышечная ригидность, гиперрефлексия</td></tr>
        <tr><td><strong>4 (кома)</strong></td><td>Коматозное состояние; ареактивность на вербальные команды, реакция только на болевые раздражители или арефлексия</td></tr>
      </table>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card card-accent-red">
      <div class="card-title">⚠️ Исключите клинические маски до утверждения диагноза ПЭ</div>
      <ul>
        <li><strong>Гипогликемия</strong> (экспресс-глюкометрия у постели больного немедленно!)</li>
        <li><strong>Острое нарушение мозгового кровообращения / внутричерепная гематома</strong> (пациенты с циррозом склонны к падениям, а в кардиохирургии получают антикоагулянты — низкий порог для экстренной КТ головного мозга!)</li>
        <li><strong>Гипоксически-ишемическая энцефалопатия</strong> после ИК или остановки кровообращения</li>
        <li>Тяжелый сепсис, синдром делирия в ОРИТ</li>
        <li>Алкогольная интоксикация или абстинентный делирий (delirium tremens)</li>
        <li><strong>Энцефалопатия Вернике</strong> (дефицит тиамина; введение 100–500 мг тиамина в/в <em>до</em> или одновременно с глюкозой!)</li>
        <li>Постиктальное состояние после судорожного приступа</li>
        <li>Кумуляция седативных препаратов (бензодиазепины, опиоиды, пропофол)</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Поиск провоцирующего фактора — он присутствует практически всегда</div>
      <div class="tree">Впервые возникшая или прогрессирующая ПЭ
      ↓
     В чем причина?
├── Инфекция (в т.ч. СБП — обязательный лапароцентез асцита!)
├── ЖКТ-кровотечение (распад белков крови в кишечнике = аммиак)
├── Запор (задержка каловых масс и бактериального аммиака)
├── Дегидратация / передозировка петлевых диуретиков
├── Электролитные расстройства (гипокалиемия, метаболический алкалоз)
├── Седативные ЛС / бензодиазепины / опиоиды
├── Нарушение приема лактулозы или рифаксимина
└── Острое повреждение почек (азотемия), шунтирование после TIPS</div>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card card-accent-teal">
      <div class="card-title">Базисная терапия — Лактулоза</div>
      <ul>
        <li>Неабсорбируемый дисахарид: закисляет среду толстой кишки, переводя аммиак (NH3) в неабсорбируемый ион аммония (NH4+), и стимулирует перистальтику</li>
        <li>Доза: 20–30 г (30–45 мл) 2–4 раза/сут перорально или через зонд с титрацией до <strong>2–3 мягких дефекаций в сутки</strong></li>
        <li>При печеночной коме или илеусе — очистительные клизмы с лактулозой (300 мл лактулозы + 700 мл воды)</li>
        <li>Избыточное титрование вызывает профузную диарею, дегидратацию и гипернатриемию, что парадоксально утяжеляет энцефалопатию</li>
      </ul>
    </div>
    <div class="card card-accent-teal">
      <div class="card-title">Адъювантная терапия — Рифаксимин и L-LOLA</div>
      <ul>
        <li><strong>Рифаксимин:</strong> невсасывающийся антибиотик (400–550 мг 2–3 раза/сут перорально). Подавляет аммиак-продуцирующую микробиоту кишки; назначается как дополнение к лактулозе при недостаточной эффективности и для вторичной профилактики рецидивов</li>
        <li><strong>L-орнитин L-аспартат (L-LOLA, Гепа-Мерц):</strong> 20–30 г/сутки внутривенно капельно в условиях ОРИТ; стимулирует орнитиновый цикл мочевины в печени и синтез глутамина в мышцах, эффективно снижая гипераммониемию</li>
      </ul>
    </div>
  </div>

  <div class="pearl" style="margin-top:20px"><strong>Ограничение белка в диете категорически устарело!</strong> Не ограничивайте пищевой белок при печеночной энцефалопатии. Адекватное поступление белка (1,2–1,5 г/кг/сут) является современным стандартом; ограничение белка усугубляет мышечное истощение (саркопению), что снижает способность скелетной мускулатуры утилизировать аммиак и достоверно ухудшает выживаемость.</div>

  <div class="alert-blue"><strong>Защита дыхательных путей:</strong> При энцефалопатии III–IV стадии по West Haven угнетение защитных глоточных и гортанных рефлексов создает высокий риск фатальной аспирации — показана превентивная интубация трахеи и проведение ИВЛ в условиях ОРИТ независимо от метаболической терапии.</div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 6: HRS & AKI -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t6">
  <div class="sh">
    <h2>🫘 Гепаторенальный синдром (ГРС) и ОПП при патологии печени</h2>
    <p>Не всякое повышение креатинина у кардиохирургического пациента с печеночной дисфункцией является ГРС. Дифференциация преренальной гиповолемической азотемии, острого канальцевого некроза (ОКН) и истинного вазоконстрикторного ГРС-ОПП предотвращает фатальные ошибки.</p>
  </div>

  <div class="card card-accent-gold">
    <div class="card-title">Стадирование ОПП по критериям Международного клуба асцита (ICA-AKI)</div>
    <div class="tbl-wrap" style="margin:0">
      <table>
        <tr><th>Стадия ICA-AKI</th><th>Диагностические критерии по уровню креатинина сыворотки</th></tr>
        <tr><td><strong>Стадия 1</strong></td><td>Прирост креатинина сыворотки ≥ 26,5 мкмоль/л (≥ 0,3 мг/дл) в течение 48 часов, ИЛИ увеличение в 1,5–2 раза от базового уровня</td></tr>
        <tr><td><strong>Стадия 2</strong></td><td>Увеличение креатинина в 2–3 раза от базового уровня</td></tr>
        <tr><td><strong>Стадия 3</strong></td><td>Увеличение креатинина более чем в 3 раза от базового, ИЛИ уровень креатинина ≥ 353,6 мкмоль/л (≥ 4,0 мг/дл) с острым приростом ≥ 26,5 мкмоль/л, либо старт заместительной почечной терапии (ЗПТ)</td></tr>
      </table>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card">
      <div class="card-title">Шаг 1 — отмена диуретиков и исключение очевидных причин</div>
      <ul class="kp-list">
        <li><span class="dot" style="background:var(--gold)"></span>Немедленно отменить петлевые диуретики, спиронолактон, нефротоксичные препараты (НПВП, аминогликозиды) и вазодилататоры (иАПФ/БРА, бета-блокаторы)</li>
        <li><span class="dot" style="background:var(--gold)"></span><strong>Волемическая проба с альбумином:</strong> инфузия 20% альбумина из расчета 1 г/кг/сутки (до 100 г/сут) в течение 48 часов для исключения преренальной гиповолемии</li>
        <li><span class="dot" style="background:var(--gold)"></span>Исключить инфекции (диагностический лапароцентез для исключения бессимптомного СБП!)</li>
        <li><span class="dot" style="background:var(--gold)"></span>УЗИ почек для исключения постренальной обструкции мочевыводящих путей</li>
        <li><span class="dot" style="background:var(--gold)"></span>Анализ мочи, мочевого осадка и фракционной экскреции натрия: исключение острого канальцевого некроза (при ОКН — «грязно-коричневые» зернистые цилиндры, высокий натрий мочи &gt; 30–40 мэкв/л; при ГРС — осадок нормальный, натрий мочи &lt; 10–15 мэкв/л)</li>
      </ul>
    </div>
    <div class="card card-accent-red">
      <div class="card-title">Диагностические критерии ГРС-ОПП (HRS-AKI по ICA)</div>
      <ul>
        <li>Наличие цирроза печени с асцитом (или фульминантной печеночной недостаточности)</li>
        <li>Развитие ОПП по критериям ICA</li>
        <li><strong>Отсутствие положительной динамики почечной функции</strong> (креатинин не снижается) после 48 часов отмены диуретиков и инфузионной нагрузки альбумином</li>
        <li>Отсутствие клинических признаков шока (септического, кардиогенного, геморрагического)</li>
        <li>Отсутствие недавнего применения нефротоксичных агентов</li>
        <li>Отсутствие макроскопических признаков органического повреждения почек (протеинурия &lt; 500 мг/сут, микрогематурия &lt; 50 эритроцитов в поле зрения, нормальные размеры и паренхима почек по УЗИ)</li>
      </ul>
      <p style="margin-top:8px">ГРС-ОПП — диагноз исключения: устанавливается только после выполнения всех вышеперечисленных шагов, а не при первом повышении креатинина.</p>
    </div>
  </div>

  <div class="divider"></div>

  <div class="card card-accent-teal">
    <div class="card-title">Схема терапии верифицированного ГРС-ОПП</div>
    <div class="tree">Терлипрессин (или Норадреналин при недоступности терлипрессина)
        +
Альбумин 20%
        ↓
Вазоконстрикция висцерального (спланхнического) русла → эффективный артериальный объем ↑ → почечный кровоток ↑</div>
    <ul style="margin-top:12px">
      <li><strong>Терлипрессин + Альбумин:</strong> схема 1-й линии. Терлипрессин в/в болюсно 0,5–1,0 мг каждые 4–6 часов (при отсутствии снижения креатинина на 25% за 3 дня — титрация до 2 мг каждые 4 ч) или непрерывная инфузия 2–12 мг/сут. Альбумин 20% вводится в дозе 20–40 г/сутки.</li>
      <li><strong>Норадреналин + Альбумин:</strong> равноэффективная альтернатива в условиях кардиореанимации. Продленная инфузия норадреналина через ЦВК с титрацией до прироста среднего АД (СрАД) на 10–15 мм рт.ст. (целевое СрАД 75–85 мм рт.ст.) в комбинации с альбумином 20–40 г/сут.</li>
      <li>Тщательный мониторинг ишемических осложнений терлипрессина (ишемия пальцев, коронарный спазм, интестинальная ишемия) и волемической перегрузки легких (отек легких).</li>
      <li>Радикальное излечение возможно только путем трансплантации печени (или симультанной трансплантации печени и почки). Продленная заместительная почечная терапия (ПЗПТ / CVVHDF) выступает мостом к трансплантации.</li>
    </ul>
  </div>

  <div class="pearl" style="margin-top:20px"><strong>Дифференциальный диагноз ГРС и острого канальцевого некроза (ОКН):</strong> При ГРС почечные канальцы структурно интактны, сохраняется максимальная реабсорбция натрия (натрий мочи &lt; 10–15 мэкв/л, осмоляльность мочи выше осмоляльности плазмы, осадок «немой»). При ОКН поврежден канальцевый эпителий (натрий мочи &gt; 30–40 мэкв/л, изостенурия, наличие грязно-коричневых зернистых цилиндров). При септическом или кардиогенном шоке возможен синдром перехлеста — начинайте регидратацию альбумином и вазопрессоры, оценивая динамику.</div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 7: COAGULOPATHY & PROCEDURES -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t7">
  <div class="sh">
    <h2>🩹 Коагулопатия, «перебалансированный гемостаз» и инвазивные процедуры</h2>
    <p>Фундаментальный постулат современной гепатологии и гемостазиологии: повышение МНО при циррозе не означает аутоантикоагуляцию и не защищает от тромбозов, а рутинное введение СЗП перед процедурами приносит доказанный вред.</p>
  </div>

  <div class="alert-red"><strong>Концепция «перебалансированного гемостаза» (Rebalanced Hemostasis):</strong> При циррозе печень параллельно снижает синтез как факторов свертывания (прокоагулянтов: II, VII, IX, X, V), так и эндогенных естественных антикоагулянтов (антитромбина III, протеина C, протеина S), тогда как эндотелий выбрасывает огромные количества фактора фон Виллебранда (vWF). Стандартные рутинные коагуляционные тесты (ПВ/МНО, АЧТВ) отражают <em>только</em> прокоагулянтный дефицит in vitro и <strong>не предсказывают</strong> реальный риск процедурных или спонтанных кровотечений! Рутинное профилактическое переливание СЗП перед процедурами низкого риска не имеет клинической эффективности, но вызывает объемную перегрузку (синдром TACO), повышает портальное давление и провоцирует варикозные кровотечения!</div>

  <div class="g2" style="margin-top:16px">
    <div class="card">
      <div class="card-title">Что отражает и чего не отражает МНО</div>
      <ul>
        <li><strong>НЕ отражает</strong> реального риска кровотечения при инвазивных процедурах у пациентов с циррозом</li>
        <li><strong>НЕ требует</strong> рутинного профилактического введения СЗП перед процедурами низкого и умеренного риска (парацентез, торакоцентез, катетеризация центральных вен под УЗИ)</li>
        <li>Остается строгим суррогатным маркером белково-синтетической функции печени (используется в шкалах Child-Pugh, MELD, критериях King's College)</li>
        <li>Интегральные тесты свертывания в цельной крови (тромбоэластометрия ROTEM / тромбоэластография TEG) оценивают суммарный кинетический потенциал свертывания и являются стандартом перед операциями высокого риска</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Практический алгоритм перед инвазивными вмешательствами</div>
      <ul class="kp-list">
        <li><span class="dot" style="background:var(--gold)"></span>Соотносить трансфузионную стратегию со специфическим геморрагическим риском процедуры, а не с цифрой МНО в бланке</li>
        <li><span class="dot" style="background:var(--gold)"></span><strong>Категорический отказ от рутинной трансфузии СЗП</strong> перед лапароцентезом, торакоцентезом и пункцией вен</li>
        <li><span class="dot" style="background:var(--gold)"></span>При вмешательствах высокого риска ориентироваться на данные ROTEM / TEG</li>
        <li><span class="dot" style="background:var(--gold)"></span>Коррекция фибриногена: при фибриногене &lt; 1,0–1,5 г/л (или по тесту FIBTEM MCF &lt; 8–10 мм) вводить криопреципитат (1 доза на 10 кг) или концентрат фибриногена (20–30 мг/кг)</li>
        <li><span class="dot" style="background:var(--gold)"></span>Привлечение мультидисциплинарной команды (кардиохирург, трансфузиолог, гепатолог) перед операциями на открытом сердце</li>
      </ul>
    </div>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card card-accent-amber">
      <div class="card-title">Тромбоцитопения при циррозе</div>
      <ul>
        <li>Развивается вследствие депонирования и секвестрации тромбоцитов в увеличенной селезенке (гиперспленизм при портальной гипертензии) и снижения синтеза тромбопоэтина печенью</li>
        <li>Трансфузия тромбоконцентрата показана только при активном кровотечении или при критической тромбоцитопении (&lt; 50 × 10⁹/л) перед вмешательствами высокого риска</li>
        <li>В плановой хирургии альтернативой трансфузиям являются агонисты рецепторов тромбопоэтина (аватромбопаг, лузутромбопаг)</li>
      </ul>
    </div>
    <div class="card card-accent-purple">
      <div class="card-title">Тромбоз воротной вены и ВТЭО</div>
      <ul>
        <li>Пациенты с циррозом <strong>не защищены</strong> от венозных тромбозов, несмотря на удлинение МНО: риск тромбоза воротной вены (ТВВ), ТГВ и ТЭЛА парадоксально повышен из-за дефицита антитромбина III и протеина C!</li>
        <li>Подозрение на ТВВ должно возникать при любой необъяснимой декомпенсации, нарастании асцита или болях в мезогастрии</li>
        <li>Терапевтическая антикоагуляция (НМГ) показана при остром ТВВ у кандидатов на трансплантацию печени после оценки баланса рисков</li>
      </ul>
    </div>
  </div>

  <div class="pearl"><strong>Терапевтическая проба с витамином K</strong> (10 мг в/в медленно) безопасна и оправдана при подозрении на алиментарный дефицит или механический холестаз, однако при истинном циррозе печеночно-клеточный синтез нарушен необратимо — поэтому витамин K редко нормализует МНО и не должен служить поводом для задержки экстренной операции.</div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 8: LABS, DRUGS & WITHDRAWAL -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t8">
  <div class="sh">
    <h2>💊 Лабораторные маркеры, фармакотерапия и абстинентный синдром (CIWA-Ar)</h2>
    <p>Особенности лабораторной диагностики, принципы безопасного назначения лекарственных средств, отказ от белкового голодания и шкала CIWA-Ar для купирования алкогольного абстинентного синдрома.</p>
  </div>

  <div class="card card-accent-gold">
    <div class="card-title">Биохимические синдромы печеночных проб — экспресс-дифференциация</div>
    <div class="tbl-wrap" style="margin:0">
      <table>
        <tr><th>Профиль повреждения</th><th>Ведущее лабораторное отклонение</th><th>Вероятный клинический генез</th></tr>
        <tr><td><strong>Гепатоцеллюлярный (цитолиз)</strong></td><td>АЛТ/АСТ ↑↑ &gt; ЩФ</td><td>Ишемический гепатит («шоковая печень»), лекарственный токсикоз, вирусный или алкогольный гепатит</td></tr>
        <tr><td><strong>Холестатический</strong></td><td>ЩФ/ГГТ ↑↑ &gt; АЛТ/АСТ</td><td>Застойная гепатопатия (ПЖ-недостаточность), механическая желтуха, сепсис-ассоциированный холестаз</td></tr>
        <tr><td><strong>Смешанный</strong></td><td>Параллельное пропорциональное повышение</td><td>Overlap-синдромы, септическое полиорганное повреждение, лекарственные гепатопатии</td></tr>
        <tr><td><strong>Изолированная гипербилирубинемия</strong></td><td>Нормальные уровни АЛТ, АСТ и ЩФ</td><td>Постперфузионный гемолиз после ИК, синдром Жильбера, резорбция гематом</td></tr>
      </table>
    </div>
    <p style="margin-top:10px">Соотношение АСТ/АЛТ (коэффициент де Ритиса) &gt; 2 традиционно характерно для алкогольного поражения печени, однако также часто наблюдается при ишемическом гепатите и терминальном циррозе.</p>
  </div>

  <div class="divider"></div>

  <div class="g2">
    <div class="card card-accent-red">
      <div class="card-title">Препараты, требующие осторожности или противопоказанные</div>
      <ul>
        <li><strong style="color:var(--text)">НПВП (нестероидные противовоспалительные)</strong> — строго противопоказаны! Блокируют синтез почечных простагландинов, вызывают спазм афферентных артериол, провоцируют развитие ГРС и кровотечений из ЖКТ</li>
        <li><strong style="color:var(--text)">Бензодиазепины и опиоиды</strong> — замедленный метаболизм ведет к кумуляции, угнетению ЦНС и провокации печеночной энцефалопатии. Использовать ультракороткие дозы при строгой необходимости</li>
        <li><strong style="color:var(--text)">Парацетамол (ацетаминофен)</strong> — не противопоказан абсолютно, но максимальная суточная доза строго ограничивается до ≤ 2 г/сутки (не более 500 мг на один прием)</li>
        <li><strong style="color:var(--text)">Аминогликозиды</strong> — высокий риск индуцирования тяжелого органического ОПП при циррозе; по возможности избегать назначения</li>
        <li><strong style="color:var(--text)">Рентгеноконтрастные средства</strong> — высокий риск контраст-индуцированного ОПП; обеспечение адекватной гидратации перед исследованием</li>
        <li><strong style="color:var(--text)">Ингибиторы АПФ и БРА</strong> — отменяются при декомпенсированном циррозе и асците из-за риска системной гипотензии и падения СКФ</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Нутритивная поддержка при патологии печени</div>
      <ul>
        <li><strong>Категорический отказ от ограничения белка:</strong> белковый дефицит усиливает катаболизм и мышечное истощение (саркопению), ухудшая прогноз</li>
        <li>Целевое поступление белка: примерно <strong>1,2–1,5 г/кг/сутки</strong> у большинства декомпенсированных пациентов под контролем нутрициолога</li>
        <li><strong>Поздний вечерний перекус (late-evening snack):</strong> прием сложных углеводов и белков перед сном предотвращает ночной катаболизм и распад мышечных белков</li>
        <li><strong>Тиамин (витамин B1):</strong> 100–500 мг в/в перед или одновременно с растворами глюкозы у всех пациентов с алкогольным анамнезом для профилактики фатальной энцефалопатии Вернике</li>
      </ul>
    </div>
  </div>

  <div class="divider"></div>

  <div class="sim-panel">
    <div class="card-title" style="margin-bottom:4px">🧮 Шкала CIWA-Ar — Оценка тяжести алкогольного абстинентного синдрома</div>
    <p style="color:var(--muted);font-size:12.5px;margin-bottom:16px">Критически важна у пациентов с алкогольным циррозом: абстиненция является частым триггером декомпенсации и может имитировать печеночную энцефалопатию. Оцените выраженность каждого симптома, итоговый балл рассчитается автоматически.</p>
    <div id="ciwaCalc"></div>
    <div class="diag-box" id="ciwaResult" style="margin-top:16px">
      <div class="dline"><b>Сумма баллов CIWA-Ar:</b> <span id="ciwaScore">0</span> / 67</div>
      <div class="dline"><b>Интерпретация:</b> <span id="ciwaInterp">Минимальный / отсутствует абстинентный синдром — динамическое наблюдение</span></div>
    </div>
  </div>

  <div class="pearl"><strong>Особенности терапии абстинентного синдрома при циррозе:</strong> Бензодиазепины остаются терапией выбора, но накапливаются при печеночной недостаточности. Отдавайте предпочтение препаратам с глюкуронидным путем выведения (фаза II конъюгации), не зависящим от цитохрома P450 — <strong>лоразепаму</strong> (1–2 мг) или <strong>оксазепаму</strong> (15–30 мг). Применяйте протокол прерывистого дозирования по симптомам (symptom-triggered под контролем CIWA-Ar), избегая фиксированных почасовых схем.</div>
</section>

<!-- ═══════════════════════════════════════════════════════════════ -->
<!-- TAB 9: TOOLS & CALCULATORS -->
<!-- ═══════════════════════════════════════════════════════════════ -->
<section class="tab" id="t9">
  <div class="sh">
    <h2>🧮 Калькуляторы и шкалы (FIB-4, APRI, шкала Мэддри, GAHS, Lille)</h2>
    <p>Неинвазивные индексы фиброза печени и шкалы оценки тяжести алкогольного гепатита. Калькуляторы Child-Pugh и MELD-Na размещены во вкладке <em>Тяжесть цирроза</em>, SAAG — во вкладке <em>Асцит и СБП</em>, CIWA-Ar — во вкладке <em>Лаборатория и абстиненция</em>.</p>
  </div>

  <div class="g2">
    <div class="card">
      <div class="card-title">Индекс FIB-4 (неинвазивная оценка риска выраженного фиброза)</div>
      <div class="formula">FIB-4 = (Возраст × АСТ) / (Тромбоциты × √АЛТ)</div>
      <div class="calc-row"><label>Возраст (лет)</label><input type="number" id="fib4Age" value="55"></div>
      <div class="calc-row"><label>АСТ (Ед/л)</label><input type="number" id="fib4AST" value="45"></div>
      <div class="calc-row"><label>АЛТ (Ед/л)</label><input type="number" id="fib4ALT" value="40"></div>
      <div class="calc-row"><label>Тромбоциты (×10⁹/л)</label><input type="number" id="fib4Plt" value="180"></div>
      <div class="calc-out" id="fib4Out">–</div>
      <div class="tbl-wrap" style="margin-top:12px">
        <table>
          <tr><th>Значение FIB-4</th><th>Клиническая интерпретация</th></tr>
          <tr><td>&lt; 1,3 (&lt; 2,0 при возрасте &gt; 65 лет)</td><td>Низкая вероятность выраженного фиброза печени</td></tr>
          <tr><td>1,3 – 2,67</td><td>Серая зона / неопределенный результат — показана эластография</td></tr>
          <tr><td>&gt; 2,67</td><td>Высокая вероятность выраженного фиброза или цирроза (F3–F4)</td></tr>
        </table>
      </div>
    </div>

    <div class="card">
      <div class="card-title">Индекс APRI (соотношение АСТ к тромбоцитам)</div>
      <div class="formula">APRI = (АСТ / АСТ_ВГН × 100) / Тромбоциты</div>
      <div class="calc-row"><label>АСТ пациента (Ед/л)</label><input type="number" id="apriAST" value="45"></div>
      <div class="calc-row"><label>Верхняя граница нормы АСТ (Ед/л)</label><input type="number" id="apriULN" value="40"></div>
      <div class="calc-row"><label>Тромбоциты (×10⁹/л)</label><input type="number" id="apriPlt" value="180"></div>
      <div class="calc-out" id="apriOut">–</div>
      <div class="tbl-wrap" style="margin-top:12px">
        <table>
          <tr><th>Значение APRI</th><th>Клиническая интерпретация</th></tr>
          <tr><td>&lt; 0,5</td><td>Низкая вероятность значимого фиброза</td></tr>
          <tr><td>0,5 – 1,5</td><td>Промежуточный результат</td></tr>
          <tr><td>&gt; 1,5 (или &gt; 1,0 для цирроза)</td><td>Высокая вероятность выраженного фиброза / цирроза печени</td></tr>
        </table>
      </div>
    </div>
  </div>

  <div class="pearl">Индексы FIB-4 и APRI предназначены для амбулаторного скрининга <strong style="color:var(--text)">хронического</strong> фиброза, а не для оценки острой тяжести в реанимации — они наиболее ценны при первичном обследовании, а не у декомпенсированного пациента в ОРИТ.</div>

  <div class="divider"></div>

  <div class="sim-panel">
    <div class="card-title" style="margin-bottom:4px">Дискриминантная функция Мэддри (Maddrey DF — тяжесть алкогольного гепатита)</div>
    <p style="color:var(--muted);font-size:12.5px;margin-bottom:16px">Используется для принятия решения о назначении глюкокортикоидов при остром алкогольном гепатите тяжелого течения.</p>
    <div class="formula">DF = 4.6 × (ПВ пациента − ПВ контроля) + Общий билирубин (мг/дл)</div>
    <div class="g3" style="margin-top:14px">
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">Протромбиновое время пациента (сек)</label>
        <input type="number" id="maddreyPatPT" value="18" style="width:100%">
      </div>
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">Контрольное протромбиновое время (сек)</label>
        <input type="number" id="maddreyCtrlPT" value="12" style="width:100%">
      </div>
      <div class="calc-row" style="flex-direction:column;align-items:stretch;gap:4px">
        <label style="color:var(--text);font-weight:600">Общий билирубин (мг/дл [1 мг/дл = 17,1 мкмоль/л])</label>
        <input type="number" id="maddreyBili" value="8" step="0.1" style="width:100%">
      </div>
    </div>
    <div class="diag-box" id="maddreyResult" style="margin-top:16px">
      <div class="dline"><b>Значение функции Мэддри:</b> <span id="maddreyOut">–</span></div>
      <div class="dline"><b>Интерпретация:</b> <span id="maddreyInterp">–</span></div>
    </div>
  </div>

  <div class="g2">
    <div class="card">
      <div class="card-title">Тактика при тяжелом алкогольном гепатите (DF ≥ 32)</div>
      <ul>
        <li>Показано рассмотрение глюкокортикоидной терапии (преднизолон 40 мг/сут перорально или метилпреднизолон 32 мг/сут в/в) при отсутствии строгих противопоказаний</li>
        <li><strong>Абсолютные противопоказания к стероидам:</strong> неконтролируемая бактериальная или грибковая инфекция, сепсис, СБП, активное ЖКТ-кровотечение, ОПП</li>
        <li>Обязателен скрининг на скрытые инфекции (включая лапароцентез асцита) <strong>до</strong> старта стероидной терапии</li>
        <li>Оценка ответа по <strong style="color:var(--text)">шкале Лилля (Lille score)</strong> на 7-й день терапии: при балле &gt; 0,45 терапия считается неэффективной (non-responders) и должна быть немедленно отменена</li>
      </ul>
    </div>
    <div class="card">
      <div class="card-title">Смежные шкалы оценки (справочно)</div>
      <ul>
        <li><strong style="color:var(--text)">Шкала GAHS (Glasgow Alcoholic Hepatitis Score)</strong> — альтернативный прогностический индекс, учитывающий возраст, лейкоциты, мочевину, соотношение ПВ и билирубин</li>
        <li><strong style="color:var(--text)">Шкала MELD</strong> — валидирована для оценки риска летальности при алкогольном гепатите во многих центрах (см. вкладку <em>Тяжесть цирроза</em>)</li>
        <li><strong style="color:var(--text)">Модель Lille (шкала Лилля)</strong> — динамический тест ответа на стероиды на 7-е сутки; служит объективным критерием отмены глюкокортикоидов при отсутствии эффекта</li>
      </ul>
    </div>
  </div>
</section>

<div class="footnote">
  📚 Источники и клинические рекомендации: Практические руководства AASLD (цирроз печени, асцит, печеночная энцефалопатия, варикозные кровотечения), Рекомендации EASL (декомпенсированный цирроз, острая печеночная недостаточность), Консенсус Baveno VII (портальная гипертензия), Критерии Международного клуба асцита (ICA 2015/2019), Клинические рекомендации Федерации анестезиологов и реаниматологов (ФАР) и Российского общества по изучению печени (РОПИП), Руководство по кардиоанестезиологии и периоперационному ведению (Bojar — Manual of Perioperative Care in Adult Cardiac Surgery), Marino's The ICU Book. Все единицы приведены в общепринятых клинических стандартах (мг/дл и мкмоль/л для билирубина и креатинина, г/дл и г/л для альбумина, мэкв/л и ммоль/л для электролитов). Расчетные шкалы являются вспомогательным инструментом принятия врачебных решений — окончательная тактика определяется клинической картиной и консилиумом специалистов.
  <br><br>Клинический справочник кардиореаниматолога · StarleyBy · 2026
</div>

</main>

<script>
// ─── TAB NAVIGATION ──────────────────────────────────────────────
const tabs = document.querySelectorAll('.tab');
const tgBtns = document.querySelectorAll('.tg-btn');
function gt(idx, btn){
  tabs.forEach(t=>t.classList.remove('active'));
  tgBtns.forEach(b=>b.classList.remove('active'));
  tabs[idx].classList.add('active');
  btn.classList.add('active');
  const page = document.querySelector('.page');
  if(page){
    const y = page.getBoundingClientRect().top + window.scrollY - 10;
    window.scrollTo({top:y, behavior:'smooth'});
  } else {
    window.scrollTo({top:0, behavior:'smooth'});
  }
}

// ─── CHILD-PUGH CALCULATOR ────────────────────────────────────────
(function(){
  const root = document.getElementById('cpCalc');
  if(!root) return;
  const params = [
    {key:'bili', label:'Общий билирубин (мг/дл [мкмоль/л])', opts:[{pts:1,label:'< 2 (< 34)'},{pts:2,label:'2 – 3 (34–51)'},{pts:3,label:'> 3 (> 51)'}]},
    {key:'alb', label:'Альбумин сыворотки (г/дл [г/л])', opts:[{pts:1,label:'> 3.5 (> 35)'},{pts:2,label:'2.8 – 3.5 (28–35)'},{pts:3,label:'< 2.8 (< 28)'}]},
    {key:'inr', label:'МНО (INR)', opts:[{pts:1,label:'< 1.7'},{pts:2,label:'1.7 – 2.3'},{pts:3,label:'> 2.3'}]},
    {key:'ascites', label:'Асцит', opts:[{pts:1,label:'Отсутствует'},{pts:2,label:'Легкий / контролируемый'},{pts:3,label:'Умеренный / напряженный'}]},
    {key:'enceph', label:'Печеночная энцефалопатия', opts:[{pts:1,label:'Отсутствует'},{pts:2,label:'I–II стадия'},{pts:3,label:'III–IV стадия'}]}
  ];
  const state = {bili:1, alb:1, inr:1, ascites:1, enceph:1};

  let html = '';
  params.forEach(p=>{
    html += '<div class="sl-row" style="margin-bottom:14px"><div class="sl-label"><span>'+p.label+'</span></div>';
    html += '<div class="mode-grid" style="grid-template-columns:repeat(3,1fr)" data-key="'+p.key+'">';
    p.opts.forEach(o=>{
      const ptText = o.pts === 1 ? 'балл' : (o.pts === 2 ? 'балла' : 'баллов');
      html += '<button class="mode-btn'+(o.pts===1?' active':'')+'" data-pts="'+o.pts+'">'+o.label+' <span style="opacity:.6">('+o.pts+' '+ptText+')</span></button>';
    });
    html += '</div></div>';
  });
  root.innerHTML = html;

  function recompute(){
    const total = Object.values(state).reduce((a,b)=>a+b,0);
    let cls, s1, s2;
    if(total<=6){ cls='A'; s1='100%'; s2='85%'; }
    else if(total<=9){ cls='B'; s1='80%'; s2='60%'; }
    else { cls='C'; s1='45%'; s2='35%'; }
    document.getElementById('cpScore').textContent = total;
    document.getElementById('cpClass').textContent = cls;
    document.getElementById('cpSurv1').textContent = s1;
    document.getElementById('cpSurv2').textContent = s2;
  }

  root.querySelectorAll('.mode-grid').forEach(grid=>{
    const key = grid.dataset.key;
    grid.querySelectorAll('.mode-btn').forEach(btn=>{
      btn.addEventListener('click', ()=>{
        grid.querySelectorAll('.mode-btn').forEach(b=>b.classList.remove('active'));
        btn.classList.add('active');
        state[key] = parseInt(btn.dataset.pts,10);
        recompute();
      });
    });
  });
  recompute();
})();

// ─── MELD-Na CALCULATOR ────────────────────────────────────────────
(function(){
  const el = document.getElementById('meldBili');
  if(!el) return;
  function $(id){ return document.getElementById(id); }
  function compute(){
    let bili = parseFloat($('meldBili').value); if(isNaN(bili)) bili=1;
    let inr = parseFloat($('meldINR').value); if(isNaN(inr)) inr=1;
    let cr = parseFloat($('meldCr').value); if(isNaN(cr)) cr=1;
    let na = parseFloat($('meldNa').value); if(isNaN(na)) na=137;
    if($('meldDialysis').checked) cr = 4.0;
    bili = Math.max(bili,1);
    inr = Math.max(inr,1);
    cr = Math.max(Math.min(cr,4.0),1.0);
    const naB = Math.max(Math.min(na,137),125);

    let meld = 3.78*Math.log(bili) + 11.2*Math.log(inr) + 9.57*Math.log(cr) + 6.43;
    meld = Math.max(6, Math.min(40, Math.round(meld)));

    let meldNaVal = meld;
    if(meld>11){
      meldNaVal = meld + 1.32*(137-naB) - (0.033*meld*(137-naB));
      meldNaVal = Math.round(meldNaVal);
    }
    meldNaVal = Math.max(6, Math.min(40, meldNaVal));

    let mort;
    if(meldNaVal<10) mort='~2% (приблизит. 90-дневная летальность)';
    else if(meldNaVal<20) mort='~6% (приблизит. 90-дневная летальность)';
    else if(meldNaVal<30) mort='~20% (приблизит. 90-дневная летальность)';
    else if(meldNaVal<40) mort='~50% (приблизит. 90-дневная летальность)';
    else mort='>70% (приблизит. 90-дневная летальность)';

    $('meldRaw').textContent = meld;
    $('meldNaScore').textContent = meldNaVal;
    $('meldMortality').textContent = mort;
  }
  ['meldBili','meldINR','meldCr','meldNa'].forEach(id=> $(id).addEventListener('input', compute));
  $('meldDialysis').addEventListener('change', compute);
  compute();
})();

// ─── SAAG CALCULATOR ───────────────────────────────────────────────
(function(){
  const el = document.getElementById('saagSerum');
  if(!el) return;
  function compute(){
    const serum = parseFloat(document.getElementById('saagSerum').value)||0;
    const asc = parseFloat(document.getElementById('saagAscites').value)||0;
    const saag = serum-asc;
    document.getElementById('saagValue').textContent = saag.toFixed(1);
    document.getElementById('saagInterp').textContent = saag>=1.1
      ? '≥ 1,1 г/дл — признак портальной гипертензии (цирроз, кардиальный асцит / застойная СН, Бадда-Киари)'
      : '< 1,1 г/дл — причина без портальной гипертензии (перитонеальный карциноматоз, туберкулез, панкреатит, нефротический синдром)';
  }
  document.getElementById('saagSerum').addEventListener('input', compute);
  document.getElementById('saagAscites').addEventListener('input', compute);
  compute();
})();

// ─── CIWA-Ar CALCULATOR ─────────────────────────────────────────────
(function(){
  const root = document.getElementById('ciwaCalc');
  if(!root) return;
  const items = [
    {key:'nausea', label:'Тошнота и рвота', max:7},
    {key:'tremor', label:'Тремор', max:7},
    {key:'sweats', label:'Профузное потоотделение', max:7},
    {key:'anxiety', label:'Тревожность / беспокойство', max:7},
    {key:'agitation', label:'Психомоторное возбуждение (ажитация)', max:7},
    {key:'tactile', label:'Тактильные нарушения / галлюцинации', max:7},
    {key:'auditory', label:'Слуховые нарушения / галлюцинации', max:7},
    {key:'visual', label:'Зрительные нарушения / галлюцинации', max:7},
    {key:'headache', label:'Головная боль / чувство распирания', max:7},
    {key:'orientation', label:'Дезориентация / помрачение сознания', max:4}
  ];
  let html = '<div class="g2" style="gap:14px 24px">';
  items.forEach(it=>{
    html += '<div class="sl-row"><div class="sl-label"><span>'+it.label+'</span><span id="ciwa_'+it.key+'_val">0</span></div>'
          + '<input type="range" min="0" max="'+it.max+'" value="0" id="ciwa_'+it.key+'"></div>';
  });
  html += '</div>';
  root.innerHTML = html;

  function compute(){
    let total = 0;
    items.forEach(it=>{
      const v = parseInt(document.getElementById('ciwa_'+it.key).value,10);
      document.getElementById('ciwa_'+it.key+'_val').textContent = v;
      total += v;
    });
    document.getElementById('ciwaScore').textContent = total;
    let interp;
    if(total<8) interp = 'Минимальный / отсутствует абстинентный синдром — динамическое наблюдение';
    else if(total<=15) interp = 'Умеренно выраженный абстинентный синдром — показано симптоматическое титрование бензодиазепинов (лоразепам/оксазепам)';
    else interp = 'Тяжелый абстинентный синдром — высокий риск судорожного синдрома и делирия (delirium tremens); агрессивная терапия, мониторинг в ОРИТ';
    document.getElementById('ciwaInterp').textContent = interp;
  }
  items.forEach(it=> document.getElementById('ciwa_'+it.key).addEventListener('input', compute));
  compute();
})();

// ─── FIB-4 / APRI / MADDREY CALCULATORS ─────────────────────────────
(function(){
  function $(id){ return document.getElementById(id); }

  function computeFib4(){
    if(!$('fib4Age')) return;
    const age=+$('fib4Age').value, ast=+$('fib4AST').value, alt=+$('fib4ALT').value, plt=+$('fib4Plt').value;
    const val = (age*ast)/(plt*Math.sqrt(alt));
    $('fib4Out').innerHTML = (isFinite(val)?val.toFixed(2):'–')+'<span class="unit">Индекс FIB-4</span>';
  }
  ['fib4Age','fib4AST','fib4ALT','fib4Plt'].forEach(id=>{ if($(id)) $(id).addEventListener('input', computeFib4); });
  computeFib4();

  function computeApri(){
    if(!$('apriAST')) return;
    const ast=+$('apriAST').value, uln=+$('apriULN').value, plt=+$('apriPlt').value;
    const val = ((ast/uln)*100)/plt;
    $('apriOut').innerHTML = (isFinite(val)?val.toFixed(2):'–')+'<span class="unit">Индекс APRI</span>';
  }
  ['apriAST','apriULN','apriPlt'].forEach(id=>{ if($(id)) $(id).addEventListener('input', computeApri); });
  computeApri();

  function computeMaddrey(){
    if(!$('maddreyPatPT')) return;
    const patPT=+$('maddreyPatPT').value, ctrlPT=+$('maddreyCtrlPT').value, bili=+$('maddreyBili').value;
    const df = 4.6*(patPT-ctrlPT)+bili;
    $('maddreyOut').textContent = isFinite(df)?df.toFixed(1):'–';
    $('maddreyInterp').textContent = df>=32
      ? 'DF ≥ 32 — тяжелое течение алкогольного гепатита; показано рассмотрение ГКС (преднизолон 40 мг/сут) при отсутствии инфекции, сепсиса, ЖКТ-кровотечения и ОПП'
      : 'DF < 32 — легкое / умеренное течение; назначение глюкокортикоидов не показано';
  }
  ['maddreyPatPT','maddreyCtrlPT','maddreyBili'].forEach(id=>{ if($(id)) $(id).addEventListener('input', computeMaddrey); });
  computeMaddrey();
})();
</script>

</body>
</html>
"""

target_path = os.path.join("books_ru", "cheatsheets", "hepatology.html")
os.makedirs(os.path.dirname(target_path), exist_ok=True)
with open(target_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Successfully written {len(html_content)} characters to {target_path}")
