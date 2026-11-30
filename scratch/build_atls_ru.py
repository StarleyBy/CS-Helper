# -*- coding: utf-8 -*-
"""
Generator for Russian ATLS Cardiothoracic Trauma Manual Cheatsheet
"""
import os

html_content = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>ATLS – Руководство по кардиоторакальной травме</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600&family=IBM+Plex+Sans:wght@300;400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#0f0a08;--bg2:#1a100a;--bg3:#221510;--bg4:#2c1c14;
  --rim:rgba(255,255,255,0.07);
  --text:#f0e8e0;--muted:#8a7060;--dim:#4a3020;
  --red:#e84040;--red-l:#ff7070;--red-d:rgba(232,64,64,0.13);--red-b:rgba(232,64,64,0.30);
  --ora:#e87830;--ora-l:#ffaa60;--ora-d:rgba(232,120,48,0.13);--ora-b:rgba(232,120,48,0.30);
  --teal:#2ab89a;--teal-d:rgba(42,184,154,0.12);--teal-b:rgba(42,184,154,0.30);
  --gold:#e8c050;--gold-d:rgba(232,192,80,0.12);
  --blue:#4898e0;--blue-d:rgba(72,152,224,0.12);
  --green:#3ec870;--green-d:rgba(62,200,112,0.12);
  --violet:#9060d4;--violet-d:rgba(144,96,212,0.12);--violet-l:#b890f8;
  --display:'Playfair Display',Georgia,serif;
  --sans:'IBM Plex Sans',system-ui,sans-serif;
  --mono:'IBM Plex Mono',monospace;
  --r:12px;--r2:20px;
}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--text);font-family:var(--sans);font-size:14px;line-height:1.65;overflow-x:hidden}
::selection{background:rgba(232,120,48,.3)}

/* HEADER */
.hdr{background:linear-gradient(160deg,#080402 0%,#120a06 55%,#1a0f08 100%);border-bottom:1px solid var(--rim);padding:28px 22px 24px;position:relative;overflow:hidden}
.hdr::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse 60% 80% at 10% 50%,rgba(232,64,64,.12) 0%,transparent 60%),radial-gradient(ellipse 50% 70% at 90% 50%,rgba(232,120,48,.09) 0%,transparent 60%);pointer-events:none}
.hdr-inner{max-width:1020px;margin:0 auto;position:relative;z-index:1}
.hdr-eyebrow{font-family:var(--mono);font-size:10px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:10px}
.hdr-title{font-family:var(--display);font-size:clamp(24px,5vw,40px);font-weight:800;line-height:1.1;letter-spacing:-.01em}
.hdr-title .atls{color:var(--red-l)}.hdr-title .sub{color:var(--ora-l);font-size:.65em;font-style:italic;font-weight:600}
.hdr-sub{font-size:13px;color:var(--muted);margin-top:10px;max-width:700px;line-height:1.55}
.hdr-pills{display:flex;flex-wrap:wrap;gap:6px;margin-top:14px}
.hdr-pill{font-size:11px;font-weight:600;padding:4px 12px;border-radius:30px;letter-spacing:.03em}
.pill-r{background:var(--red-d);color:var(--red-l);border:1px solid var(--red-b)}
.pill-o{background:var(--ora-d);color:var(--ora-l);border:1px solid var(--ora-b)}
.pill-t{background:var(--teal-d);color:var(--teal);border:1px solid var(--teal-b)}

/* NAV */
.nav-wrap{background:var(--bg2);border-bottom:1px solid var(--rim);padding:10px 14px;position:sticky;top:0;z-index:200}
.nav-grid{display:grid;grid-template-columns:repeat(13,1fr);gap:4px;max-width:1020px;margin:0 auto}
.nb{display:flex;flex-direction:column;align-items:center;gap:3px;background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:8px 3px 6px;cursor:pointer;transition:all .15s;font-family:var(--sans)}
.nb:hover{border-color:rgba(232,120,48,.4);background:rgba(232,120,48,.06)}
.nb.active{background:rgba(232,64,64,.13);border-color:var(--red)}
.nb-icon{font-size:16px;line-height:1}
.nb-lbl{font-size:8.5px;font-weight:600;color:var(--muted);text-align:center;line-height:1.2;letter-spacing:.02em}
.nb.active .nb-lbl{color:var(--red-l)}.nb:hover .nb-lbl{color:var(--text)}

/* PAGE */
.page{max-width:1020px;margin:0 auto;padding:22px 18px 70px}
.tab{display:none}.tab.active{display:block}

/* TYPOGRAPHY */
.sh{margin-bottom:20px}
.sh h2{font-family:var(--display);font-size:22px;font-weight:700;color:var(--text);display:flex;align-items:center;gap:10px}
.sh p{color:var(--muted);font-size:13px;margin-top:5px}
.stitle{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:24px 0 12px;padding-left:10px;border-left:2px solid var(--red)}
.stitle-o{border-left-color:var(--ora)}
.dv{height:1px;background:var(--rim);margin:20px 0}

/* GRIDS */
.g2{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}
.g3{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.g4{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}

/* CARDS */
.card{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);padding:18px;margin-bottom:16px}
.card h3{font-size:14px;font-weight:700;margin-bottom:10px;display:flex;align-items:center;gap:8px}
.card p,.card li{color:var(--muted);font-size:13px;line-height:1.6}
.card ul,.card ol{padding-left:16px}.card li{margin-bottom:5px}.card li strong{color:var(--text)}
.card-r{border-top:3px solid var(--red)}.card-r h3{color:var(--red-l)}
.card-o{border-top:3px solid var(--ora)}.card-o h3{color:var(--ora-l)}
.card-t{border-top:3px solid var(--teal)}.card-t h3{color:var(--teal)}
.card-g{border-top:3px solid var(--gold)}.card-g h3{color:var(--gold)}
.card-b{border-top:3px solid var(--blue)}.card-b h3{color:var(--blue)}
.card-v{border-top:3px solid var(--violet)}.card-v h3{color:var(--violet-l)}
.card-gr{border-top:3px solid var(--green)}.card-gr h3{color:var(--green)}

/* BOXES */
.box{border-radius:var(--r);padding:11px 14px;margin:10px 0;font-size:13px;line-height:1.6;color:var(--text)}
.box-r{background:var(--red-d);border-left:4px solid var(--red)}
.box-o{background:var(--ora-d);border-left:4px solid var(--ora)}
.box-t{background:var(--teal-d);border-left:4px solid var(--teal)}
.box-g{background:var(--gold-d);border-left:4px solid var(--gold)}
.box-b{background:var(--blue-d);border-left:4px solid var(--blue)}
.box-gr{background:var(--green-d);border-left:4px solid var(--green)}
.box-v{background:var(--violet-d);border-left:4px solid var(--violet)}
.box strong{font-weight:700}
.box-r strong{color:var(--red-l)}.box-o strong{color:var(--ora-l)}.box-t strong{color:var(--teal)}.box-g strong{color:var(--gold)}

/* TABLES */
.tw{overflow-x:auto;border-radius:var(--r);border:1px solid var(--rim);margin:12px 0}
table{width:100%;border-collapse:collapse;font-size:12.5px}
th{background:var(--bg3);font-weight:700;padding:8px 11px;text-align:left;border-bottom:1px solid var(--rim);letter-spacing:.03em;white-space:nowrap;color:var(--muted)}
th.r{color:var(--red-l)}th.o{color:var(--ora-l)}th.t{color:var(--teal)}th.g{color:var(--gold)}th.b{color:var(--blue)}
td{padding:8px 11px;border-bottom:1px solid var(--rim);color:var(--muted);vertical-align:top}
td.vr{color:var(--red-l);font-weight:600}td.vo{color:var(--ora-l);font-weight:600}
td.vt{color:var(--teal);font-weight:600}td.vg{color:var(--gold);font-weight:600}
td.vb{color:var(--blue);font-weight:600}td.vgr{color:var(--green);font-weight:600}
tr:last-child td{border-bottom:none}tr:hover td{background:rgba(255,255,255,.02)}td strong{color:var(--text)}

/* BADGES */
.bdg{display:inline-block;font-size:10px;font-weight:700;padding:2px 8px;border-radius:30px;margin:1px;letter-spacing:.04em}
.bdg-r{background:var(--red-d);color:var(--red-l)}.bdg-o{background:var(--ora-d);color:var(--ora-l)}
.bdg-t{background:var(--teal-d);color:var(--teal)}.bdg-g{background:var(--gold-d);color:var(--gold)}
.bdg-gr{background:var(--green-d);color:var(--green)}.bdg-v{background:var(--violet-d);color:var(--violet-l)}

/* STEPS */
.steps{counter-reset:step;padding:0;list-style:none}
.steps li{counter-increment:step;display:flex;gap:12px;margin-bottom:10px;font-size:13px;color:var(--muted)}
.steps li::before{content:counter(step);flex-shrink:0;width:22px;height:22px;border-radius:50%;background:var(--red-d);border:1px solid var(--red-b);color:var(--red-l);font-family:var(--mono);font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:1px}
.steps li strong{color:var(--text)}

/* MONO CODE */
.fm{font-family:var(--mono);font-size:12px;background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:10px 14px;margin:8px 0;color:var(--teal);display:block;white-space:pre;line-height:1.7;overflow-x:auto}

/* ABCDE PANEL */
.abcde-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(80px,1fr));gap:8px;margin-bottom:16px}
.abcde-card{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r2);padding:14px 10px;text-align:center;cursor:default;transition:all .15s}
.abcde-card:hover{border-color:rgba(232,64,64,.4);background:rgba(232,64,64,.06)}
.abcde-letter{font-family:var(--display);font-size:36px;font-weight:800;line-height:1}
.abcde-word{font-size:11px;font-weight:600;color:var(--muted);margin-top:4px;letter-spacing:.03em}
.a-c{color:var(--red-l)}.b-c{color:#e87040}.c-c{color:var(--ora-l)}.d-c{color:#d4a040}.e-c{color:var(--gold)}

/* DUAL PANEL */
.duel{display:grid;grid-template-columns:1fr auto 1fr;gap:0;border-radius:var(--r2);overflow:hidden;border:1px solid var(--rim);margin-bottom:18px}
.duel-a{background:linear-gradient(160deg,var(--bg3) 0%,rgba(232,64,64,.05) 100%);padding:20px 18px;border-right:1px solid var(--rim)}
.duel-b{background:linear-gradient(200deg,var(--bg3) 0%,rgba(232,120,48,.05) 100%);padding:20px 18px;border-left:1px solid var(--rim)}
.duel-mid{background:var(--bg3);display:flex;flex-direction:column;align-items:center;justify-content:center;width:44px;gap:6px;padding:10px 0}
.duel-mid-dot{width:7px;height:7px;border-radius:50%;background:var(--dim)}
.duel-mid-lbl{font-family:var(--mono);font-size:8px;font-weight:700;color:var(--dim);letter-spacing:.06em;writing-mode:vertical-lr;transform:rotate(180deg)}
.duel-la{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--red-l);margin-bottom:10px}
.duel-lb{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--ora-l);margin-bottom:10px}
.duel-a h3{font-size:14px;font-weight:700;color:var(--red-l);margin-bottom:8px}
.duel-b h3{font-size:14px;font-weight:700;color:var(--ora-l);margin-bottom:8px}
.duel-a p,.duel-a li,.duel-b p,.duel-b li{font-size:13px;color:var(--muted);line-height:1.6}
.duel ul{padding-left:15px}.duel li{margin-bottom:4px}.duel li strong{color:var(--text)}
@media(max-width:640px){.duel{grid-template-columns:1fr}.duel-mid{flex-direction:row;width:100%;height:28px;padding:0 10px}.duel-mid-lbl{writing-mode:horizontal-tb;transform:none}.duel-a{border-right:none;border-bottom:1px solid var(--rim)}.duel-b{border-left:none}}

/* INJURY CARD */
.inj-card{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);overflow:hidden;margin-bottom:18px}
.inj-head{background:linear-gradient(90deg,var(--red-d),var(--ora-d));border-bottom:1px solid var(--rim);padding:14px 18px;display:flex;align-items:center;gap:10px}
.inj-head h3{font-family:var(--display);font-size:17px;font-weight:700;color:var(--red-l)}
.inj-head .urgency{font-family:var(--mono);font-size:10px;font-weight:700;padding:3px 10px;border-radius:20px;letter-spacing:.06em}
.urg-i{background:rgba(232,64,64,.3);color:var(--red-l);border:1px solid var(--red)}
.urg-u{background:rgba(232,120,48,.3);color:var(--ora-l);border:1px solid var(--ora)}
.inj-body{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:0}
.inj-col{padding:14px 16px;border-right:1px solid var(--rim)}
.inj-col:last-child{border-right:none}
.inj-col-lbl{font-family:var(--mono);font-size:9px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.inj-col ul{padding-left:15px;list-style:disc}
.inj-col li{font-size:12.5px;color:var(--muted);margin-bottom:4px;line-height:1.5}
.inj-col li strong{color:var(--text)}
.inj-col p{font-size:12.5px;color:var(--muted);line-height:1.5}

/* SHOCK TABLE special */
.shock-type{display:inline-block;font-family:var(--mono);font-size:11px;font-weight:700;padding:2px 10px;border-radius:6px;margin-bottom:4px}

/* CALCULATOR */
.calc-wrap{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);padding:20px;margin-bottom:18px}
.calc-title{font-family:var(--display);font-size:16px;font-weight:700;color:var(--ora-l);margin-bottom:16px;display:flex;align-items:center;gap:10px}
.calc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin-bottom:14px}
.calc-field label{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);display:block;margin-bottom:5px}
.calc-field input,.calc-field select{width:100%;background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:8px 12px;color:var(--text);font-family:var(--sans);font-size:max(13px,16px);outline:none;transition:border .15s}
.calc-field input:focus,.calc-field select:focus{border-color:var(--ora)}
.calc-field select option{background:var(--bg3)}
.calc-btn{background:linear-gradient(135deg,var(--red),var(--ora));border:none;border-radius:var(--r);padding:10px 24px;color:#fff;font-family:var(--sans);font-size:13px;font-weight:700;cursor:pointer;transition:opacity .15s}
.calc-btn:hover{opacity:.85}
.calc-result{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:14px;margin-top:12px;display:none}
.calc-result.show{display:block}
.calc-result-title{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.calc-result-val{font-family:var(--display);font-size:28px;font-weight:800;margin-bottom:4px}
.calc-result-interp{font-size:13px;color:var(--muted);line-height:1.5}

/* DECISION ASSISTANT */
.da-wrap{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);padding:20px;margin-bottom:18px}
.da-title{font-family:var(--display);font-size:16px;font-weight:700;color:var(--red-l);margin-bottom:16px}
.da-row{margin-bottom:12px}
.da-row label{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);display:block;margin-bottom:5px}
.da-opts{display:flex;flex-wrap:wrap;gap:6px}
.da-opt{background:var(--bg3);border:1px solid var(--rim);border-radius:30px;padding:5px 14px;font-size:12.5px;cursor:pointer;transition:all .13s;color:var(--muted)}
.da-opt:hover,.da-opt.sel{background:var(--red-d);border-color:var(--red);color:var(--red-l);font-weight:600}
.da-output{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:16px;margin-top:14px;display:none}
.da-output.show{display:block}
.da-out-section{margin-bottom:12px}
.da-out-section:last-child{margin-bottom:0}
.da-out-lbl{font-family:var(--mono);font-size:9.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
.da-out-val{font-size:13px;color:var(--text);line-height:1.6}
.da-out-val.urgent{color:var(--red-l);font-weight:700}
.da-out-val.caution{color:var(--ora-l);font-weight:600}
.da-out-val.safe{color:var(--teal);font-weight:600}

/* ALGO SVG */
.algo-wrap{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r2);padding:16px;margin:12px 0;overflow-x:auto}
.algo-wrap svg{min-width:480px}

.footnote{text-align:center;font-size:11px;color:var(--dim);padding:24px 0 0;border-top:1px solid var(--rim);margin-top:36px}

/* MEDIA QUERIES */
@media(max-width:900px){
  .nav-grid{grid-template-columns:repeat(7,1fr);gap:4px}
  .nb-lbl{font-size:7.5px}
}
@media(max-width:700px){
  .nav-grid{grid-template-columns:repeat(5,1fr);gap:4px}
  .nb{padding:7px 2px 5px}
  .nb-icon{font-size:15px}
  .nb-lbl{font-size:7px}
  .g2,.g3,.g4{grid-template-columns:1fr}
  .page{padding:16px 12px 60px}
}
@media(max-width:480px){
  .nav-wrap{padding:8px 0;overflow-x:auto;-webkit-overflow-scrolling:touch}
  .nav-grid{
    display:flex;flex-wrap:nowrap;
    gap:5px;padding:0 10px;
    width:max-content;max-width:none;margin:0
  }
  .nb{min-width:62px;width:62px;flex-shrink:0;padding:8px 4px 6px;border-radius:10px}
  .nb-icon{font-size:16px}
  .nb-lbl{font-size:8px;white-space:normal;line-height:1.15}
  .abcde-card{padding:10px 4px}
  .abcde-letter{font-size:26px}
  .abcde-word{font-size:9.5px}
  .hdr{padding:16px 14px 18px}
  .hdr-title{font-size:22px}
  .hdr-sub{font-size:12px}
  .hdr-pills{gap:5px}
  .hdr-pill{font-size:10px;padding:3px 9px}
  .page{padding:14px 10px 56px}
  .sh h2{font-size:18px}
  .stitle{font-size:9.5px}
  .g2,.g3,.g4{grid-template-columns:1fr}
  .card{padding:14px}
  .card h3{font-size:13px}
  .inj-body{grid-template-columns:1fr}
  .inj-col{border-right:none;border-bottom:1px solid var(--rim)}
  .inj-col:last-child{border-bottom:none}
  .inj-head h3{font-size:14px}
  .inj-head{padding:12px 14px;flex-wrap:wrap;gap:6px}
  .duel{grid-template-columns:1fr}
  .duel-mid{flex-direction:row;width:100%;height:26px;padding:0 10px}
  .duel-mid-lbl{writing-mode:horizontal-tb;transform:none}
  .duel-a{border-right:none;border-bottom:1px solid var(--rim)}
  .duel-b{border-left:none}
  .duel-a,.duel-b{padding:14px}
  .tw{overflow-x:auto;-webkit-overflow-scrolling:touch}
  .tw table{min-width:480px;font-size:11.5px}
  th,td{padding:7px 8px}
  .steps li{font-size:12px;gap:10px}
  .calc-wrap{padding:14px}
  .calc-grid{grid-template-columns:1fr}
  .calc-field input,.calc-field select{font-size:14px;padding:9px 12px}
  .da-wrap{padding:14px}
  .da-opts{gap:5px}
  .da-opt{font-size:12px;padding:6px 12px}
  .box{font-size:12.5px;padding:10px 12px}
  .algo-wrap{padding:10px;border-radius:var(--r)}
  .algo-wrap svg{min-width:600px}
  body{font-size:13px}
}
</style>
</head>
<body>

<!-- HEADER -->
<div class="hdr">
  <div class="hdr-inner">
    <div class="hdr-eyebrow">Advanced Trauma Life Support · Сердечно-сосудистая хирургия · Интенсивная терапия · Неотложная медицина</div>
    <h1 class="hdr-title">
      <span class="atls">ATLS</span> &nbsp;<span class="sub">Руководство по кардиоторакальной травме</span>
    </h1>
    <div class="hdr-sub">Клиническое руководство по ведению тяжелой травмы с углубленным акцентом на повреждения грудной клетки и сердечно-сосудистой системы — для кардиоторакальных хирургов, анестезиологов-реаниматологов и врачей экстренной медицины.</div>
    <div class="hdr-pills">
      <span class="hdr-pill pill-r">Первичный осмотр · ABCDE</span>
      <span class="hdr-pill pill-o">Травма грудной клетки · Травма аорты</span>
      <span class="hdr-pill pill-t">Реанимационная торакотомия · TEVAR</span>
      <span class="hdr-pill pill-r">Клинические алгоритмы · Калькуляторы</span>
    </div>
  </div>
</div>

<!-- NAV -->
<div class="nav-wrap">
  <div class="nav-grid">
    <button class="nb active" onclick="gt(0,this)"><span class="nb-icon">🚑</span><span class="nb-lbl">Обзор и ABCDE</span></button>
    <button class="nb" onclick="gt(1,this)"><span class="nb-icon">💨</span><span class="nb-lbl">Дых. пути (A)</span></button>
    <button class="nb" onclick="gt(2,this)"><span class="nb-icon">🫁</span><span class="nb-lbl">Вентиляция (B)</span></button>
    <button class="nb" onclick="gt(3,this)"><span class="nb-icon">🩸</span><span class="nb-lbl">Кровообращ. (C)</span></button>
    <button class="nb" onclick="gt(4,this)"><span class="nb-icon">🫀</span><span class="nb-lbl">Травма сердца</span></button>
    <button class="nb" onclick="gt(5,this)"><span class="nb-icon">🩻</span><span class="nb-lbl">Аорта и сосуды</span></button>
    <button class="nb" onclick="gt(6,this)"><span class="nb-icon">🔬</span><span class="nb-lbl">eFAST и Лучи</span></button>
    <button class="nb" onclick="gt(7,this)"><span class="nb-icon">🏥</span><span class="nb-lbl">Торакотомия / RT</span></button>
    <button class="nb" onclick="gt(8,this)"><span class="nb-icon">🧮</span><span class="nb-lbl">Калькуляторы</span></button>
    <button class="nb" onclick="gt(9,this)"><span class="nb-icon">🤖</span><span class="nb-lbl">Алгоритмы решений</span></button>
    <button class="nb" onclick="gt(10,this)"><span class="nb-icon">🧠</span><span class="nb-lbl">Статус D &amp; E</span></button>
    <button class="nb" onclick="gt(11,this)"><span class="nb-icon">👥</span><span class="nb-lbl">Особые группы</span></button>
    <button class="nb" onclick="gt(12,this)"><span class="nb-icon">🔪</span><span class="nb-lbl">Хирург. атлас</span></button>
  </div>
</div>

<main class="page">

<!-- ═══════════════════════════ TAB 0: OVERVIEW & ABCDE ═══════════════════════════ -->
<section class="tab active" id="t0">
  <div class="sh"><h2>🚑 Обзор и первичный осмотр</h2><p>Методология ATLS, эпидемиология травмы и первичный осмотр (Primary Survey) по схеме ABCDE с кардиоторакальным фокусом.</p></div>

  <!-- ABCDE visual -->
  <div class="stitle">Первичный осмотр — система ABCDE</div>
  <div class="abcde-grid">
    <div class="abcde-card"><div class="abcde-letter a-c">A</div><div class="abcde-word">Airway<br>+ Контроль ШОП</div></div>
    <div class="abcde-card"><div class="abcde-letter b-c">B</div><div class="abcde-word">Breathing<br>+ Вентиляция</div></div>
    <div class="abcde-card"><div class="abcde-letter c-c">C</div><div class="abcde-word">Circulation<br>+ Гемостаз</div></div>
    <div class="abcde-card"><div class="abcde-letter d-c">D</div><div class="abcde-word">Disability<br>+ ШКГ / Неврология</div></div>
    <div class="abcde-card"><div class="abcde-letter e-c">E</div><div class="abcde-word">Exposure<br>+ Термоконтроль</div></div>
  </div>

  <!-- Algorithm SVG -->
  <div class="stitle">Алгоритм действий при поступлении пострадавшего</div>
  <div class="algo-wrap">
    <svg viewBox="0 0 820 320" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:820px;display:block;margin:0 auto">
      <defs>
        <marker id="arr" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#8a7060"/></marker>
        <marker id="arr-r" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#e84040"/></marker>
      </defs>
      <!-- Boxes -->
      <rect x="330" y="10" width="160" height="40" rx="10" fill="rgba(232,64,64,0.2)" stroke="#e84040" stroke-width="1.5"/>
      <text x="410" y="34" text-anchor="middle" fill="#ff7070" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ПОСТУПЛЕНИЕ С ТРАВМОЙ</text>

      <rect x="310" y="80" width="200" height="40" rx="10" fill="rgba(232,120,48,0.15)" stroke="#e87830" stroke-width="1.5"/>
      <text x="410" y="104" text-anchor="middle" fill="#ffaa60" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ПЕРВИЧНЫЙ ОСМОТР (ABCDE)</text>

      <rect x="310" y="150" width="200" height="40" rx="10" fill="rgba(232,192,80,0.12)" stroke="#e8c050" stroke-width="1.5"/>
      <text x="410" y="174" text-anchor="middle" fill="#e8c050" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">РЕАНИМАЦИОННЫЕ МЕРЫ</text>

      <rect x="310" y="220" width="200" height="40" rx="10" fill="rgba(42,184,154,0.12)" stroke="#2ab89a" stroke-width="1.5"/>
      <text x="410" y="244" text-anchor="middle" fill="#2ab89a" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ВТОРИЧНЫЙ ОСМОТР</text>

      <rect x="300" y="290" width="220" height="26" rx="8" fill="rgba(72,152,224,0.12)" stroke="#4898e0" stroke-width="1.5"/>
      <text x="410" y="307" text-anchor="middle" fill="#4898e0" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">СПЕЦИАЛИЗИРОВАННАЯ ПОМОЩЬ</text>

      <!-- Arrows center -->
      <line x1="410" y1="50" x2="410" y2="78" stroke="#8a7060" stroke-width="1.5" marker-end="url(#arr)"/>
      <line x1="410" y1="120" x2="410" y2="148" stroke="#8a7060" stroke-width="1.5" marker-end="url(#arr)"/>
      <line x1="410" y1="190" x2="410" y2="218" stroke="#8a7060" stroke-width="1.5" marker-end="url(#arr)"/>
      <line x1="410" y1="260" x2="410" y2="288" stroke="#8a7060" stroke-width="1.5" marker-end="url(#arr)"/>

      <!-- Left branch: Life-threatening -->
      <line x1="310" y1="100" x2="240" y2="100" stroke="#e84040" stroke-width="1.2" stroke-dasharray="4,3"/>
      <rect x="50" y="76" width="190" height="48" rx="10" fill="rgba(232,64,64,0.13)" stroke="#e84040" stroke-width="1.2"/>
      <text x="145" y="95" text-anchor="middle" fill="#ff7070" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">НЕПОСРЕДСТВЕННАЯ</text>
      <text x="145" y="109" text-anchor="middle" fill="#ff7070" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">УГРОЗА ЖИЗНИ</text>
      <text x="145" y="121" text-anchor="middle" fill="#8a7060" font-size="9.5" font-family="IBM Plex Sans,sans-serif">Напряж. ПТ · Тампонада · Гемоторакс</text>

      <!-- Right branch: Adjuncts -->
      <line x1="510" y1="100" x2="570" y2="100" stroke="#e87830" stroke-width="1.2" stroke-dasharray="4,3"/>
      <rect x="570" y="76" width="180" height="48" rx="10" fill="rgba(232,120,48,0.13)" stroke="#e87830" stroke-width="1.2"/>
      <text x="660" y="95" text-anchor="middle" fill="#ffaa60" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">ДИАГНОСТИЧЕСКИЕ МЕТОДЫ</text>
      <text x="660" y="109" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">ЭКГ · eFAST · Рентген ОГК</text>
      <text x="660" y="121" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">В/в доступ · Анализы · КТ</text>

      <!-- Right branch: Surgery -->
      <line x1="510" y1="170" x2="570" y2="170" stroke="#9060d4" stroke-width="1.2" stroke-dasharray="4,3"/>
      <rect x="570" y="152" width="180" height="38" rx="10" fill="rgba(144,96,212,0.13)" stroke="#9060d4" stroke-width="1.2"/>
      <text x="660" y="167" text-anchor="middle" fill="#b890f8" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">РЕАНИМАЦИОННАЯ</text>
      <text x="660" y="181" text-anchor="middle" fill="#b890f8" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">ТОРАКОТОМИЯ (RT)?</text>
    </svg>
  </div>

  <!-- Immediately life-threatening -->
  <div class="stitle">Жизнеугрожающие состояния грудной клетки — «Смертельная шестерка» (Lethal Six)</div>
  <div class="g3">
    <div class="card card-r"><h3>⚡ Напряженный пневмоторакс</h3><p>Смещение средостения; обструктивный шок. Экстренная декомпрессия иглой немедленно — <strong>не ждать рентгенографии ОГК!</strong></p></div>
    <div class="card card-r"><h3>⚡ Открытый пневмоторакс</h3><p>Присасывающая рана грудной клетки; немедленное наложение окклюзионной повязки с 3-сторонним клапаном (flutter valve).</p></div>
    <div class="card card-r"><h3>⚡ Массивный гемоторакс</h3><p>&gt;1500 мл крови в плевральной полости; дренирование по Бюлау; торакотомия при продолжающемся сбросе &gt;200 мл/ч за 2–4 ч.</p></div>
    <div class="card card-r"><h3>⚡ Флотирующая грудная клетка</h3><p>Окончатый перелом ≥3 смежных ребер в ≥2 местах; парадоксальное дыхание; интубация трахеи и ИВЛ при дыхательной недостаточности.</p></div>
    <div class="card card-r"><h3>⚡ Тампонада сердца</h3><p>Триада Бека; обструктивный шок; верификация по eFAST. Экстренный перикардиоцентез или реанимационная торакотомия.</p></div>
    <div class="card card-r"><h3>⚡ Обструкция дыхательных путей</h3><p>Немедленная оценка; тройной прием Сафара (выдвижение челюсти); аспирация секрета; интубация при ШКГ ≤8 или стридоре.</p></div>
  </div>

  <!-- Epidemiology -->
  <div class="stitle">Эпидемиология и механизмы травмы</div>
  <div class="g2">
    <div class="card card-o">
      <h3>🚗 Тупая травма (Blunt Trauma)</h3>
      <ul>
        <li><strong>Преобладающий механизм в развитых странах:</strong> ДТП, кататравма (падение с высоты), раздавливание</li>
        <li>Травматический разрыв аорты (перешеек аорты / isthmus, механизм внезапного торможения)</li>
        <li>Тупая травма миокарда / ушиб сердца (удар о рулевое колесо, перелом грудины)</li>
        <li>Множественные переломы ребер, окончатые переломы, ушиб легких (pulmonary contusion)</li>
        <li>Травматический разрыв диафрагмы (левосторонний &gt; правостороннего)</li>
      </ul>
    </div>
    <div class="card card-r">
      <h3>🔫 Проникающая травма (Penetrating Trauma)</h3>
      <ul>
        <li><strong>Огнестрельные ранения:</strong> Высокая кинетическая энергия; непредсказуемая траектория раневого канала и кавитация</li>
        <li><strong>Колото-резаные ранения:</strong> Низкая скорость; прямой раневой канал; высокая частота ранений сердца</li>
        <li>80% проникающих ранений сердца приходятся на ПЖ (переднее анатомическое положение)</li>
        <li>Тампонада перикарда чаще развивается при колотых ранениях, чем при дефектах от огнестрельных ран</li>
      </ul>
    </div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 1: AIRWAY ═══════════════════════════ -->
<section class="tab" id="t1">
  <div class="sh"><h2>💨 Дыхательные пути и контроль ШОП (Airway - A)</h2><p>Оценка проходимости дыхательных путей, алгоритм трудных ДП, экстренные хирургические доступы и кардиоторакальные риски.</p></div>

  <div class="stitle">Оценка проходимости дыхательных путей</div>
  <div class="card card-r">
    <h3>🔍 Первичная оценка дыхательных путей</h3>
    <div class="g2">
      <div>
        <p style="color:var(--red-l);font-weight:700;margin-bottom:6px">Признаки угрожающей обструкции ДП</p>
        <ul>
          <li><strong>Психомоторное возбуждение / спутанность:</strong> гипоксия, пока не доказано обратное</li>
          <li>Стридор, клокотание, дисфония / осиплость голоса</li>
          <li>Участие вспомогательной дыхательной мускулатуры; парадоксальное дыхание</li>
          <li>Переломы костей лицевого скелета, нижней челюсти; массивное кровотечение в ротоглотку</li>
          <li>Девиация трахеи (поздний признак — напряженный ПТ / гематома шеи)</li>
          <li>Подкожная эмфизема шеи и груди (разрыв трахеобронхиального дерева)</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--ora-l);font-weight:700;margin-bottom:6px">Показания к установке искусственных ДП (ИВЛ)</p>
        <ul>
          <li>Кома по шкале Глазго (ШКГ ≤8 баллов)</li>
          <li>Невозможность поддержания проходимости ДП консервативно</li>
          <li>Высокий риск аспирации (кровь, регургитация желудочного содержимого)</li>
          <li>Прогрессирующее сдавление ДП (нарастающая гематома шеи, термоингаляционная травма)</li>
          <li>Тяжелая дыхательная недостаточность (ЧДД &gt;30/мин, SpO₂ &lt;90% на O₂)</li>
          <li>Планируемое экстренное оперативное вмешательство под общей анестезией</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="stitle">Алгоритм при неудавшейся интубации (Failed Airway)</div>
  <div class="algo-wrap">
    <code class="fm" style="background:transparent;border:none;padding:0">
Попытка оротрахеальной интубации
         │
    ──────────────
    │             │
  Успех        НЕУДАЧА (≤2 попыток опытного специалиста)
    │             │
Подтверждение  Поддержание оксигенации (мешок Амбу / надгортанный воздуховод / ларингеальная маска)
(капнография      │
с кривой CO₂)     │
             Вентиляция эффективна?
             ├── ДА → Интубация в сознании / видеоларингоскопия / фибробронхоскопия
             └── НЕТ → НЕ МОГУ ИНТУБИРОВАТЬ · НЕ МОГУ ВЕНТИЛИРОВАТЬ (CICV)
                             │
                    ХИРУРГИЧЕСКИЕ ДЫХАТЕЛЬНЫЕ ПУТИ
                    ├── Коникотомия (экстренно — метод выбора)
                    └── Хирургическая трахеостомия (при наличии времени и условий)</code>
  </div>

  <div class="stitle">Хирургические дыхательные пути и торакальная специфика</div>
  <div class="duel">
    <div class="duel-a">
      <div class="duel-la">Хирургическая коникотомия</div>
      <ul>
        <li><strong>Показание:</strong> Ситуация «не могу интубировать, не могу вентилировать» (CICV)</li>
        <li>Ориентир: перстнещитовидная мембрана (между щитовидным и перстневидным хрящами)</li>
        <li><strong>Техника:</strong> Поперечный разрез кожи и мембраны → расширение зажимом → введение эндотрахеальной трубки №6.0 с манжетой</li>
        <li>Подтверждение положения капнографией с регистрацией кривой CO₂</li>
        <li><strong>Конверсия в хирургическую трахеостомию:</strong> В течение 24–72 ч (профилактика подскладочного стеноза)</li>
      </ul>
      <div class="box box-r" style="margin-top:10px"><strong>Противопоказания:</strong> Прямое повреждение гортани/трахеи с отрывом; возраст &lt;8 лет (применять пункционную игловую коникотомию с инсуффляцией O₂).</div>
    </div>
    <div class="duel-mid"><div class="duel-mid-dot"></div><div class="duel-mid-lbl">AIRWAY</div><div class="duel-mid-dot"></div></div>
    <div class="duel-b">
      <div class="duel-lb">Кардиоторакальные особенности</div>
      <ul>
        <li><strong>Гематома средостения:</strong> Нарастающая гематома при травме магистральных сосудов компремирует трахею; индукция анестезии и миорелаксанты могут вызвать полный коллапс ДП</li>
        <li><strong>Разрыв трахеобронхиального дерева:</strong> Сохранять спонтанное дыхание, если возможно; интубация под контролем фибробронхоскопа за зону разрыва; раздельная интубация легких</li>
        <li><strong>Синдром верхней полой вены:</strong> Венозный застой шеи и лица; отек слизистых ДП; ранняя упреждающая интубация до нарастания отека</li>
        <li><strong>Повторный доступ:</strong> При предшествующей стернотомии учитывать спаечный процесс в переднем средостении при экстренных доступах</li>
      </ul>
    </div>
  </div>

  <div class="stitle">Разрыв трахеобронхиального дерева — скрытая угроза</div>
  <div class="inj-card">
    <div class="inj-head">
      <h3>Повреждение трахеи и главных бронхов (Tracheobronchial Injury)</h3>
      <span class="urgency urg-i">ЭКСТРЕННО — НЕОТЛОЖНАЯ ПОМОЩЬ</span>
    </div>
    <div class="inj-body">
      <div class="inj-col"><div class="inj-col-lbl">Механизм травмы</div><ul><li>Тупая травма: резкая децелерация при ДТП; 80% разрывов происходят в пределах 2 см от бифуркации трахеи (киля / carina)</li><li>Проникающая травма: огнестрельные и колотые ранения шеи и верхнего средостения</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Клинические признаки</div><ul><li>Кровохарканье (haemoptysis)</li><li>Массивная, быстро нарастающая подкожная эмфизема</li><li>Напряженный пневмоторакс, не купируемый дренированием</li><li>Непрекращающийся массивный сброс воздуха по плевральному дренажу</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Лучевая диагностика</div><ul><li>Рентген ОГК: пневмомедиастинум, симптом «павшего легкого» (fallen lung sign — легкое коллабировано книзу и латерально к диафрагме)</li><li>КТ ОГК: дефект стенки трахеи, газ в средостении</li><li><strong>Фибробронхоскопия:</strong> Золотой стандарт диагностики и навигации для интубации</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Хирургическая тактика</div><ul><li>Селективная интубация интактного легкого за зону дефекта</li><li>Первичный шов рассасывающейся нитью (PDS/Викрил 3-0 или 4-0)</li><li>Правосторонняя заднебоковая торакотомия для правого бронха и бифуркации</li><li>Срединная стернотомия для дистальной трети трахеи</li></ul></div>
    </div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 2: BREATHING ═══════════════════════════ -->
<section class="tab" id="t2">
  <div class="sh"><h2>🫁 Дыхание и вентиляция (Breathing - B)</h2><p>Жизнеугрожающие повреждения плевральной полости и легких — ранняя диагностика, экстренная декомпрессия и хирургическая тактика.</p></div>

  <!-- Tension PTX -->
  <div class="inj-card">
    <div class="inj-head"><h3>Напряженный (клапанный) пневмоторакс</h3><span class="urgency urg-i">ЭКСТРЕННО — НЕ ДОПУСКАТЬ ЗАДЕРЖЕК</span></div>
    <div class="inj-body">
      <div class="inj-col"><div class="inj-col-lbl">Патофизиология</div><p>Клапанный механизм: воздух поступает в плевральную полость на вдохе и не выходит на выдохе → нарастание внутриплеврального давления → смещение средостения → перегиб и компрессия полых вен → падение венозного возврата → обструктивный шок → асистолия / ЭМД</p></div>
      <div class="inj-col"><div class="inj-col-lbl">Клиническая триада</div><ul><li><strong>Острая дыхательная недостаточность</strong>, тахипноэ</li><li><strong>Полное отсутствие дыхательных шумов</strong> на стороне поражения</li><li><strong>Артериальная гипотензия / декомпенсированный обструктивный шок</strong></li><li>Девиация трахеи в здоровую сторону (поздний симптом)</li><li>Набухание яремных вен (может отсутствовать при тяжелой сопутствующей гиповолемии)</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">УЗИ-признаки (eFAST)</div><ul><li><strong>Отсутствие скольжения легкого (absent lung sliding)</strong></li><li><strong>Симптом штрихкода / стратосферы</strong> в M-режиме (исчезновение симптома «песчаного берега»)</li><li>Симптом точки легкого (Lung point) — 100% патогномоничен для границы пневмоторакса</li><li>Полное отсутствие B-линий (хвостов комет)</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Экстренная тактика</div><ul><li><strong>Игольная декомпрессия:</strong> 2-е м/р по среднеключичной линии (MCL) или 4–5-е м/р по передней подмышечной линии (AAL) иглой/катетером 14–16G длиною ≥7 см</li><li>Дренирование плевральной полости трубкой 28–32 Fr сразу после декомпрессии</li><li>При остановке сердца — экстренная двусторонняя пальцевая торакостомия</li><li><strong>Категорически запрещено ждать рентгенографию ОГК!</strong></li></ul></div>
    </div>
  </div>

  <!-- Massive haemothorax -->
  <div class="inj-card">
    <div class="inj-head"><h3>Массивный гемоторакс</h3><span class="urgency urg-i">ЭКСТРЕННО — ВЫСОКИЙ РИСК ЛЕТАЛЬНОСТИ</span></div>
    <div class="inj-body">
      <div class="inj-col"><div class="inj-col-lbl">Клинический критерий</div><p>Одномоментное поступление <strong>&gt;1500 мл</strong> крови по плевральному дренажу или продолжающееся кровотечение <strong>&gt;200 мл/ч в течение 2–4 часов</strong>. Источники: межреберные артерии, внутренняя грудная артерия, разрыв легочной паренхимы, повреждение магистральных сосудов.</p></div>
      <div class="inj-col"><div class="inj-col-lbl">Диагностика</div><ul><li>Укорочение / притупление перкуторного звука на стороне гемоторакса</li><li>Ослабление или отсутствие дыхания</li><li>Геморрагический шок (бледность, тахикардия, гипотония)</li><li>Рентген ОГК: массивное гомогенное затемнение гемиторакса</li><li>eFAST: свободная анэхогенная жидкость в реберно-диафрагмальном синусе</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Первичная реанимация</div><ul><li>Два периферических катетера 14–16G; активация Протокола массивной трансфузии (ПМТ)</li><li>Дренирование плевральной полости толстой трубкой 32–36 Fr в 5-м м/р по передней подмышечной линии</li><li>Аппаратная реинфузия аутокрови (Cell Saver / системы сбора аутокрови)</li><li>Точный почасовой учет отделяемого по дренажу</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Показания к экстренной торакотомии</div><ul><li><strong>Одномоментная эвакуация &gt;1500 мл крови</strong></li><li><strong>Темп кровопотери &gt;200 мл/ч на протяжении 2–4 часов подряд</strong></li><li>Стойкая гемодинамическая нестабильность, несмотря на трансфузию компонентов крови</li><li>Свернувшийся гемоторакс (показана ранняя ВАТС или торакотомия)</li><li>Хирургический доступ: переднебоковая или заднебоковая торакотомия</li></ul></div>
    </div>
  </div>

  <!-- Open PTX -->
  <div class="inj-card">
    <div class="inj-head"><h3>Открытый пневмоторакс (Присасывающая рана грудной клетки)</h3><span class="urgency urg-i">ЭКСТРЕННО</span></div>
    <div class="inj-body">
      <div class="inj-col"><div class="inj-col-lbl">Патофизиология</div><p>Если диаметр раны стенки груди превышает ⅔ диаметра трахеи, воздух при вдохе устремляется через рану по пути наименьшего сопротивления. Возникает маятникообразное движение воздуха, шунтирование и глубокая гипоксемия.</p></div>
      <div class="inj-col"><div class="inj-col-lbl">Клиническая картина</div><ul><li>Зияющий дефект стенки грудной клетки с характерным свистящим/присасывающим звуком</li><li>Тяжелая дыхательная недостаточность, цианоз</li><li>Быстрое развитие гипоксии и риск вторичного напряженного пневмоторакса</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Неотложная помощь</div><ul><li>Окклюзионная повязка, фиксированная с 3 сторон (эффект лепесткового клапана) — или специализированная клапанная наклейка (Chest Seal)</li><li>Дренирование плевральной полости трубкой 28–32 Fr через отдельный разрез вне раны</li><li><strong>Категорически запрещено герметизировать рану наглухо без дренажа</strong> (опасность мгновенной трансформации в напряженный ПТ)</li><li>Окончательная хирургическая обработка и пластика дефекта в операционной</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Хирургические аспекты</div><p>Проникающие дефекты грудной стенки ≥3 см требуют послойного ушивания с возможной мышечной пластикой (m. latissimus dorsi или m. pectoralis major) или укреплением сетчатым имплантатом.</p></div>
    </div>
  </div>

  <!-- Flail chest -->
  <div class="inj-card">
    <div class="inj-head"><h3>Флотирующая грудная клетка (Окончатый перелом ребер)</h3><span class="urgency urg-u">СРОЧНО — ВЫСОКИЙ РИСК ОРДС</span></div>
    <div class="inj-body">
      <div class="inj-col"><div class="inj-col-lbl">Определение и патогенез</div><p>Перелом ≥3 смежных ребер минимум по двум анатомическим линиям с формированием свободного костного фрагмента (реберной створки), движущегося парадоксально дыханию. Основной фактор летальности — сопутствующий тяжелый ушиб легкого (pulmonary contusion).</p></div>
      <div class="inj-col"><div class="inj-col-lbl">Клинические проявления</div><ul><li>Парадоксальная экскурсия грудной клетки (западание створки на вдохе, выбухание на выдохе)</li><li>Выраженный болевой синдром, поверхностное щадящее дыхание, тахипноэ</li><li>Костная крепитация и патологическая подвижность при пальпации</li><li>КТ ОГК — золотой стандарт оценки объема ушиба легких и архитектоники переломов</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Консервативная терапия</div><ul><li>Кислородотерапия; адекватное мультимодальное обезболивание (эпидуральная блокада, паравертебральная блокада или блокада межреберных нервов)</li><li>Интубация трахеи и ИВЛ с ПДКВ (PEEP) при ЧДД &gt;30/мин, PaO₂/FiO₂ &lt;200, истощении дыхательной мускулатуры</li><li>Агрессивная санация трахеобронхиального дерева, ранняя мобилизация</li><li>Рестриктивная инфузионная терапия (минимизация отека в зоне ушиба легких)</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Остеосинтез ребер (ORIF)</div><ul><li><strong>Показания:</strong> Зависимость от ИВЛ, невозможность купирования боли, деформация каркаса груди, открытая торакотомия по другим показаниям</li><li>Фиксация низкопрофильными анатомическими титановыми пластинами</li><li>Доказано снижает длительность ИВЛ, частоту внутрибольничной пневмонии и койко-день в ОРИТ</li></ul></div>
    </div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 3: CIRCULATION ═══════════════════════════ -->
<section class="tab" id="t3">
  <div class="sh"><h2>🩸 Кровообращение и геморрагический шок (Circulation - C)</h2><p>Классификация травматического шока, гемостатическая реанимация, протокол массивной трансфузии и дифференциация кардиоторакального шока.</p></div>

  <div class="stitle">Геморрагический шок — классификация ATLS</div>
  <div class="card card-r">
    <h3>📊 Степени тяжести геморрагического шока по ATLS</h3>
    <div class="tw"><table>
      <thead><tr><th>Класс шока</th><th class="r">Объем кровопотери (мл)</th><th class="r">Дефицит ОЦК (%)</th><th>ЧСС (/мин)</th><th>АД</th><th>ЧДД (/мин)</th><th>Психический статус</th></tr></thead>
      <tbody>
        <tr><td><span class="bdg bdg-gr">Класс I</span></td><td class="vgr">&lt;750 мл</td><td class="vgr">&lt;15%</td><td>&lt;100</td><td>В норме</td><td>14–20</td><td>Норма / легкое беспокойство</td></tr>
        <tr><td><span class="bdg bdg-g">Класс II</span></td><td class="vg">750–1500 мл</td><td class="vg">15–30%</td><td>100–120</td><td>В норме</td><td>20–30</td><td>Умеренное беспокойство / тревога</td></tr>
        <tr><td><span class="bdg bdg-o">Класс III</span></td><td class="vo">1500–2000 мл</td><td class="vo">30–40%</td><td>120–140</td><td>Снижено (гипотония)</td><td>30–40</td><td>Спутанность сознания / заторможенность</td></tr>
        <tr><td><span class="bdg bdg-r">Класс IV</span></td><td class="vr">&gt;2000 мл</td><td class="vr">&gt;40%</td><td>&gt;140</td><td>Резко снижено</td><td>&gt;35</td><td>Сопор / кома</td></tr>
      </tbody>
    </table></div>
    <div class="box box-o">Клинический маркер скрытого шока: <strong>Шоковый индекс (ШИ = ЧСС / САД).</strong> В норме ШИ = 0,5–0,7. Значение ШИ &gt;1,0 свидетельствует о жизнеугрожающей кровопотере. ШИ &gt;1,4 указывает на декомпенсированный шок — немедленно активировать Протокол массивной трансфузии (ПМТ).</div>
  </div>

  <!-- Shock differentiation -->
  <div class="stitle">Дифференциальная диагностика видов шока при торакальной травме</div>
  <div class="card card-o">
    <h3>🔎 Дифференциально-диагностическая таблица шока</h3>
    <div class="tw"><table>
      <thead><tr><th>Тип шока</th><th class="r">ЦВД / Яремные вены</th><th>Кожные покровы</th><th>Данные eFAST / ЭхоКГ</th><th>Ответ на инфузионную пробу</th><th class="o">Ключевой диагностический признак</th></tr></thead>
      <tbody>
        <tr><td><span class="bdg bdg-r">Геморрагический</span></td><td>↓ Спавшиеся вены</td><td>Бледные, холодные, липкий пот</td><td>Свободная жидкость; спавшиеся желудочки («kissing walls»)</td><td class="vt">Временное улучшение гемодинамики</td><td class="vo">Внешнее или внутриполостное кровотечение</td></tr>
        <tr><td><span class="bdg bdg-r">Обструктивный (напряженный ПТ)</span></td><td class="vr">↑ Резко набухшие</td><td>Бледные, влажные</td><td>Отсутствие скольжения легкого; компрессия правых отделов</td><td class="vr">Эффект отсутствует (ухудшение)</td><td class="vr">Смещение трахеи и средостения, асимметрия дыхания</td></tr>
        <tr><td><span class="bdg bdg-r">Обструктивный (тампонада)</span></td><td class="vr">↑ Резко набухшие</td><td>Бледные, холодный пот</td><td>Жидкость в полости перикарда; диастолический коллапс ПЖ</td><td class="vr">Эффект отсутствует</td><td class="vr">Триада Бека; электрическая альтернация на ЭКГ</td></tr>
        <tr><td><span class="bdg bdg-v">Нейрогенный</span></td><td>↓ / Норма</td><td>Теплые, сухие, гиперемированные</td><td>Сократимость миокарда сохранена; нормальные объемы камер</td><td class="vt">Частичный / умеренный ответ</td><td>Брадикардия на фоне тяжелой гипотензии; травма позвоночника</td></tr>
        <tr><td><span class="bdg bdg-b">Кардиогенный</span></td><td class="vr">↑ Резко набухшие</td><td>Бледные, холодные, акроцианоз</td><td>Диффузный или локальный гипокинез ЛЖ; B-линии в легких</td><td class="vr">Ухудшение (нарастание отека легких)</td><td>Ушиб миокарда (BCI), аритмии, подъем тропонина</td></tr>
      </tbody>
    </table></div>
  </div>

  <!-- MTP -->
  <div class="stitle">Протокол массивной трансфузии (ПМТ) и гемостатическая реанимация</div>
  <div class="duel">
    <div class="duel-a">
      <div class="duel-la">Активация ПМТ и компоненты крови</div>
      <ul>
        <li><strong>Критерии немедленной активации:</strong> Шоковый индекс &gt;1,4; ожидаемая потребность &gt;10 доз эритроцитарной взвеси за 24 ч; шкала ABC ≥2 баллов</li>
        <li><strong>Сбалансированное соотношение:</strong> Эритроцитарная взвесь : СЗП : Тромбоконцентрат = <strong>1 : 1 : 1</strong></li>
        <li><strong>Транексамовая кислота:</strong> 1 г в/в за 10 мин в первые 3 часа от момента травмы (исследования CRASH-2 / CRASH-3); далее продленная инфузия 1 г за 8 часов</li>
        <li><strong>Препараты кальция:</strong> 1 г CaCl₂ (или 3 г глюконата кальция) на каждые 4 дозы эритроцитов (купирование цитратной гипокальциемии; цель iCa &gt;1,1 ммоль/л)</li>
        <li><strong>Фибриноген:</strong> Целевой уровень &gt;1,5–2,0 г/л; введение криопреципитата или концентрата фибриногена</li>
        <li><strong>Контролируемая гипотензия:</strong> Целевое САД 80–90 мм рт. ст. (СрАД 50–60) до хирургического гемостаза (противопоказана при сопутствующей тяжелой ЧМТ!)</li>
      </ul>
    </div>
    <div class="duel-mid"><div class="duel-mid-dot"></div><div class="duel-mid-lbl">ПМТ</div><div class="duel-mid-dot"></div></div>
    <div class="duel-b">
      <div class="duel-lb">Вязкоэластические тесты (ROTEM / TEG)</div>
      <ul>
        <li><strong>EXTEM CT (Clotting Time):</strong> Время свертывания — удлинение указывает на дефицит факторов коагуляции (показано введение СЗП или 4-ФКПК)</li>
        <li><strong>FIBTEM A5 / A10 / MCF:</strong> Прочность фибринового сгустка — снижение указывает на дефицит фибриногена (показан криопреципитат / концентрат фибриногена)</li>
        <li><strong>EXTEM A10 / A15:</strong> Ранняя амплитуда — снижение свидетельствует о дефиците тромбоцитов или фибриногена (тромбоконцентрат)</li>
        <li><strong>EXTEM ML (Maximum Lysis):</strong> Лизис сгустка &gt;15% указывает на гиперфибринолиз → повторное введение транексамовой кислоты</li>
        <li>Целенаправленная трансфузионная терапия под контролем тромбоэластометрии достоверно превосходит эмпирические схемы 1:1:1</li>
      </ul>
      <div class="box box-t" style="margin-top:10px"><strong>Терапия под контролем ROTEM:</strong> Снижает избыточный объем трансфузий, уменьшает риск трансфузионного повреждения легких (TRALI/TACO) и обеспечивает прицельную коррекцию коагулопатии.</div>
    </div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 4: CARDIAC TRAUMA ═══════════════════════════ -->
<section class="tab" id="t4">
  <div class="sh"><h2>🫀 Травма сердца</h2><p>Тампонада сердца, тупая травма миокарда, проникающие ранения камер сердца и травматический разрыв клапанов.</p></div>

  <!-- Cardiac tamponade -->
  <div class="inj-card">
    <div class="inj-head"><h3>Тампонада сердца (Cardiac Tamponade)</h3><span class="urgency urg-i">ЭКСТРЕННО — ЖИЗНЕУГРОЖАЮЩЕЕ СОСТОЯНИЕ</span></div>
    <div class="inj-body">
      <div class="inj-col"><div class="inj-col-lbl">Триада Бека (Beck's Triad)</div><ul><li><strong>Артериальная гипотензия</strong> с уменьшением пульсового давления</li><li><strong>Глухие / приглушенные тоны сердца</strong></li><li><strong>Набухание яремных вен</strong> (повышение системного венозного давления)</li><li>Полная триада выявляется лишь у 10–40% пострадавших с острой гемотампонадой!</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Ультразвуковые маркеры (eFAST)</div><ul><li>Анэхогенная полоска жидкости в перикарде (даже 50–100 мл при острой травме вызывают декомпенсацию)</li><li><strong>Диастолический коллапс свободного края ПЖ</strong> (высокочувствительный признак)</li><li>Систолический коллапс правого предсердия (ПП)</li><li>Плетора нижней полой вены (&gt;2,1 см с коллабированием &lt;50% на вдохе)</li><li>Респираторная вариабельность трансмитрального потока &gt;25%</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">ЭКГ-признаки</div><ul><li>Синусовая тахикардия (компенсаторная)</li><li><strong>Электрическая альтернация (Electrical Alternans)</strong> — колебание амплитуды зубца QRS от удара к удару (патогномоничный признак «плавающего сердца»)</li><li>Низкий вольтаж комплексов QRS во всех отведениях</li><li>Элевация сегмента ST или депрессия сегмента PR</li></ul></div>
      <div class="inj-col"><div class="inj-col-lbl">Тактика лечения</div><ul><li><strong>Перикардиоцентез:</strong> Подмечевидный доступ под контролем УЗИ; аспирация даже 30–50 мл крови приводит к драматическому восстановлению гемодинамики</li><li><strong>Реанимационная торакотомия:</strong> Показана при остановке кровообращения или СЛР &lt;5 минут</li><li><strong>Экстренная срединная стернотомия:</strong> Метод выбора в условиях операционной при стабильной/субкомпенсированной гемодинамике</li></ul></div>
    </div>
  </div>

  <!-- Blunt cardiac injury -->
  <div class="stitle">Тупая травма миокарда (ушиб сердца / BCI)</div>
  <div class="card card-o">
    <h3>🏎️ Спектр тупой травмы сердца (Blunt Cardiac Injury)</h3>
    <div class="tw"><table>
      <thead><tr><th class="o">Нозологическая форма</th><th>ЭКГ</th><th>Кардиоспецифические тропонины</th><th>ЭхоКГ</th><th class="t">Клиническая тактика</th></tr></thead>
      <tbody>
        <tr><td><strong>Сотрясение сердца (Commotio Cordis)</strong></td><td>Транзиторные аритмии (ФЖ / ЖТ)</td><td>В пределах нормы</td><td>Патологии не выявляется</td><td class="vt">Немедленная дефибрилляция; кардиомониторинг 24 ч</td></tr>
        <tr><td><strong>Ушиб миокарда (Myocardial Contusion)</strong></td><td>Элевация/депрессия ST, экстрасистолия, блокада ПНПГ</td><td class="vo">Повышен (&gt;0,1 нг/мл)</td><td>Локальные нарушения сократимости (гипокинез); снижение ФВ ЛЖ</td><td class="vt">Мониторинг в ОРИТ 24–48 ч; антиаритмическая терапия; строгий запрет на антикоагулянты</td></tr>
        <tr><td><strong>Травматический разрыв миокарда</strong></td><td>Электромеханическая диссоциация (ЭМД / PEA)</td><td class="vr">Резко повышен</td><td>Массивный гемоперикард; тампонада; дефект стенки</td><td class="vr">Экстренная операционная; торакотомия/стернотомия; шов миокарда на ИК или off-pump</td></tr>
        <tr><td><strong>Травма клапанного аппарата</strong></td><td>Неспецифические изменения</td><td>Вариабельно</td><td>Острая регургитация (аортальная/митральная/трикуспидальная); отрыв створок/хорд</td><td class="vt">Инотропная поддержка, вазодилататоры; срочная/отсроченная пластика или протезирование клапана</td></tr>
        <tr><td><strong>Диссекция/тромбоз коронарной артерии</strong></td><td>Картина ОКС с элевацией ST (STEMI)</td><td class="vr">Резко повышен (динамика ОКС)</td><td>Нарушение локальной сократимости (чаще бассейн ПМЖВ)</td><td class="vr">Экстренная коронароангиография: ЧКВ со стентированием или экстренное АКШ</td></tr>
      </tbody>
    </table></div>
    <div class="box box-o"><strong>Протокол скрининга:</strong> Регистрация ЭКГ в 12 отведениях при поступлении всем пациентам с тяжелой тупой травмой груди. При патологической ЭКГ <em>или</em> повышении уровня тропонина I/T &gt;0,1 нг/мл → госпитализация в кардиореанимацию с непрерывным мониторингом ритма на 24 ч. При нормальной ЭКГ и нормальном тропонине через 6 часов тяжелое повреждение миокарда исключено.</div>
  </div>

  <!-- Penetrating cardiac trauma -->
  <div class="stitle">Проникающие ранения сердца</div>
  <div class="card card-r">
    <h3>🔫 Топографическая анатомия и частота повреждений камер сердца</h3>
    <div class="g2">
      <div>
        <p style="color:var(--ora-l);font-weight:700;margin-bottom:6px">Частота ранений камер сердца</p>
        <ul>
          <li><strong>Правый желудочек (40–45%):</strong> Наиболее переднее анатомическое положение — частая мишень при колотых ранениях; чаще манифестирует тампонадой; наилучший прогноз при своевременном гемостазе</li>
          <li><strong>Левый желудочек (35%):</strong> Чаще при огнестрельных ранениях; толстая стенка миокарда может временно сдерживать кровотечение; высокий риск массивной кровопотери</li>
          <li><strong>Правое предсердие (10%):</strong> Камера низкого давления; тонкая стенка; обильное непрерывное венозное кровотечение</li>
          <li><strong>Левое предсердие (5%):</strong> Задняя локализация; крайне трудный хирургический доступ; высокая летальность на месте травмы</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--red-l);font-weight:700;margin-bottom:6px">Хирургическая тактика по статусу гемодинамики</p>
        <ul>
          <li><strong>Остановка сердца / СЛР &lt;5 мин:</strong> Экстренная реанимационная торакотомия (ERT) на реанимационном столе</li>
          <li><strong>Гемодинамическая нестабильность:</strong> Экстренная транспортировка в операционную — продольная срединная стернотомия</li>
          <li><strong>Стабильная гемодинамика + положительный eFAST:</strong> Срочная подача в операционную; стернотомия (диагностическое подмечевидное окно при сомнениях)</li>
          <li><strong>Ранение венечной артерии:</strong> Перевязка допустима для дистальной трети; при повреждении проксимального русла ПМЖВ или ОВ показано экстренное АКШ</li>
        </ul>
      </div>
    </div>
    <div class="box box-r" style="margin-top:8px"><strong>Прегоспитальные тайминги:</strong> При проникающей травме сердца проведение СЛР &lt;15 минут сохраняет шансы на выживание при выполнении реанимационной торакотомии. При тупой травме с остановкой сердца предел эффективности реанимации составляет &lt;5 минут. При превышении данных сроков проведение торакотомии бесперспективно.</div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 5: AORTIC & VESSELS ═══════════════════════════ -->
<section class="tab" id="t5">
  <div class="sh"><h2>🩻 Травма аорты и магистральных сосудов</h2><p>Классификация травматического разрыва аорты, выбор между TEVAR и открытой операцией, травма ветвей дуги аорты и полых вен.</p></div>

  <div class="stitle">Травматическое повреждение аорты (Traumatic Aortic Injury - TAI)</div>
  <div class="card card-r">
    <h3>📊 Шкала градации повреждений аорты (AIS / STS / SVS)</h3>
    <div class="tw"><table>
      <thead><tr><th class="r">Степень (Grade)</th><th>Морфология повреждения</th><th>КТ-ангиографические признаки</th><th class="t">Клиническая тактика</th></tr></thead>
      <tbody>
        <tr><td><span class="bdg bdg-gr">I степень</span></td><td><strong>Надрыв интимы (Intimal tear)</strong></td><td>Дефект/неровность контура интимы; отсутствие деформации наружного контура аорты</td><td class="vt">Консервативная терапия (ЧСС &lt;60 уд/мин, САД &lt;100–120 мм рт. ст. бета-блокаторами) · контрольная КТА</td></tr>
        <tr><td><span class="bdg bdg-g">II степень</span></td><td><strong>Интрамуральная гематома</strong></td><td>Циркулярное утолщение стенки аорты без изменения наружного диаметра</td><td class="vt">Антиимпульсная медикаментозная терапия; эндоваскулярный TEVAR при нарастании гематомы</td></tr>
        <tr><td><span class="bdg bdg-o">III степень</span></td><td><strong>Псевдоаневризма (Pseudoaneurysm)</strong></td><td>Выбухание наружного контура аорты; прикрытый разрыв стенки</td><td class="vo">Срочный эндоваскулярный TEVAR (при анатомическом соответствии) или открытая резекция</td></tr>
        <tr><td><span class="bdg bdg-r">IV степень</span></td><td><strong>Свободный разрыв / перерыв аорты</strong></td><td>Экстравазация контраста в средостение / плевральную полость; гемоторакс</td><td class="vr">Экстренный TEVAR или экстренная открытая реконструкция по жизненным показаниям</td></tr>
      </tbody>
    </table></div>
    <div class="box box-o"><strong>Анатомическая зона уязвимости:</strong> До 90% тупых травм грудной аорты происходят в области <strong>перешейка аорты (isthmus)</strong> — в зоне прикрепления артериальной связки (ligamentum arteriosum), где мобильная дуга аорты переходит в фиксированную нисходящую грудную аорту при воздействии сил резкого торможения (децелерации).</div>
  </div>

  <!-- TEVAR vs open -->
  <div class="stitle">Эндоваскулярный TEVAR против открытой реконструкции</div>
  <div class="duel">
    <div class="duel-a">
      <div class="duel-la">Эндоваскулярное протезирование TEVAR (Метод выбора)</div>
      <ul>
        <li><strong>Преимущества:</strong> Отсутствие торакотомии и однолегочной вентиляции; резкое снижение риска спинальной ишемии (параплегии); минимальная интраоперационная кровопотеря; оптимально при тяжелой сочетанной травме</li>
        <li><strong>Зона проксимальной посадки:</strong> Длина интактной шейки ≥2 см до левой подключичной артерии (LSA)</li>
        <li><strong>Перекрытие Зоны 2:</strong> При необходимости закрытия устья LSA требуется предварительная или синхронная реваскуляризация (сонно-подключичное шунтирование при доминантной левой позвоночной артерии или функционирующем шунте LIMA-ПМЖВ)</li>
        <li><strong>Ограничения:</strong> Малый диаметр аорты у молодых лиц (&lt;18–20 мм); выраженная извитость подвздошных сосудов; риск позднего эндолика или надрыва стенки аорты</li>
      </ul>
      <div class="box box-r" style="margin-top:10px"><strong>Тайминг вмешательства:</strong> Отсроченное вмешательство (через 24–72 ч) признано безопасным при стабильной гемодинамике и адекватном контроле давления; позволяет стабилизировать контузию легких и ЧМТ.</div>
    </div>
    <div class="duel-mid"><div class="duel-mid-dot"></div><div class="duel-mid-lbl">АОРТА</div><div class="duel-mid-dot"></div></div>
    <div class="duel-b">
      <div class="duel-lb">Открытая хирургическая операция (По строгим показаниям)</div>
      <ul>
        <li>Неподходящая анатомия для эндоваскулярных графтов (аорта малого калибра, аномалии дуги)</li>
        <li>Сопутствующее повреждение восходящей аорты или сердца, требующее стернотомии и ИК</li>
        <li>Хирургический доступ: левосторонняя заднебоковая торакотомия в 4-м межреберье</li>
        <li>Левожелудочковый обход (Left Heart Bypass - LHB) или искусственное кровообращение (ИК) для перфузии органов брюшной полости и спинного мозга</li>
        <li>Техника зажима и шва (clamp-and-sew) допустима лишь при времени пережатия &lt;30 минут</li>
        <li>Спинальный мониторинг (MEP/SSEP); дренирование спинномозговой жидкости (ликвора) для снижения риска параплегии</li>
      </ul>
      <div class="box box-o" style="margin-top:10px"><strong>Защита спинного мозга:</strong> Дренирование СМЖ (ликворное давление &lt;10 мм рт. ст.); поддержание СрАД &gt;90 мм рт. ст.; умеренная системная гипотермия; минимизация длительности окклюзии аорты.</div>
    </div>
  </div>

  <!-- Great vessels -->
  <div class="stitle">Повреждения магистральных сосудов средостения</div>
  <div class="g2">
    <div class="card card-r">
      <h3>🫀 Верхняя полая и плечеголовные вены</h3>
      <ul>
        <li>Чаще при проникающих ранениях; сопровождается массивной гематомой средостения</li>
        <li><strong>Ранение ВПВ:</strong> Картина острой тампонады, цианоз и отек лица и шеи, резкое повышение венозного давления</li>
        <li>Оперативный доступ: продольная срединная стернотомия ± правосторонняя переднебоковая торакотомия</li>
        <li>Хирургическая тактика: боковой шов, заплата из аутовены / ксеноперикарда; протезирование ПТФЭ-протезом с кольцами</li>
        <li>Временный эндоваскулярный баллонный гемостаз при массивном венозном кровотечении</li>
      </ul>
    </div>
    <div class="card card-o">
      <h3>🫁 Легочные артерии и легочные вены</h3>
      <ul>
        <li>Преимущественно проникающие ранения; молниеносное фатальное кровотечение</li>
        <li><strong>Маневр перекручивания корня легкого (Hilar Twist по Mattox):</strong> Ротация легкого на 180° вокруг своей оси одномоментно пережимает ствол легочной артерии и обе легочные вены</li>
        <li>Экстренная пневмонэктомия: мера отчаяния при разрушении корня легкого; сопровождается высокой летальностью (&gt;50–70%)</li>
        <li>Ранение легочных вен: массивный гемоторакс со сбросом артериальной крови по плевральному дренажу</li>
        <li>Органосохраняющие резекции (атипичная резекция, трактотомия) строго предпочтительнее пульмонэктомии</li>
      </ul>
    </div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 6: IMAGING & eFAST ═══════════════════════════ -->
<section class="tab" id="t6">
  <div class="sh"><h2>🔬 Лучевая диагностика и протокол eFAST</h2><p>Расширенное ультразвуковое исследование при травме (eFAST), обзорная рентгенография ОГК, КТ-ангиография и чреспищеводная ЭхоКГ.</p></div>

  <div class="stitle">Протокол eFAST — 6 ультразвуковых окон</div>
  <div class="card card-b">
    <h3>🔊 6 стандартных проекций протокола eFAST</h3>
    <div class="g3">
      <div class="box box-b" style="margin:0">
        <div style="color:var(--blue);font-family:var(--mono);font-size:10px;font-weight:700;margin-bottom:6px">ТОЧКА 1 · Правый верхний квадрант (RUQ)</div>
        <ul style="padding-left:14px;list-style:disc">
          <li>Карман Морисона (гепаторенальный синус)</li>
          <li>Анэхогенная полоска = гемоперитонеум</li>
          <li>Наиболее чувствительное брюшное окно</li>
        </ul>
      </div>
      <div class="box box-b" style="margin:0">
        <div style="color:var(--blue);font-family:var(--mono);font-size:10px;font-weight:700;margin-bottom:6px">ТОЧКА 2 · Левый верхний квадрант (LUQ)</div>
        <ul style="padding-left:14px;list-style:disc">
          <li>Спленоренальный карман Коллера</li>
          <li>Левый плевральный синус (над диафрагмой)</li>
          <li>Жидкость = гемоторакс или гемоперитонеум</li>
        </ul>
      </div>
      <div class="box box-b" style="margin:0">
        <div style="color:var(--blue);font-family:var(--mono);font-size:10px;font-weight:700;margin-bottom:6px">ТОЧКА 3 · Тазовое окно (Suprapubic)</div>
        <ul style="padding-left:14px;list-style:disc">
          <li>Дугласово пространство (ректовезикальное)</li>
          <li>Наиболее низкая точка брюшной полости</li>
          <li>Оценка жидкости позади мочевого пузыря</li>
        </ul>
      </div>
      <div class="box box-r" style="margin:0">
        <div style="color:var(--red-l);font-family:var(--mono);font-size:10px;font-weight:700;margin-bottom:6px">ТОЧКА 4 · Перикард (Subxiphoid)</div>
        <ul style="padding-left:14px;list-style:disc">
          <li>Подмечевидный доступ к сердцу</li>
          <li>Анэхогенная полоска вокруг миокарда</li>
          <li>Диастолический коллапс ПЖ = тампонада</li>
        </ul>
      </div>
      <div class="box box-o" style="margin:0">
        <div style="color:var(--ora-l);font-family:var(--mono);font-size:10px;font-weight:700;margin-bottom:6px">ТОЧКА 5 · Правая плевра (2-е м/р MCL)</div>
        <ul style="padding-left:14px;list-style:disc">
          <li><strong>Скольжение плевры:</strong> норма исключает ПТ</li>
          <li><strong>Отсутствие скольжения:</strong> пневмоторакс</li>
          <li><strong>Симптом штрихкода</strong> (M-режим)</li>
          <li><strong>Точка легкого (Lung point):</strong> верификация ПТ</li>
        </ul>
      </div>
      <div class="box box-o" style="margin:0">
        <div style="color:var(--ora-l);font-family:var(--mono);font-size:10px;font-weight:700;margin-bottom:6px">ТОЧКА 6 · Левая плевра (2-е м/р MCL)</div>
        <ul style="padding-left:14px;list-style:disc">
          <li>Симметричная оценка левой плевральной полости</li>
          <li>B-линии: признак ушиба легкого или отека</li>
          <li>PLAPS (дорсолатеральная зона) = гемоторакс</li>
        </ul>
      </div>
    </div>
    <div class="box box-t" style="margin-top:12px"><strong>Диагностическая точность eFAST:</strong> Чувствительность / специфичность для выявления гемоперитонеума: 78–96% / 95–100%. Для гемоторакса: 92% / 99,7%. Для пневмоторакса: 86–98% / 97–100% (eFAST достоверно превосходит обзорную рентгенографию ОГК в положении лежа). Для гемоперикарда: 96–100% / 97–100%.</div>
  </div>

  <!-- CXR -->
  <div class="stitle">Обзорная рентгенография ОГК — системный анализ при травме</div>
  <div class="card card-o">
    <h3>📋 Рентгенологические симптомы торакальной травмы</h3>
    <div class="tw"><table>
      <thead><tr><th class="o">Рентгенологический признак</th><th>Вероятный диагноз</th><th>Первоочередное действие</th></tr></thead>
      <tbody>
        <tr><td><strong>Расширение тени средостения (&gt;8 см)</strong></td><td class="vr">Травматический разрыв аорты; гематома средостения</td><td class="vt">КТ-ангиография аорты (КТА ОГК) при стабильности</td></tr>
        <tr><td><strong>Тотальное гомогенное затемнение гемиторакса</strong></td><td class="vr">Массивный гемоторакс</td><td class="vo">Дренирование толстой трубкой 32–36 Fr; заказ крови</td></tr>
        <tr><td><strong>Просветление и отсутствие легочного рисунка</strong></td><td class="vo">Пневмоторакс</td><td class="vo">Дренирование плевральной полости; eFAST для исключения напряженного ПТ</td></tr>
        <tr><td><strong>Множественные переломы ребер (≥3 ребер)</strong></td><td class="vo">Угроза флотации; сопутствующий ушиб легкого</td><td class="vt">КТ ОГК; адекватное обезболивание; спирометрия</td></tr>
        <tr><td><strong>Левостороннее затемнение + газовый пузырь желудка в груди</strong></td><td class="vo">Травматический разрыв диафрагмы слева</td><td class="vt">КТ ОГК и ОБП; зонд в желудок (петля в грудной клетке патогномонична)</td></tr>
        <tr><td><strong>Массивная подкожная эмфизема</strong></td><td>Разрыв трахеи / бронха; открытый пневмоторакс</td><td class="vt">Экстренная фибробронхоскопия при сбросе воздуха</td></tr>
        <tr><td><strong>Пневмомедиастинум (газ в средостении)</strong></td><td>Разрыв пищевода; повреждение трахеи/бронха</td><td class="vt">Эзофагоскопия / КТ с водорастворимым контрастом; бронхоскопия</td></tr>
      </tbody>
    </table></div>
  </div>

  <!-- CT & TEE -->
  <div class="stitle">КТ и чреспищеводная ЭхоКГ (ЧП-ЭхоКГ / TEE)</div>
  <div class="duel">
    <div class="duel-a">
      <div class="duel-la">КТ всего тела (Pan-Scan) — Протокол</div>
      <ul>
        <li><strong>Главное правило:</strong> КТ выполняется <strong>только гемодинамически стабильным</strong> пациентам (нестабильный пациент направляется в операционную!)</li>
        <li><strong>Протокол Pan-scan (голова + ШОП + ОГК + ОБП + таз):</strong> Стандарт обследования при тяжелой высокоэнергетической травме</li>
        <li><strong>КТ-аортография:</strong> Показана при расширении средостения, высокоскоростной децелерации, переломах 1–2 ребер, грудины</li>
        <li>Отсроченная венозная фаза необходима для исключения травмы паренхиматозных органов и брыжейки</li>
        <li>КТ-признак скопления жидкости в перикарде &gt;50 мл у травмированного расценивается как гемоперикард до доказательства обратного</li>
      </ul>
    </div>
    <div class="duel-mid"><div class="duel-mid-dot"></div><div class="duel-mid-lbl">ЛУЧИ</div><div class="duel-mid-dot"></div></div>
    <div class="duel-b">
      <div class="duel-lb">ЧП-ЭхоКГ (TEE) в кардиоторакальной травматологии</div>
      <ul>
        <li><strong>Интраоперационный стандарт:</strong> Непрерывная оценка сократимости миокарда и преднагрузки во время операции</li>
        <li><strong>Верификация травмы аорты:</strong> Выявление лоскута интимы, ложного просвета, разрыва — превосходит трансторакальную ЭхоКГ у пациентов на ИВЛ</li>
        <li><strong>Острая патология клапанов:</strong> Острая митральная недостаточность (отрыв папиллярной мышцы), аортальная регургитация при надрыве комиссуры</li>
        <li><strong>Мониторинг при эндоваскулярном TEVAR:</strong> Точная посадка графта в режиме реального времени</li>
        <li><strong>Неясный шок в ОРИТ:</strong> ЧП-ЭхоКГ позволяет дифференцировать ушиб ПЖ, гиповолемию и скрытую тампонаду</li>
      </ul>
      <div class="box box-t" style="margin-top:10px"><strong>ЧП-ЭхоКГ незаменима в кардиохирургической травме:</strong> В условиях операционной и ОРИТ ЧП-ЭхоКГ меняет лечебную тактику более чем у 30% пострадавших с торакальной травмой.</div>
    </div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 7: SURGERY & RT ═══════════════════════════ -->
<section class="tab" id="t7">
  <div class="sh"><h2>🏥 Хирургия, реанимационная торакотомия и Damage Control</h2><p>Показания и техника реанимационной торакотомии (ERT), дренирование плевральной полости, принципы Damage Control и ЭКМО при тяжелой травме.</p></div>

  <!-- Resuscitative thoracotomy -->
  <div class="stitle">Экстренная реанимационная торакотомия (Resuscitative Thoracotomy - ERT)</div>
  <div class="card card-r">
    <h3>🔴 Реанимационная торакотомия — показания и выживаемость</h3>
    <div class="g2">
      <div>
        <p style="color:var(--red-l);font-weight:700;margin-bottom:6px">Показания (рекомендации EAST / WTA)</p>
        <ul>
          <li><strong>Проникающая травма груди / сердца:</strong> СЛР &lt;15 минут ИЛИ наличие признаков жизни (реакция зрачков, дыхательные движения, электрическая активность миокарда)</li>
          <li><strong>Проникающая травма внегрудной локализации:</strong> СЛР &lt;5 минут</li>
          <li><strong>Тупая травма груди:</strong> СЛР &lt;5 минут при наличии потенциально устранимой причины (тампонада перикарда, напряженный ПТ)</li>
          <li>Остановка кровообращения непосредственно в присутствии медицинской бригады в шоковом зале</li>
        </ul>
        <div class="box box-r" style="margin-top:8px"><strong>Статистика выживаемости:</strong> Проникающие ранения сердца 19–35% · Проникающие внесердечные ранения груди 15% · Тупая травма с остановкой сердца 1,4%. Проводить вмешательство строго по протоколу при наличии курабельной патологии.</div>
      </div>
      <div>
        <p style="color:var(--ora-l);font-weight:700;margin-bottom:6px">Пошаговая техника — левосторонняя переднебоковая торакотомия</p>
        <ol class="steps" style="margin-top:0">
          <li>Разрез в 4-м или 5-м межреберье слева от грудины до средней подмышечной линии; послойное рассечение всех слоев</li>
          <li>Введение реберного расширителя Финочкетто (Finochietto); максимальное разведение ребер</li>
          <li>Вскрытие перикарда продольным или Т-образным разрезом <strong>строго кпереди от левого диафрагмального нерва</strong></li>
          <li>Быстрая эвакуация крови и сгустков из полости перикарда; выведение сердца в рану</li>
          <li>Временный гемостаз раны сердца: пальцевое прижатие → баллонный катетер Фолея → П-образные швы Prolene 2-0 на тефлоновых прокладках</li>
          <li>Прямой массаж сердца: бивентрикулярная компрессия двумя ладонями с частотой 100/мин</li>
          <li>Окклюзия нисходящей грудной аорты сосудистым зажимом кпереди от позвоночника (перераспределение кровотока к головному мозгу и миокарду)</li>
          <li>Прямая дефибрилляция ложками на обнаженном миокарде: 20 Дж (бифазный разряд)</li>
        </ol>
      </div>
    </div>
  </div>

  <!-- Chest tube -->
  <div class="stitle">Дренирование плевральной полости — техника и ведение дренажа</div>
  <div class="duel">
    <div class="duel-a">
      <div class="duel-la">Техника дренирования по Бюлау</div>
      <ol class="steps">
        <li>Укладка: на спине с приподнятым головным концом на 30°; рука на стороне манипуляции отведена за голову</li>
        <li>Анатомический ориентир: 5-е межреберье по передней подмышечной линии (в границах «безопасного треугольника»)</li>
        <li>Местная анестезия 1% лидокаином послойно, включая надкостницу подлежащего ребра и плевру</li>
        <li>Разрез кожи 2–3 см параллельно ребру; тупая диссекция корнцангом <strong>по верхнему краю нижележащего ребра</strong> (защита сосудисто-нервного пучка)</li>
        <li>Пальцевая ревизия (finger sweep): подтверждение входа в плевральную полость и исключение плевральных спаек / диафрагмы</li>
        <li>Введение трубки (28–32 Fr при гемотораксе; 24–28 Fr при пневмотораксе); направление кзади и кверху</li>
        <li>Фиксация швом к коже; подключение к системе с подводным замком по Бюлау; рентген-контроль</li>
      </ol>
    </div>
    <div class="duel-mid"><div class="duel-mid-dot"></div><div class="duel-mid-lbl">ДРЕНАЖ</div><div class="duel-mid-dot"></div></div>
    <div class="duel-b">
      <div class="duel-lb">Ошибки, осложнения и удаление</div>
      <ul>
        <li><strong>Персистирующий массивный сброс воздуха:</strong> Подозрение на разрыв трахеобронхиального дерева; экстренная бронхоскопия; установка двухпросветной трубки и ВАТС/торакотомия</li>
        <li><strong>Отсутствие отделяемого при затемнении на снимке:</strong> Мальпозиция дренажа (в паренхиме легкого, подкожно или поддиафрагмально); коррекция положения</li>
        <li><strong>Свернувшийся гемоторакс:</strong> Внутриплевральное введение фибринолитиков (t-PA/альтеплаза) или ранняя санационная ВАТС в первые 3–7 суток</li>
        <li><strong>Эмпиема плевры:</strong> Антибиотикотерапия, своевременная санация и декортикация легкого</li>
      </ul>
      <div class="box box-o" style="margin-top:10px"><strong>Критерии безопасного удаления дренажа:</strong> Суточное отделяемое &lt;150–200 мл, полное отсутствие сброса воздуха при кашле и глубоком дыхании, полное расправление легочной ткани по данным контрольной рентгенографии ОГК. Удаление на высоте вдоха или при пробе Вальсальвы.</div>
    </div>
  </div>

  <!-- Damage control -->
  <div class="stitle">Концепция Damage Control в торакальной хирургии и ЭКМО</div>
  <div class="g2">
    <div class="card card-v">
      <h3>🔧 Принципы торакального Damage Control</h3>
      <ul>
        <li><strong>Сокращенная операция:</strong> Только остановка кровотечения и устранение контаминации; отказ от длительных реконструкций при ацидозе и коагулопатии</li>
        <li><strong>Тампонада сердца и плевры:</strong> Перикардиальные и плевральные тампоны с временным закрытием груди при диффузной коагулопатической кровоточивости; реторакотомия через 24–48 ч</li>
        <li><strong>Легочная трактотомия (Pulmonary Tractotomy):</strong> Рассечение паренхимы легкого линейным сшивающим аппаратом вдоль раневого канала → прямой гемостаз и аэростаз без необходимости анатомической лобэктомии</li>
        <li><strong>Пневмонэктомия как мера отчаяния:</strong> Только при фатальном размозжении корня легкого; летальность &gt;50–70%</li>
        <li><strong>Временные сосудистые шунты (TIVS):</strong> Для сохранения перфузии при ранениях магистральных артерий до стабилизации гемостаза в ОРИТ</li>
        <li><strong>Ведение открытой грудной клетки:</strong> Наложение повязки Bogota bag или вакуум-ассистированной системы (VAC)</li>
      </ul>
    </div>
    <div class="card card-t">
      <h3>💉 Экстракорпоральная мембранная оксигенация (ЭКМО)</h3>
      <ul>
        <li><strong>ВА-ЭКМО (Вено-артериальная):</strong> Рефрактерный кардиогенный шок вследствие тяжелого ушиба миокарда; мост к восстановлению или трансплантации</li>
        <li><strong>ВВ-ЭКМО (Вено-венозная):</strong> Тяжелый посттравматический ОРДС или массивный ушиб легких, рефрактерный к протективной ИВЛ и прон-позиции</li>
        <li><strong>ECPR (Экстракорпоральная СЛР):</strong> ЭКМО-ассистированная реанимация при остановке сердца — строго при отсутствии неконтролируемого фатального кровотечения</li>
        <li><strong>Согревание при тяжелой гипотермии:</strong> Быстрое контролируемое согревание аппаратом ЭКМО при гипотермической остановке кровообращения (&lt;30°C)</li>
      </ul>
      <div class="box box-t"><strong>Противопоказания к ЭКМО:</strong> Неконтролируемое хирургическое кровотечение; тяжелое необратимое повреждение ЦНС; полиорганная недостаточность на поздних стадиях.</div>
    </div>
  </div>

  <!-- Post-op ICU -->
  <div class="stitle">Послеоперационная интенсивная терапия в кардиореанимации (ОРИТ)</div>
  <div class="g3">
    <div class="card card-o"><h3>📊 Гемодинамический мониторинг</h3><ul><li>Инвазивное АД (лучевая или бедренная артерия); ЦВД; мониторинг сердечного выброса (PiCCO или катетер Свана-Ганца)</li><li>Целевое СрАД 65–75 мм рт. ст.; контроль системного сосудистого сопротивления (SVRI)</li><li>Ежедневная ЭхоКГ для исключения отсроченной тампонады и оценки функции правого желудочка</li></ul></div>
    <div class="card card-b"><h3>💨 Протективная вентиляция легких</h3><ul><li>Концепция lung-protective: ДО (Vt) 6 мл/кг должной массы тела (PBW); PEEP 5–10 см вод. ст.; давление плато (Pplat) &lt;30 см вод. ст.</li><li>При тяжелом ушибе легких: поддержание Driving Pressure &lt;14–15; прон-позиция при PaO₂/FiO₂ &lt;150</li><li>После пульмонэктомии: ультрарестриктивная ИВЛ единственного легкого во избежание баротравмы и отека</li></ul></div>
    <div class="card card-r"><h3>🩸 Контроль гемостаза и трансфузия</h3><ul><li>Таргетная терапия под контролем ROTEM; поддержание Hb &gt;80–90 г/л; фибриноген &gt;1,5–2,0 г/л; тромбоциты &gt;50–100×10⁹/л</li><li>Показание к реторакотомии: сброс по дренажам &gt;200 мл/ч в течение 2 часов подряд</li><li>Нейтрализация гепарина протамина сульфатом после TEVAR только при угрожающем кровотечении</li></ul></div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 8: CALCULATORS ═══════════════════════════ -->
<section class="tab" id="t8">
  <div class="sh"><h2>🧮 Клинические калькуляторы</h2><p>Интерактивные расчетные шкалы: шоковый индекс, шкала тяжести травмы RTS, шкала ABC для прогноза массивной трансфузии и трекер гемоторакса.</p></div>

  <!-- Shock Index -->
  <div class="calc-wrap">
    <div class="calc-title">⚡ Калькулятор шокового индекса (Shock Index - SI)</div>
    <div class="calc-grid">
      <div class="calc-field"><label>Частота сердечных сокращений (уд/мин)</label><input type="number" id="si-hr" placeholder="например, 110" min="20" max="250"></div>
      <div class="calc-field"><label>Систолическое АД (мм рт. ст.)</label><input type="number" id="si-sbp" placeholder="например, 90" min="20" max="250"></div>
    </div>
    <button class="calc-btn" onclick="calcSI()">Рассчитать индекс</button>
    <div class="calc-result" id="si-result">
      <div class="calc-result-title">Шоковый индекс (ШИ = ЧСС / САД)</div>
      <div class="calc-result-val" id="si-val"></div>
      <div class="calc-result-interp" id="si-interp"></div>
    </div>
  </div>

  <!-- Revised Trauma Score -->
  <div class="calc-wrap">
    <div class="calc-title">📊 Пересмотренная шкала тяжести травмы (Revised Trauma Score - RTS)</div>
    <div class="calc-grid">
      <div class="calc-field">
        <label>Шкала комы Глазго (ШКГ / GCS)</label>
        <select id="rts-gcs">
          <option value="4">13–15 баллов</option>
          <option value="3">9–12 баллов</option>
          <option value="2">6–8 баллов</option>
          <option value="1">4–5 баллов</option>
          <option value="0">3 балла</option>
        </select>
      </div>
      <div class="calc-field">
        <label>Систолическое АД</label>
        <select id="rts-sbp">
          <option value="4">&gt;89 мм рт. ст.</option>
          <option value="3">76–89 мм рт. ст.</option>
          <option value="2">50–75 мм рт. ст.</option>
          <option value="1">1–49 мм рт. ст.</option>
          <option value="0">0 (не определяется)</option>
        </select>
      </div>
      <div class="calc-field">
        <label>Частота дыхательных движений (ЧДД)</label>
        <select id="rts-rr">
          <option value="4">10–29 /мин</option>
          <option value="3">&gt;29 /мин</option>
          <option value="2">6–9 /мин</option>
          <option value="1">1–5 /мин</option>
          <option value="0">0 (апноэ)</option>
        </select>
      </div>
    </div>
    <button class="calc-btn" onclick="calcRTS()">Рассчитать балл RTS</button>
    <div class="calc-result" id="rts-result">
      <div class="calc-result-title">Балл RTS и вероятность выживания</div>
      <div class="calc-result-val" id="rts-val"></div>
      <div class="calc-result-interp" id="rts-interp"></div>
    </div>
  </div>

  <!-- ABC Score -->
  <div class="calc-wrap">
    <div class="calc-title">🩸 Шкала ABC — Прогноз потребности в массивной трансфузии</div>
    <div class="calc-grid">
      <div class="calc-field">
        <label>Проникающий механизм травмы</label>
        <select id="abc-pen"><option value="1">Да</option><option value="0">Нет</option></select>
      </div>
      <div class="calc-field">
        <label>Систолическое АД ≤ 90 мм рт. ст. при поступлении</label>
        <select id="abc-sbp"><option value="1">Да</option><option value="0">Нет</option></select>
      </div>
      <div class="calc-field">
        <label>ЧСС ≥ 120 уд/мин при поступлении</label>
        <select id="abc-hr"><option value="1">Да</option><option value="0">Нет</option></select>
      </div>
      <div class="calc-field">
        <label>Положительный результат FAST (свободная жидкость)</label>
        <select id="abc-fast"><option value="1">Да</option><option value="0">Нет</option></select>
      </div>
    </div>
    <button class="calc-btn" onclick="calcABC()">Рассчитать балл ABC</button>
    <div class="calc-result" id="abc-result">
      <div class="calc-result-title">Результат шкалы ABC (Assessment of Blood Consumption)</div>
      <div class="calc-result-val" id="abc-val"></div>
      <div class="calc-result-interp" id="abc-interp"></div>
    </div>
  </div>

  <!-- Haemothorax tracker -->
  <div class="calc-wrap">
    <div class="calc-title">🫁 Массивный гемоторакс — Трекер хирургических показаний</div>
    <div class="calc-grid">
      <div class="calc-field"><label>Исходный объем отделяемого по дренажу (мл)</label><input type="number" id="hx-init" placeholder="например, 800" min="0"></div>
      <div class="calc-field"><label>Темп кровопотери за последний час (мл/ч)</label><input type="number" id="hx-rate" placeholder="например, 180" min="0"></div>
      <div class="calc-field"><label>Часов с момента установки дренажа (ч)</label><input type="number" id="hx-time" placeholder="например, 2" min="0" max="24"></div>
    </div>
    <button class="calc-btn" onclick="calcHX()">Оценить показания к операции</button>
    <div class="calc-result" id="hx-result">
      <div class="calc-result-title">Решение о хирургической тактике</div>
      <div class="calc-result-val" id="hx-val"></div>
      <div class="calc-result-interp" id="hx-interp"></div>
    </div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 9: DECISION TOOLS ═══════════════════════════ -->
<section class="tab" id="t9">
  <div class="sh"><h2>🤖 Клинические алгоритмы решений</h2><p>Интерактивные помощники принятия решений: алгоритм при проникающем ранении сердца и сортировка торакальной травмы.</p></div>

  <!-- Penetrating cardiac trauma assistant -->
  <div class="da-wrap">
    <div class="da-title">🫀 Проникающее ранение сердца — Алгоритм тактики</div>
    <div class="da-row">
      <label>Механизм повреждения</label>
      <div class="da-opts">
        <div class="da-opt" onclick="sel(this,'pct-mech','stab')">Колото-резаное ранение</div>
        <div class="da-opt" onclick="sel(this,'pct-mech','gsw')">Огнестрельное ранение</div>
        <div class="da-opt" onclick="sel(this,'pct-mech','blast')">Минно-взрывное / осколочное</div>
      </div>
    </div>
    <div class="da-row">
      <label>Гемодинамический статус</label>
      <div class="da-opts">
        <div class="da-opt" onclick="sel(this,'pct-hd','stable')">Стабилен (САД &gt;90 мм рт. ст.)</div>
        <div class="da-opt" onclick="sel(this,'pct-hd','unstable')">Нестабилен (САД 60–90 мм рт. ст.)</div>
        <div class="da-opt" onclick="sel(this,'pct-hd','arrest')">Остановка сердца / ЭМД</div>
      </div>
    </div>
    <div class="da-row">
      <label>eFAST — перикардиальное окно</label>
      <div class="da-opts">
        <div class="da-opt" onclick="sel(this,'pct-fast','pos')">Положительное (жидкость / тампонада)</div>
        <div class="da-opt" onclick="sel(this,'pct-fast','neg')">Отрицательное</div>
        <div class="da-opt" onclick="sel(this,'pct-fast','unk')">Не выполнено / сомнительно</div>
      </div>
    </div>
    <div class="da-row">
      <label>Длительность СЛР (при остановке сердца)</label>
      <div class="da-opts">
        <div class="da-opt" onclick="sel(this,'pct-cpr','na')">Остановки сердца нет</div>
        <div class="da-opt" onclick="sel(this,'pct-cpr','lt15')">СЛР &lt;15 минут</div>
        <div class="da-opt" onclick="sel(this,'pct-cpr','gt15')">СЛР &gt;15 минут</div>
      </div>
    </div>
    <button class="calc-btn" onclick="decidePCT()" style="margin-top:6px">Сформировать клиническую рекомендацию</button>
    <div class="da-output" id="pct-output">
      <div class="da-out-section"><div class="da-out-lbl">Рекомендуемое действие</div><div class="da-out-val" id="pct-action"></div></div>
      <div class="da-out-section"><div class="da-out-lbl">Хирургический доступ</div><div class="da-out-val" id="pct-approach"></div></div>
      <div class="da-out-section"><div class="da-out-lbl">Ключевые этапы вмешательства</div><div class="da-out-val" id="pct-steps"></div></div>
    </div>
  </div>

  <!-- General thoracic trauma assistant -->
  <div class="da-wrap">
    <div class="da-title">🚑 Сортировка и тактика при торакальной травме</div>
    <div class="da-row">
      <label>Механизм травмы</label>
      <div class="da-opts">
        <div class="da-opt" onclick="sel(this,'tt-mech','blunt')">Тупая травма</div>
        <div class="da-opt" onclick="sel(this,'tt-mech','pen')">Проникающее ранение</div>
        <div class="da-opt" onclick="sel(this,'tt-mech','blast')">Минно-взрывная травма</div>
      </div>
    </div>
    <div class="da-row">
      <label>Гемодинамический статус</label>
      <div class="da-opts">
        <div class="da-opt" onclick="sel(this,'tt-hd','stable')">Стабилен</div>
        <div class="da-opt" onclick="sel(this,'tt-hd','unstable')">Нестабилен</div>
        <div class="da-opt" onclick="sel(this,'tt-hd','arrest')">Остановка кровообращения</div>
      </div>
    </div>
    <div class="da-row">
      <label>Результаты eFAST</label>
      <div class="da-opts">
        <div class="da-opt" onclick="sel(this,'tt-fast','normal')">Норма</div>
        <div class="da-opt" onclick="sel(this,'tt-fast','ptx')">Пневмоторакс</div>
        <div class="da-opt" onclick="sel(this,'tt-fast','hx')">Гемоторакс</div>
        <div class="da-opt" onclick="sel(this,'tt-fast','tampo')">Тампонада сердца</div>
      </div>
    </div>
    <div class="da-row">
      <label>Отделяемое по плевральному дренажу (если установлен)</label>
      <div class="da-opts">
        <div class="da-opt" onclick="sel(this,'tt-ct','none')">Дренаж не установлен</div>
        <div class="da-opt" onclick="sel(this,'tt-ct','lt500')">Исходно &lt;500 мл, темп &lt;100 мл/ч</div>
        <div class="da-opt" onclick="sel(this,'tt-ct','mod')">500–1500 мл исходно / 100–200 мл/ч</div>
        <div class="da-opt" onclick="sel(this,'tt-ct','massive')">Исходно &gt;1500 мл или &gt;200 мл/ч</div>
      </div>
    </div>
    <button class="calc-btn" onclick="decideTT()" style="margin-top:6px">Сформировать рекомендацию по сортировке</button>
    <div class="da-output" id="tt-output">
      <div class="da-out-section"><div class="da-out-lbl">Решение по сортировке</div><div class="da-out-val" id="tt-action"></div></div>
      <div class="da-out-section"><div class="da-out-lbl">Неотложные вмешательства</div><div class="da-out-val" id="tt-interventions"></div></div>
      <div class="da-out-section"><div class="da-out-lbl">Маршрутизация пациента</div><div class="da-out-val" id="tt-disposition"></div></div>
    </div>
  </div>

  <div class="footnote">
    Основано на клинических рекомендациях: ACS ATLS 11th Edition · Рекомендации ФАР (Федерация анестезиологов и реаниматологов РФ) · Клинические рекомендации Ассоциации торакальных хирургов России · EAST &amp; WTA Practice Guidelines · Mattox: Trauma (8th ed.) · Руководство Bojar по кардиохирургической интенсивной терапии · Доказательная база исследований CRASH-2 / CRASH-3 · Сосудистая шкала AIS.<br><br>
    <strong>Данное интерактивное пособие предназначено исключительно для врачей и клинического обучения. Клиническое суждение врача и локальные протоколы стационара имеют безусловный приоритет.</strong><br><br>
    Кардиоторакальное клиническое образование · StarleyBy · 2025
  </div>
</section>

<!-- ═══════════════════════════ TAB 10: DISABILITY & EXPOSURE ═══════════════════════════ -->
<section class="tab" id="t10">
  <div class="sh"><h2>🧠 Неврологический статус (D) и Полный осмотр (E)</h2><p>Оценка неврологического статуса по ШКГ, защита шейного отдела позвоночника, профилактика гипотермии и вторичный осмотр.</p></div>

  <!-- D: Disability -->
  <div class="stitle">D — Disability: Быстрая неврологическая оценка</div>
  <div class="duel">
    <div class="duel-a">
      <div class="duel-la">Шкала комы Глазго (ШКГ / GCS) и зрачковые реакции</div>
      <div class="tw"><table>
        <thead><tr><th class="r">Балл ШКГ</th><th>Открывание глаз (E)</th><th>Речевой ответ (V)</th><th>Двигательный ответ (M)</th></tr></thead>
        <tbody>
          <tr><td class="vgr">15 баллов</td><td>Спонтанное (4)</td><td>Ориентирован (5)</td><td>Выполняет команды (6)</td></tr>
          <tr><td class="vg">13–14 баллов</td><td>На голос (3)</td><td>Спутанная речь (4)</td><td>Локализует боль (5)</td></tr>
          <tr><td class="vo">9–12 баллов</td><td>На боль (2)</td><td>Нечленораздельные слова (3)</td><td>Отдергивание конечности (4)</td></tr>
          <tr><td class="vr">≤8 баллов</td><td>Отсутствует (1)</td><td>Нечленораздельные звуки (2) / Нет (1)</td><td>Сгибание / декортикация (3) / Экстензия (2) / Нет (1)</td></tr>
        </tbody>
      </table></div>
      <div class="box box-r"><strong>ШКГ ≤8 баллов = безусловное показание к интубации трахеи!</strong> Немедленная интубация с мануальной стабилизацией ШОП по оси.</div>
      <ul style="margin-top:10px">
        <li><strong>Шкала AVPU</strong> (экспресс-оценка на догоспитальном этапе): Alert (Ясное) · Verbal (На голос) · Pain (На боль) · Unresponsive (Кома)</li>
        <li><strong>Зрачковые реакции:</strong> Анизокория / односторонний мидриаз без фотореакции → подозрение на дислокацию головного мозга и транстенториальное вклинение или прямую травму орбиты</li>
        <li><strong>Двусторонний фиксированный мидриаз:</strong> При остановке сердца на фоне шока не является абсолютным противопоказанием к реанимации — зрачковые реакции могут восстановиться после купирования гипоксии и гиповолемии</li>
      </ul>
    </div>
    <div class="duel-mid"><div class="duel-mid-dot"></div><div class="duel-mid-lbl">D / E</div><div class="duel-mid-dot"></div></div>
    <div class="duel-b">
      <div class="duel-lb">Симптомы дислокации и спинальная травма</div>
      <ul>
        <li><strong>Триада Кушинга</strong> (поздний маркер критической внутричерепной гипертензии): Артериальная гипертензия + Брадикардия + Аритмичное / патологическое дыхание → угроза вклинения ствола мозга</li>
        <li><strong>Острое ухудшение неврологического статуса:</strong> В первую очередь исключить геморрагический шок и гипоксемию (системная гипоперфузия имитирует первичную ЧМТ)</li>
        <li><strong>Повреждение спинного мозга:</strong> Оценка уровня двигательного и чувствительного дефицита; обязательная фиксация исходного статуса до операции</li>
        <li><strong>Шкала ASIA:</strong> Класс A (полное повреждение) → Класс E (норма) — юридическая и прогностическая документация</li>
      </ul>
      <div class="box box-o" style="margin-top:10px"><strong>Кардиоторакальная актуальность:</strong> Ишемия спинного мозга после пережатия или стентирования (TEVAR) грудной аорты проявляется параплегией (ASIA-A). Критически важно отличить интраоперационную спинальную ишемию от исходной механической травмы позвоночника.</div>
    </div>
  </div>

  <!-- C-spine -->
  <div class="stitle">Шейный отдел позвоночника (ШОП) — иммобилизация и клиническое исключение травмы</div>
  <div class="card card-o">
    <h3>🦴 Ведение шейного отдела позвоночника при торакальной травме</h3>
    <div class="g2">
      <div>
        <p style="color:var(--ora-l);font-weight:700;margin-bottom:6px">Принципы иммобилизации</p>
        <ul>
          <li>Поддержание ручной стабилизации головы и шеи по оси на протяжении всего первичного осмотра</li>
          <li>Жесткий шейный воротник (тип Филадельфия) — наложение сразу после стабилизации ДП</li>
          <li><strong>Недопустимо задерживать обеспечение проходимости ДП ради фиксации воротника</strong> — проходимость дыхательных путей имеет абсолютный приоритет</li>
          <li>Поворот пострадавшего строго по методике «бревна» (Log-roll) с участием 4 специалистов</li>
          <li>Спинальный щит (Backboard): снять пациента со щита как можно скорее по прибытии в шоковый зал (профилактика пролежней, боли и дыхательной рестрикции)</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--teal);font-weight:700;margin-bottom:6px">Критерии исключения травмы ШОП по правилу NEXUS</p>
        <ul>
          <li>Отсутствие болезненности при пальпации по срединной линии позвоночника</li>
          <li>Отсутствие очагового неврологического дефицита</li>
          <li>Полностью ясное сознание (ШКГ 15 баллов)</li>
          <li>Отсутствие алкогольной или медикаментозной интоксикации</li>
          <li>Отсутствие тяжелой отвлекающей болезненной травмы (переломы костей, обширные ожоги)</li>
        </ul>
        <div class="box box-t"><strong>Если нарушен хотя бы один критерий NEXUS:</strong> Показана КТ шейного отдела позвоночника. Обзорная рентгенография ШОП недостаточна для снятия иммобилизации при политравме.</div>
      </div>
    </div>
  </div>

  <!-- E: Exposure -->
  <div class="stitle">E — Exposure &amp; Environment: Полный осмотр и профилактика переохлаждения</div>
  <div class="card card-b">
    <h3>🌡️ Полный осмотр и предупреждение гипотермии</h3>
    <div class="g2">
      <div>
        <p style="color:var(--blue);font-weight:700;margin-bottom:6px">Протокол полного обнажения</p>
        <ul>
          <li><strong>Полное снятие всей одежды</strong> — разрезать ножницами по швам; избегать лишних движений при переломах</li>
          <li>Поворот методом Log-roll: тщательная ревизия задней поверхности грудной клетки, поясницы, крестца и складок (часто пропускаемые входные/выходные ранения)</li>
          <li><strong>Задняя поверхность грудной клетки:</strong> Исключение ран от паравертебральных торакотомий, деформаций позвонков, подкожного воздуха</li>
          <li>Пальцевое ректальное исследование при переломах костей таза или ранениях промежности</li>
          <li>Фотофиксация всех выявленных ран (судебно-медицинская документация)</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--red-l);font-weight:700;margin-bottom:6px">Борьба с гипотермией — «Смертельная триада» травмы</p>
        <ul>
          <li><strong>Гипотермия + Ацидоз + Коагулопатия</strong> = Смертельная триада травмы (Lethal Triad); при наличии всех трех компонентов летальность превышает 90%</li>
          <li>Немедленное укрывание пациента термоодеялами сразу после завершения осмотра</li>
          <li>Подогрев всех инфузионных сред и препаратов крови до 38–40°C через проточные нагреватели</li>
          <li>Поддержание температуры в операционной и шоковом зале &gt;25–26°C</li>
          <li>Активное конвекционное согревание теплым воздухом (системы Bair Hugger)</li>
          <li><strong>Тяжелая гипотермия (&lt;30°C):</strong> Рассмотреть аппаратное экстракорпоральное согревание (ЭКМО/ИК)</li>
        </ul>
      </div>
    </div>
    <div class="box box-r"><strong>Особый аспект кардиохирургии:</strong> Непреднамеренная гипотермия у травмированного пациента нарушает полимеризацию фибрина, блокирует ферменты коагуляционного каскада и вызывает тяжелую рефрактерную фибрилляцию желудочков. Терапевтическая гипотермия допустима только после надежного хирургического гемостаза.</div>
  </div>

  <!-- Secondary survey -->
  <div class="stitle">Вторичный осмотр (Secondary Survey) — Системный осмотр «с головы до пят»</div>
  <div class="card card-g">
    <h3>📋 Систематизированный вторичный осмотр</h3>
    <div class="g3">
      <div>
        <p style="color:var(--gold);font-weight:700;margin-bottom:6px">Голова и лицевой скелет</p>
        <ul>
          <li>Раны волосистой части головы (гемостаз скобами/швами)</li>
          <li>Пальпация свода черепа и костей лица на предмет ступенчатых деформаций и крепитации</li>
          <li>Осмотр глаз: зрачки, гифема, целостность глазного яблока</li>
          <li>Осмотр ушей: гемотимпанум, ликворея (перелом основания черепа)</li>
          <li>Симптом Бэттла, симптом очков / параорбитальные гематомы</li>
          <li>Ротоглотка: целостность зубов, аспираты, инородные тела</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--gold);font-weight:700;margin-bottom:6px">Шея и грудная клетка</p>
        <ul>
          <li>Положение трахеи по срединной линии; подкожная эмфизема</li>
          <li>Пульсация сонных артерий; выслушивание сосудистых шумов</li>
          <li>Исключение инородных предметов: не удалять фиксированные ранящие орудия</li>
          <li>Грудная стенка: крепитация, парадоксальные движения</li>
          <li>Аускультация легких по всем полям (передние, боковые, задние)</li>
          <li>Пальпация грудины (перелом грудины = обязательный скрининг на ушиб сердца)</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--gold);font-weight:700;margin-bottom:6px">Живот, таз и конечности</p>
        <ul>
          <li>Пальпация живота (перитонеальные симптомы, дефанс)</li>
          <li>Оценка стабильности костей таза (бережная компрессия — строго однократно!)</li>
          <li>Пульсация на бедренных артериях с обеих сторон (симметрия)</li>
          <li>Переломы длинных трубчатых костей: деформация, патологическая подвижность</li>
          <li>Магистральные сосуды: отсутствие пульса, нарастающая гематома</li>
          <li>Компартмент-синдром: напряжение футляров мышц, боль при пассивном растяжении</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- SVG: Secondary survey algorithm -->
  <div class="stitle">Алгоритм вторичного осмотра (Secondary Survey Workflow)</div>
  <div class="algo-wrap">
    <svg viewBox="0 0 860 420" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:860px;display:block;margin:0 auto">
      <defs>
        <marker id="a2" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#8a7060"/></marker>
        <marker id="a2r" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#e84040"/></marker>
        <marker id="a2t" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#2ab89a"/></marker>
      </defs>
      <!-- Primary survey complete -->
      <rect x="250" y="10" width="360" height="38" rx="10" fill="rgba(42,184,154,0.15)" stroke="#2ab89a" stroke-width="1.5"/>
      <text x="430" y="33" text-anchor="middle" fill="#2ab89a" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ПЕРВИЧНЫЙ ОСМОТР ЗАВЕРШЕН · РЕАНИМАЦИЯ ПРОДОЛЖАЕТСЯ</text>

      <!-- AMPLE History -->
      <line x1="430" y1="48" x2="430" y2="72" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a2)"/>
      <rect x="260" y="72" width="340" height="36" rx="10" fill="rgba(232,192,80,0.12)" stroke="#e8c050" stroke-width="1.5"/>
      <text x="430" y="88" text-anchor="middle" fill="#e8c050" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">СБОР АНАМНЕЗА ПО СИСТЕМЕ AMPLE</text>
      <text x="430" y="102" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Аллергии · Медикаменты · Анамнез · Последний прием пищи · Обстоятельства травмы</text>

      <!-- Head to toe -->
      <line x1="430" y1="108" x2="430" y2="130" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a2)"/>
      <rect x="290" y="130" width="280" height="36" rx="10" fill="rgba(232,120,48,0.12)" stroke="#e87830" stroke-width="1.5"/>
      <text x="430" y="152" text-anchor="middle" fill="#ffaa60" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">СИСТЕМНЫЙ ОСМОТР «С ГОЛОВЫ ДО ПЯТ»</text>

      <!-- Four outcome boxes -->
      <line x1="430" y1="166" x2="430" y2="192" stroke="#8a7060" stroke-width="1.5"/>
      <line x1="120" y1="192" x2="740" y2="192" stroke="#8a7060" stroke-width="1.5"/>

      <!-- Box 1: Head/Neck -->
      <line x1="120" y1="192" x2="120" y2="214" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a2)"/>
      <rect x="20" y="214" width="200" height="80" rx="10" fill="rgba(232,64,64,0.1)" stroke="rgba(232,64,64,0.4)" stroke-width="1.2"/>
      <text x="120" y="232" text-anchor="middle" fill="#ff7070" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">ГОЛОВА И ШЕЯ</text>
      <text x="120" y="248" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">ШКГ · Зрачки · Свод черепа</text>
      <text x="120" y="262" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">ШОП · Трахея · Вены шеи</text>
      <text x="120" y="276" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Сосудистые шумы</text>

      <!-- Box 2: Chest -->
      <line x1="295" y1="192" x2="295" y2="214" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a2)"/>
      <rect x="220" y="214" width="150" height="80" rx="10" fill="rgba(232,120,48,0.1)" stroke="rgba(232,120,48,0.4)" stroke-width="1.2"/>
      <text x="295" y="232" text-anchor="middle" fill="#ffaa60" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">ГРУДНАЯ КЛЕТКА</text>
      <text x="295" y="248" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Переломы ребер · Грудина</text>
      <text x="295" y="262" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Аускультация дыхания</text>
      <text x="295" y="276" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Подкожная эмфизема</text>

      <!-- Box 3: Abdomen/Pelvis -->
      <line x1="565" y1="192" x2="565" y2="214" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a2)"/>
      <rect x="390" y="214" width="200" height="80" rx="10" fill="rgba(232,192,80,0.1)" stroke="rgba(232,192,80,0.35)" stroke-width="1.2"/>
      <text x="490" y="232" text-anchor="middle" fill="#e8c050" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">ЖИВОТ И ТАЗ</text>
      <text x="490" y="248" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Перитонеальные знаки · FAST</text>
      <text x="490" y="262" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Стабильность костей таза</text>
      <text x="490" y="276" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">ПРИ по показаниям</text>

      <!-- Box 4: Extremities -->
      <line x1="740" y1="192" x2="740" y2="214" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a2)"/>
      <rect x="630" y="214" width="220" height="80" rx="10" fill="rgba(42,184,154,0.1)" stroke="rgba(42,184,154,0.35)" stroke-width="1.2"/>
      <text x="740" y="232" text-anchor="middle" fill="#2ab89a" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">КОНЕЧНОСТИ И СПИНА</text>
      <text x="740" y="248" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Периферический пульс · Кости</text>
      <text x="740" y="262" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Компартмент-синдром</text>
      <text x="740" y="276" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Log-roll осмотр · Позвоночник</text>

      <!-- Converge to definitive -->
      <line x1="120" y1="294" x2="120" y2="338" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="295" y1="294" x2="295" y2="338" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="490" y1="294" x2="490" y2="338" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="740" y1="294" x2="740" y2="338" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="120" y1="338" x2="740" y2="338" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="430" y1="338" x2="430" y2="358" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a2)"/>
      <rect x="230" y="358" width="400" height="36" rx="10" fill="rgba(144,96,212,0.13)" stroke="#9060d4" stroke-width="1.5"/>
      <text x="430" y="378" text-anchor="middle" fill="#b890f8" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ПЛАН ОКОНЧАТЕЛЬНОГО ЛЕЧЕНИЯ И МАРШРУТИЗАЦИЯ</text>
      <text x="430" y="393" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Операционная · Рентгенхирургия (РХМДЛ) · ОРИТ · КТ · Перевод</text>
    </svg>
  </div>

  <!-- Traumatic cardiac arrest algorithm -->
  <div class="stitle">Алгоритм при остановке сердца вследствие травмы (Traumatic Cardiac Arrest)</div>
  <div class="algo-wrap">
    <svg viewBox="0 0 820 500" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:820px;display:block;margin:0 auto">
      <defs>
        <marker id="a3" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#8a7060"/></marker>
        <marker id="a3r" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#e84040"/></marker>
      </defs>
      <!-- TCA box -->
      <rect x="270" y="10" width="280" height="38" rx="10" fill="rgba(232,64,64,0.25)" stroke="#e84040" stroke-width="2"/>
      <text x="410" y="33" text-anchor="middle" fill="#ff7070" font-size="13" font-weight="700" font-family="IBM Plex Sans,sans-serif">ТРАВМАТИЧЕСКАЯ ОСТАНОВКА СЕРДЦА</text>

      <!-- CPR + bilateral thoracostomies -->
      <line x1="410" y1="48" x2="410" y2="74" stroke="#e84040" stroke-width="1.5" marker-end="url(#a3r)"/>
      <rect x="220" y="74" width="380" height="44" rx="10" fill="rgba(232,64,64,0.15)" stroke="#e84040" stroke-width="1.5"/>
      <text x="410" y="92" text-anchor="middle" fill="#ff7070" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">СЛР + Двусторонняя пальцевая торакостомия</text>
      <text x="410" y="110" text-anchor="middle" fill="#8a7060" font-size="10.5" font-family="IBM Plex Sans,sans-serif">Дыхательные пути — кислород — сосудистый/внутрикостный доступ — eFAST</text>

      <!-- Reversible causes -->
      <line x1="410" y1="118" x2="410" y2="144" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a3)"/>
      <rect x="230" y="144" width="360" height="38" rx="10" fill="rgba(232,192,80,0.12)" stroke="#e8c050" stroke-width="1.5"/>
      <text x="410" y="162" text-anchor="middle" fill="#e8c050" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">ВЫЯВЛЕНИЕ И КУПИРОВАНИЕ ОБРАТИМЫХ ПРИЧИН (4Г / 4Т)</text>
      <text x="410" y="176" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Гиповолемия · Гипоксия · Напряженный ПТ · Тампонада перикарда</text>

      <!-- Decision diamond: Penetrating? -->
      <line x1="410" y1="182" x2="410" y2="212" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a3)"/>
      <polygon points="410,212 510,250 410,288 310,250" fill="rgba(232,120,48,0.13)" stroke="#e87830" stroke-width="1.5"/>
      <text x="410" y="247" text-anchor="middle" fill="#ffaa60" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">Проникающая?</text>
      <text x="410" y="262" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">СЛР &lt;15 минут?</text>

      <!-- YES branch: RT -->
      <line x1="510" y1="250" x2="620" y2="250" stroke="#e84040" stroke-width="1.5" marker-end="url(#a3r)"/>
      <text x="560" y="244" text-anchor="middle" fill="#e84040" font-size="10" font-weight="700" font-family="IBM Plex Sans,sans-serif">ДА</text>
      <rect x="620" y="224" width="180" height="52" rx="10" fill="rgba(232,64,64,0.18)" stroke="#e84040" stroke-width="1.5"/>
      <text x="710" y="247" text-anchor="middle" fill="#ff7070" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">РЕАНИМАЦИОННАЯ</text>
      <text x="710" y="264" text-anchor="middle" fill="#ff7070" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">ТОРАКОТОМИЯ (ERT)</text>

      <!-- NO branch: Blunt -->
      <line x1="310" y1="250" x2="200" y2="250" stroke="#e87830" stroke-width="1.5" marker-end="url(#a3)"/>
      <text x="255" y="244" text-anchor="middle" fill="#e87830" font-size="10" font-weight="700" font-family="IBM Plex Sans,sans-serif">НЕТ / ТУПАЯ</text>
      <rect x="20" y="224" width="180" height="52" rx="10" fill="rgba(232,120,48,0.13)" stroke="#e87830" stroke-width="1.5"/>
      <text x="110" y="247" text-anchor="middle" fill="#ffaa60" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">Тупая: СЛР &lt;5 мин</text>
      <text x="110" y="262" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">+ устранимая причина?</text>

      <!-- Blunt YES: RT -->
      <line x1="110" y1="276" x2="110" y2="308" stroke="#e84040" stroke-width="1.3" marker-end="url(#a3r)"/>
      <text x="130" y="296" fill="#e84040" font-size="10" font-weight="700" font-family="IBM Plex Sans,sans-serif">ДА</text>
      <rect x="20" y="308" width="180" height="36" rx="10" fill="rgba(232,64,64,0.15)" stroke="#e84040" stroke-width="1.5"/>
      <text x="110" y="330" text-anchor="middle" fill="#ff7070" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">ERT (переднебоковая)</text>

      <!-- Blunt NO: Stop -->
      <line x1="200" y1="276" x2="200" y2="380" stroke="#4a3020" stroke-width="1.3" stroke-dasharray="4,3"/>
      <rect x="110" y="380" width="190" height="36" rx="10" fill="rgba(100,80,60,0.2)" stroke="#4a3020" stroke-width="1.2"/>
      <text x="205" y="402" text-anchor="middle" fill="#8a7060" font-size="10.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">Прекращение реанимации</text>

      <!-- RT outcomes -->
      <line x1="710" y1="276" x2="710" y2="320" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a3)"/>
      <line x1="110" y1="344" x2="110" y2="360" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="110" y1="360" x2="490" y2="360" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="490" y1="320" x2="490" y2="360" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="710" y1="320" x2="490" y2="320" stroke="#8a7060" stroke-width="1.5"/>
      <rect x="345" y="320" width="290" height="38" rx="10" fill="rgba(42,184,154,0.12)" stroke="#2ab89a" stroke-width="1.5"/>
      <text x="490" y="343" text-anchor="middle" fill="#2ab89a" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ROSC достигнут → Экстренно в операционную</text>
      <line x1="490" y1="360" x2="490" y2="390" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a3)"/>
      <rect x="300" y="390" width="380" height="36" rx="10" fill="rgba(144,96,212,0.13)" stroke="#9060d4" stroke-width="1.5"/>
      <text x="490" y="413" text-anchor="middle" fill="#b890f8" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">Окончательный гемостаз + Пролонгированная терапия в ОРИТ</text>
    </svg>
  </div>
</section>

<!-- ═══════════════════════════ TAB 11: SPECIAL POPULATIONS ═══════════════════════════ -->
<section class="tab" id="t11">
  <div class="sh"><h2>👥 Особые группы пациентов</h2><p>Особенности ведения беременных, детей, пожилых пациентов, лиц на антикоагулянтах, пациентов с LVAD и реципиентов трансплантированного сердца.</p></div>

  <!-- Pregnancy -->
  <div class="stitle">Беременные пациентки — травматологическая специфика</div>
  <div class="inj-card">
    <div class="inj-head"><h3>🤰 Беременная пациентка с травмой</h3><span class="urgency urg-u">ВЫСОКАЯ СЛОЖНОСТЬ</span></div>
    <div class="inj-body">
      <div class="inj-col">
        <div class="inj-col-lbl">Физиологические изменения</div>
        <ul>
          <li>Объем циркулирующей крови ↑ на 40–50% → признаки геморрагического шока появляются поздно, при потере &gt;30–35% ОЦК</li>
          <li>ЧСС в норме выше на 10–15 уд/мин (физиологическая тахикардия беременных)</li>
          <li>Системное АД физиологически ниже на 10–15 мм рт. ст. (снижение ОПСС)</li>
          <li>С 20-й недели беременности — синдром аортокавальной компрессии маткой</li>
          <li>Купол диафрагмы смещен кверху на 4 см → уменьшение ФОЕ легких</li>
          <li>Замедление моторики желудка → крайне высокий риск регургитации и аспирации</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Модификации первичного осмотра</div>
        <ul>
          <li><strong>Наклон влево на 15°</strong> или мануальное смещение матки влево с 20 недель</li>
          <li>Индукция анестезии по протоколу быстрой последовательности (RSI) с приемом Селлика</li>
          <li>Плевральный дренаж устанавливать <strong>на 1–2 межреберья выше</strong> (3–4-е м/р) из-за высокого стояния диафрагмы</li>
          <li>Лучевая диагностика: рентген и КТ выполняются по жизненным показаниям матери без колебаний с экранированием живота</li>
          <li>Приоритет реанимации — жизнь матери; состояние плода напрямую зависит от стабильности материнской гемодинамики</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Акушерский мониторинг</div>
        <ul>
          <li>Непрерывный кардиотокографический мониторинг плода (КТГ) при сроке &gt;20 недель минимум 4–6 часов</li>
          <li>Преждевременная отслойка нормально расположенной плаценты — ведущая причина гибели плода; может протекать без наружного кровотечения</li>
          <li>Разрыв матки: болезненность, пальпация частей плода вне матки, брадикардия плода</li>
          <li>Тест Клейхауэра-Бетке для оценки фетоматеринской трансфузии</li>
          <li>Введение антирезусного иммуноглобулина D всем резус-отрицательным пациенткам</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Перимортальное кесарево сечение</div>
        <ul>
          <li><strong>Выполнить в первые 4 минуты от остановки сердца матери</strong> при сроке беременности ≥24 недель (высота стояния дна матки выше пупка)</li>
          <li>Вмешательство направлено на спасение матери: устранение аортокавальной компрессии повышает сердечный выброс матери на 30–40%</li>
          <li>Не терять время на аускультацию сердцебиения плода; разрез по средней линии, быстрое извлечение плода и плаценты</li>
          <li>Продолжать компрессии грудной клетки и ИВЛ матери непрерывно</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- Paediatrics -->
  <div class="stitle">Педиатрическая кардиоторакальная травма</div>
  <div class="card card-o">
    <h3>👶 Анатомо-физиологические особенности у детей</h3>
    <div class="g2">
      <div>
        <p style="color:var(--ora-l);font-weight:700;margin-bottom:6px">Особенности детского возраста</p>
        <ul>
          <li><strong>Высокая эластичность и податливость грудной стенки:</strong> Тяжелейшие разрывы внутренних органов и ушибы легких/сердца часто протекают <strong>без единого перелома ребер</strong></li>
          <li>Физиологическая тахипноэ (норма ЧДД: новорожденные 40–60, дети 20–30 /мин)</li>
          <li>Физиологическая тахикардия (грудные дети 100–140, дети 70–120 уд/мин)</li>
          <li>Нормальное САД ниже: минимальное САД = 70 + (2 × возраст в годах)</li>
          <li>Узкие дыхательные пути с подскладочным сужением → быстрое развитие критического отека</li>
          <li>Большой затылок вызывает сгибание шеи на спине → подкладывать валик под плечи для нейтрального положения ШОП</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--teal);font-weight:700;margin-bottom:6px">Клинические правила и безопасность</p>
        <ul>
          <li>Использование <strong>ленты Брозелоу (Broselow Tape)</strong> или формулы: масса тела (кг) ≈ (возраст + 4) × 2 для точного расчета медикаментов</li>
          <li>Трубки с манжетой малого давления с контролем давления в манжете (&lt;20 см вод. ст.)</li>
          <li>Внутрикостный доступ (IO) в большеберцовую кость при неудаче 2 попыток периферического доступа за 90 секунд</li>
          <li>Калибр плеврального дренажа: (возраст / 4 + 4) × 3 Fr</li>
          <li>Подозрение на жестокое обращение (Non-accidental trauma): задние переломы ребер, метафизарные переломы, полиморфные повреждения разной давности</li>
          <li>ЭКМО: широкие показания в педиатрии ввиду высокого потенциала регенерации</li>
        </ul>
      </div>
    </div>
    <div class="box box-r"><strong>Переломы ребер у ребенка — маркер колоссальной силы травмирующего воздействия.</strong> Их наличие требует углубленного поиска ушиба сердца, разрыва бронхов, аорты или подозрения на жестокое обращение с ребенком.</div>
  </div>

  <!-- Elderly -->
  <div class="stitle">Гериатрическая травма — пациенты пожилого и старческого возраста</div>
  <div class="card card-b">
    <h3>👴 Гериатрические аспекты торакальной травмы</h3>
    <div class="g2">
      <div>
        <p style="color:var(--blue);font-weight:700;margin-bottom:6px">Снижение физиологических резервов</p>
        <ul>
          <li><strong>Хронотропная некомпетентность:</strong> Неспособность развить компенсаторную тахикардию в ответ на кровопотерю; шок маскируется ложной «нормотензией»</li>
          <li>Прием бета-блокаторов маскирует тахикардию (шоковый индекс теряет чувствительность)</li>
          <li>Исходная артериальная гипертензия: САД 120 мм рт. ст. может быть тяжелой относительной гипотензией!</li>
          <li>Критически низкий дыхательный резерв: переломы ребер быстро ведут к ателектазам, гиповентиляции и пневмонии</li>
          <li><strong>Шкала переломов ребер (Rib Fracture Score):</strong> Каждый перелом ребра у лиц &gt;65 лет повышает смертность на 19%; перелом ≥3–4 ребер — показание к ОРИТ</li>
          <li>Остеопороз: тяжелые повреждения костного каркаса возникают даже при низкоэнергетической травме</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--teal);font-weight:700;margin-bottom:6px">Реверсия антикоагулянтной и антиагрегантной терапии</p>
        <ul>
          <li><strong>Варфарин (АВК):</strong> Экстренная реверсия концентратом 4-факторного протромбинового комплекса (4-ФКПК / 4F-PCC: Протромплекс, Октаплекс, Бериплекс) в дозе 25–50 МЕ/кг + витамин K₁ 10 мг в/в медленно</li>
          <li><strong>Ингибиторы фактора Xa (апиксабан, ривароксабан):</strong> Андексанет альфа (Andexanet alfa) или 4-ФКПК 50 МЕ/кг</li>
          <li><strong>Ингибиторы тромбина (дабигатран):</strong> Идаруцизумаб (Idarucizumab / Praxbind) 5 г в/в струйно (2 флакона по 2,5 г)</li>
          <li><strong>Антиагреганты (клопидогрел, аспирин, тикагрелор):</strong> Трансфузия тромбоконцентрата + десмопрессин (DDAVP) 0,3 мкг/кг при угрожающем кровотечении</li>
          <li>Тщательный опрос анамнеза и взаимодействие с трансфузиологом стационара</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- LVAD -->
  <div class="stitle">Пациенты с имплантированными аппаратами вспомогательного кровообращения (LVAD)</div>
  <div class="card card-v">
    <h3>⚙️ Травма у пациента с механической поддержкой ЛЖ (LVAD)</h3>
    <div class="g2">
      <div>
        <p style="color:var(--violet-l);font-weight:700;margin-bottom:6px">Диагностические ловушки</p>
        <ul>
          <li>У пациентов с современными непрерывнопоточными насосами (HeartMate 3, HVAD) <strong>пульсация на периферических артериях может полностью отсутствовать</strong>!</li>
          <li>Оценка артериального давления: измерение среднего АД (СрАД) с помощью допплеровского датчика и манжеты или постановка артериальной линии</li>
          <li>Целевое СрАД 70–90 мм рт. ст.</li>
          <li>Тревога насоса «Low Flow» (низкий расход): обструкция канюли, острая тампонада сердца или тяжелая гиповолемия</li>
          <li>Феномен присасывания (suction event): гиповолемия вызывает смещение перегородки и резкое падение производительности насоса</li>
          <li>Внешний контроллер и аккумуляторы должны всегда сопровождать пациента; нельзя отключать систему!</li>
        </ul>
      </div>
      <div>
        <p style="color:var(--teal);font-weight:700;margin-bottom:6px">Особенности сердечно-легочной реанимации</p>
        <ul>
          <li><strong>Остановка сердца при LVAD:</strong> Стандартная СЛР — компрессии грудной клетки безопасны при установленных современных центрифужных насосах HeartMate 3</li>
          <li>Дефибрилляция проводится по стандартным протоколам (разряды не повреждают внутреннюю электронику LVAD)</li>
          <li>Антикоагуляция: все пациенты с LVAD принимают варфарин (целевое МНО 2,0–3,0); при массивном кровотечении — экстренная реверсия 4-ФКПК</li>
          <li>Срочный вызов координатора LVAD или дежурного кардиохирурга клиники</li>
          <li>Торакостомия / дренирование плевры: строго учитывать траекторию кабеля питания (driveline), чтобы не повредить его скальпелем!</li>
        </ul>
      </div>
    </div>
    <div class="box box-v"><strong>Тампонада перикарда у пациентов с LVAD:</strong> Протекает атипично, так как насос частично поддерживает системную перфузию. Требуется высокая настороженность: экстренная ЭхоКГ и eFAST обязательны при любом падении расхода насоса после травмы.</div>
  </div>

  <!-- Heart transplant -->
  <div class="stitle">Реципиенты трансплантированного сердца</div>
  <div class="card card-t">
    <h3>💉 Травма у пациента с трансплантированным сердцем</h3>
    <ul>
      <li><strong>Денервированное сердце:</strong> Полное отсутствие вагусной иннервации → атропин абсолютно неэффективен при брадикардии! Использовать прямой бета-агонист изопреналин, адреналин или экстренную электрокардиостимуляцию</li>
      <li><strong>Отсутствие компенсаторной синусовой тахикардии:</strong> На ранних стадиях шока тахикардия не развивается; тяжесть кровопотери оценивается по гипотензии, лактату и дефициту оснований</li>
      <li>Иммуносупрессивная терапия (такролимус, циклоспорин, микофенолат, метилпреднизолон): не прекращать терапию; ввести заместительную дозу глюкокортикоидов (гидрокортизон 100 мг в/в каждые 8 ч) при операционном стрессе</li>
      <li>Высочайший риск оппортунистических инфекций: легочные осложнения развиваются стремительно</li>
      <li>Болезнь сосудов пересаженного сердца (CAV): денервация обуславливает безболевую ишемию при повреждении коронарных сосудов; ориентироваться только на ЭКГ и маркеры некроза</li>
      <li>Немедленное информирование трансплантологической бригады центра</li>
    </ul>
    <div class="box box-t"><strong>Повторный доступ к сердцу:</strong> Всегда присутствует рубец от перенесенной срединной стернотомии. Сердце и восходящая аорта интимно спаяны с задней поверхностью грудины. Вскрытие осцилляторной пилой с максимальной осторожностью; при возможности — заблаговременное канюлирование бедренных сосудов.</div>
  </div>
</section>

<!-- ═══════════════════════════ TAB 12: SURGICAL ATLAS ═══════════════════════════ -->
<section class="tab" id="t12">
  <div class="sh"><h2>🔪 Хирургический атлас</h2><p>Пошаговые оперативные доступы и техники кардиоторакальной травматологии: срединная стернотомия, торакотомии, шов миокарда и перикардиоцентез.</p></div>

  <!-- Median sternotomy -->
  <div class="stitle">Срединная стернотомия — доступ к сердцу и сосудам переднего средостения</div>
  <div class="inj-card">
    <div class="inj-head"><h3>Срединная стернотомия (Median Sternotomy)</h3><span class="urgency urg-u">ОСНОВНОЙ ДОСТУП В КАРДИОХИРУРГИИ</span></div>
    <div class="inj-body">
      <div class="inj-col">
        <div class="inj-col-lbl">Показания к доступу</div>
        <ul>
          <li>Проникающие ранения сердца у гемодинамически компенсированных/субкомпенсированных пациентов</li>
          <li>Тампонада перикарда (в условиях развернутой операционной)</li>
          <li>Повреждение восходящей аорты, дуги аорты, плечеголовного ствола, верхней полой вены</li>
          <li>Сочетанные повреждения, требующие подключения аппарата ИК</li>
          <li>Конверсия после переднебоковой торакотомии при невозможности доступа к правым отделам</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Пошаговая техника</div>
        <ol class="steps">
          <li>Положение на спине; руки прижаты к туловищу; валик под межлопаточную область</li>
          <li>Разрез строго по срединной линии от яремной вырезки до точки на 2–3 см ниже мечевидного отростка</li>
          <li>Рассечение белой линии живота над мечевидным отростком; тупое выделение загрудинного пространства снизу и сверху</li>
          <li>Продольный распил грудины стернотомом (стернальной пилой) снизу вверх по средней линии</li>
          <li>Гемостаз надкостницы и губчатого вещества электрокоагуляцией и костным воском</li>
          <li>Установка стернального ретрактора; вскрытие перикарда продольно с формированием держалок</li>
        </ol>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Критические этапы гемостаза</div>
        <ul>
          <li><strong>Временный контроль:</strong> Пальцевое прижатие раны миокарда → установка баллонного катетера Фолея 16–20 Fr (раздувание баллона 10–20 мл физраствора и умеренная тракция)</li>
          <li><strong>Окончательный шов:</strong> П-образные или матрацные швы монофиламентной нитью Prolene 2-0 / 3-0 на тефлоновых прокладках (pledgets)</li>
          <li><strong>Беречь коронарные артерии:</strong> При проведении шва вблизи венечных сосудов проводить нить под артерией, избегая ее перевязки</li>
          <li><strong>Канюляция для ИК:</strong> Восходящая аорта + двухпросветная канюля в правое предсердие (или бедренный доступ)</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Осложнения</div>
        <ul>
          <li>Стернальная инфекция, остеомиелит и диастаз грудины</li>
          <li>Медиастинит (крайне высокая летальность)</li>
          <li>Воздушная эмболия коронарных или мозговых артерий при негерметичности полостей</li>
          <li>Повреждение плевральных полостей с развитием гемопневмоторакса</li>
          <li>Травма диафрагмального нерва</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- Left anterolateral thoracotomy / RT -->
  <div class="stitle">Левосторонняя переднебоковая торакотомия / Реанимационная торакотомия (ERT)</div>
  <div class="inj-card">
    <div class="inj-head"><h3>Левосторонняя переднебоковая торакотомия (ERT)</h3><span class="urgency urg-i">ЭКСТРЕННАЯ ПРОЦЕДУРА ШОКОВОГО ЗАЛА</span></div>
    <div class="inj-body">
      <div class="inj-col">
        <div class="inj-col-lbl">Укладка и ориентиры</div>
        <ul>
          <li>Положение на спине; левая рука отведена кверху и вправо</li>
          <li>Уровень разреза: 4-е или 5-е межреберье (под соском у мужчин, по субмаммарной складке у женщин)</li>
          <li>Длина разреза: от левого края грудины до средней/задней подмышечной линии</li>
          <li>Возможность быстрой билатеральной конверсии («Clamshell» торакотомия с пересечением грудины)</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Этапы операции</div>
        <ol class="steps">
          <li>Быстрый и глубокий разрез кожи, клетчатки и мышц скальпелем в один прием</li>
          <li>Вскрытие межреберных мышц и плевры ножницами Мейо по верхнему краю ребра</li>
          <li>Установка расширителя Финочкетто; ручка направлена к кушетке латерально; быстрое разведение</li>
          <li>Захват перикарда пинцетом и вскрытие ножницами кпереди от левого диафрагмального нерва</li>
          <li>Эвакуация гемоперикарда; люксация верхушки сердца кпереди</li>
          <li>Окклюзия нисходящей аорты зажимом кпереди от позвоночного столба</li>
        </ol>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Шов сердца в шоковом зале</div>
        <ul>
          <li><strong>Пальцевая окклюзия:</strong> Мгновенный первичный гемостаз</li>
          <li><strong>Катетер Фолея:</strong> Введение в раневой канал, умеренная тракция для герметизации</li>
          <li><strong>Шов миокарда:</strong> Нить Prolene 2-0 / 3-0 на атравматической игле с прокладками; для предсердий допустим зажим Сатинского с непрерывным швом</li>
          <li><strong>Кожные скобы:</strong> При множественных дефектах допустимо временное сведение краев раны кожным степлером</li>
          <li><strong>Внутренняя дефибрилляция:</strong> Бифазный разряд 20–30 Дж ложками непосредственно на миокард</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Прямой массаж сердца</div>
        <ul>
          <li>Бивентрикулярный массаж двумя руками: ладони плашмя сжимают желудочки от верхушки к основанию</li>
          <li>Частота компрессий 100/мин; исключить сдавление пальцами во избежание перфорации миокарда</li>
          <li>Одноручный метод: ладонь охватывает сердце сзади, большой палец спереди</li>
          <li>Контроль эффективности по пульсовой волне на сонных артериях и капнографии</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- Posterolateral thoracotomy -->
  <div class="stitle">Заднебоковая торакотомия — доступ к легким, трахее и нисходящей аорте</div>
  <div class="inj-card">
    <div class="inj-head"><h3>Заднебоковая торакотомия (Posterolateral Thoracotomy)</h3><span class="urgency urg-u">ПЛАНОВЫЙ И СРОЧНЫЙ ХИРУРГИЧЕСКИЙ ДОСТУП</span></div>
    <div class="inj-body">
      <div class="inj-col">
        <div class="inj-col-lbl">Показания</div>
        <ul>
          <li>Массивный гемоторакс, не купируемый дренированием</li>
          <li>Персистирующий разрыв трахеобронхиального дерева с массивным сбросом воздуха</li>
          <li>Травматический разрыв пищевода</li>
          <li>Открытая резекция / протезирование нисходящей грудной аорты</li>
          <li>Свернувшийся гемоторакс, плевральная эмпиема (при неэффективности ВАТС)</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Положение и доступ</div>
        <ul>
          <li>Положение на здоровом боку под углом 90°; валик под грудную клетку; рука отведена кпереди</li>
          <li>Разрез огибает угол лопатки на 2–3 см книзу: от среднеподмышечной линии до паравертебральной</li>
          <li>Уровень: 4-е м/р (аорта, дуга, левый бронх), 5–6-е м/р (легкие, пищевод, диафрагма)</li>
          <li>Пересечение широчайшей мышцы спины и передней зубчатой мышцы</li>
          <li>Раздельная интубация двухпросветной трубкой (однолегочная вентиляция)</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Хирургия паренхимы легкого</div>
        <ul>
          <li><strong>Трактотомия (Tractotomy):</strong> Рассечение паренхимы линейным степлером вдоль раневого канала → прошивание кровоточащих сосудов и бронхов под контролем зрения</li>
          <li><strong>Атипичная резекция:</strong> Сшивающими аппаратами при краевых ранениях</li>
          <li><strong>Анатомическая лобэктомия:</strong> При обширном размозжении доли или повреждении долевого бронха</li>
          <li><strong>Маневр Мэттокса (Hilar Twist):</strong> Перекручивание корня легкого на 180° для временного тотального гемостаза</li>
        </ul>
      </div>
      <div class="inj-col">
        <div class="inj-col-lbl">Этапы операции на аорте</div>
        <ul>
          <li>Идентификация перешейка аорты кзади от левой легочной артерии</li>
          <li>Проксимальный сосудистый контроль: аорта между левой общей сонной и левой подключичной артериями</li>
          <li>Дистальный сосудистый контроль: нисходящая аорта дистальнее зоны разрыва</li>
          <li>Подключение левожелудочкового обхода (LHB): канюляция левой легочной вены и нисходящей аорты / бедренной артерии</li>
          <li>Протезирование аорты синтетическим дакроновым протезом (Dacron)</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- Pericardiocentesis -->
  <div class="stitle">Перикардиоцентез и перикардиальное окно</div>
  <div class="duel">
    <div class="duel-a">
      <div class="duel-la">Экстренный пункционный перикардиоцентез</div>
      <ol class="steps">
        <li>Укладка: на спине с приподнятым головным концом на 30–45° (скопление крови в нижнем синусе)</li>
        <li>Точка пункции: угол между мечевидным отростком и левой реберной дугой (подмечевидная точка Ларрея)</li>
        <li>Игла 18G длиною 8–12 см со шприцем; угол наклона 45° к плоскости кожи в направлении левого плеча</li>
        <li>Постоянная аспирация шприцем при продвижении иглы вглубь под контролем УЗИ</li>
        <li>ЭКГ-мониторинг: элевация ST или желудочковая экстрасистолия свидетельствуют о контакте с миокардом → подтянуть иглу на 5 мм назад</li>
        <li>Эвакуация жидкой несвертывающейся крови (дефибринированная кровь из полости перикарда)</li>
        <li>Установка проводника по Сельдингеру и замена иглы на катетер типа pigtail для продленной декомпрессии</li>
      </ol>
      <div class="box box-o" style="margin-top:10px"><strong>Клинический факт:</strong> Эвакуация даже 30–50 мл крови при острой тампонаде снижает внутриперикардиальное давление и восстанавливает ударный объем сердца, позволяя довезти пациента до операционной.</div>
    </div>
    <div class="duel-mid"><div class="duel-mid-dot"></div><div class="duel-mid-lbl">ПЕРИКАРД</div><div class="duel-mid-dot"></div></div>
    <div class="duel-b">
      <div class="duel-lb">Хирургическое перикардиальное окно</div>
      <ul>
        <li><strong>Показания:</strong> Сомнительные данные eFAST у гемодинамически стабильного пациента при ранении в «кардиоторакальной проекции» (cardiac box); рецидивирующий гемоперикард</li>
        <li><strong>Подмечевидное перикардиальное окно (Subxiphoid window — Золотой стандарт):</strong> Разрез 5 см по белой линии живота книзу от мечевидного отростка; ретракция мечевидного отростка кверху; пальпация сухожильного центра диафрагмы и перикарда; иссечение окна 2×2 см</li>
        <li><strong>Торакоскопическое (ВАТС) окно:</strong> Камера в 5-м м/р слева; эндоножницами иссекается окно кпереди от диафрагмального нерва</li>
        <li><strong>Оценка отделяемого:</strong> Серозная прозрачная жидкость — норма; сгустки или свежая кровь — подтверждение ранения сердца</li>
      </ul>
      <div class="box box-r" style="margin-top:10px"><strong>Правило конверсии:</strong> При обнаружении крови в перикардиальном окне у пациента с проникающей травмой — <strong>немедленный переход на срединную стернотомию!</strong> Операционная бригада должна быть полностью готова к стернотомии до начала создания окна.</div>
    </div>
  </div>

  <!-- SVG: Cardiac wound repair decision -->
  <div class="stitle">Алгоритм принятия решений при ранении сердца</div>
  <div class="algo-wrap">
    <svg viewBox="0 0 820 440" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:820px;display:block;margin:0 auto">
      <defs>
        <marker id="a4" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#8a7060"/></marker>
        <marker id="a4r" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#e84040"/></marker>
        <marker id="a4t" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#2ab89a"/></marker>
      </defs>
      <!-- Entry -->
      <rect x="280" y="10" width="260" height="36" rx="10" fill="rgba(232,64,64,0.18)" stroke="#e84040" stroke-width="1.5"/>
      <text x="410" y="32" text-anchor="middle" fill="#ff7070" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ОБНАРУЖЕНО РАНЕНИЕ СЕРДЦА</text>
      <!-- Haemorrhage control -->
      <line x1="410" y1="46" x2="410" y2="72" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a4)"/>
      <rect x="240" y="72" width="340" height="36" rx="10" fill="rgba(232,120,48,0.15)" stroke="#e87830" stroke-width="1.5"/>
      <text x="410" y="88" text-anchor="middle" fill="#ffaa60" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ЭКСТРЕННЫЙ ВРЕМЕННЫЙ ГЕМОСТАЗ</text>
      <text x="410" y="102" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">Пальцевое прижатие → Баллон Фолея → Кожные скобы</text>
      <!-- Diamond: CPB needed? -->
      <line x1="410" y1="108" x2="410" y2="138" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a4)"/>
      <polygon points="410,138 520,178 410,218 300,178" fill="rgba(232,192,80,0.12)" stroke="#e8c050" stroke-width="1.5"/>
      <text x="410" y="174" text-anchor="middle" fill="#e8c050" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">Требуется ИК (CPB)?</text>
      <text x="410" y="190" text-anchor="middle" fill="#8a7060" font-size="9.5" font-family="IBM Plex Sans,sans-serif">(клапаны, перегородка, коронары)</text>
      <!-- NO branch: direct repair -->
      <line x1="300" y1="178" x2="190" y2="178" stroke="#2ab89a" stroke-width="1.5" marker-end="url(#a4t)"/>
      <text x="245" y="172" fill="#2ab89a" font-size="10" font-weight="700" font-family="IBM Plex Sans,sans-serif">НЕТ</text>
      <rect x="20" y="158" width="168" height="40" rx="10" fill="rgba(42,184,154,0.12)" stroke="#2ab89a" stroke-width="1.5"/>
      <text x="104" y="177" text-anchor="middle" fill="#2ab89a" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">Прямой шов миокарда</text>
      <text x="104" y="192" text-anchor="middle" fill="#8a7060" font-size="9.5" font-family="IBM Plex Sans,sans-serif">Без ИК (off-pump); швы на прокладках</text>
      <!-- YES branch: CPB -->
      <line x1="520" y1="178" x2="635" y2="178" stroke="#e84040" stroke-width="1.5" marker-end="url(#a4r)"/>
      <text x="575" y="172" fill="#e84040" font-size="10" font-weight="700" font-family="IBM Plex Sans,sans-serif">ДА</text>
      <rect x="635" y="154" width="168" height="48" rx="10" fill="rgba(232,64,64,0.12)" stroke="#e84040" stroke-width="1.5"/>
      <text x="719" y="174" text-anchor="middle" fill="#ff7070" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">Подключение ИК</text>
      <text x="719" y="189" text-anchor="middle" fill="#8a7060" font-size="9.5" font-family="IBM Plex Sans,sans-serif">Канюляция аорты и ПП</text>
      <text x="719" y="201" text-anchor="middle" fill="#8a7060" font-size="9.5" font-family="IBM Plex Sans,sans-serif">Кардиоплегия + остановка сердца</text>
      <!-- Converge -->
      <line x1="104" y1="198" x2="104" y2="280" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="719" y1="202" x2="719" y2="280" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="104" y1="280" x2="719" y2="280" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="410" y1="280" x2="410" y2="300" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a4)"/>
      <rect x="250" y="300" width="320" height="40" rx="10" fill="rgba(232,192,80,0.12)" stroke="#e8c050" stroke-width="1.5"/>
      <text x="410" y="319" text-anchor="middle" fill="#e8c050" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">РЕВИЗИЯ НА СОПУТСТВУЮЩИЕ ПОВРЕЖДЕНИЯ</text>
      <text x="410" y="333" text-anchor="middle" fill="#8a7060" font-size="9.5" font-family="IBM Plex Sans,sans-serif">Коронары · Перегородка (ДМЖП) · Клапаны · Задняя стенка</text>
      <line x1="410" y1="340" x2="410" y2="362" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a4)"/>
      <rect x="240" y="362" width="340" height="60" rx="10" fill="rgba(144,96,212,0.12)" stroke="#9060d4" stroke-width="1.5"/>
      <text x="410" y="382" text-anchor="middle" fill="#b890f8" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">ОКОНЧАТЕЛЬНЫЙ ГЕМОСТАЗ И ВЫХОД ИЗ ИК</text>
      <text x="410" y="397" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">ЭхоКГ-контроль · Гемостаз · Ушивание грудины</text>
      <text x="410" y="413" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">или Временное закрытие грудной клетки (Damage Control)</text>
    </svg>
  </div>

  <!-- Chest tube SVG algorithm -->
  <div class="stitle">Алгоритм принятия решений при дренировании плевральной полости</div>
  <div class="algo-wrap">
    <svg viewBox="0 0 820 380" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:820px;display:block;margin:0 auto">
      <defs>
        <marker id="a5" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#8a7060"/></marker>
        <marker id="a5r" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#e84040"/></marker>
        <marker id="a5t" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#2ab89a"/></marker>
        <marker id="a5o" markerWidth="8" markerHeight="8" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#e87830"/></marker>
      </defs>
      <!-- Entry -->
      <rect x="270" y="10" width="280" height="38" rx="10" fill="rgba(232,120,48,0.15)" stroke="#e87830" stroke-width="1.5"/>
      <text x="410" y="33" text-anchor="middle" fill="#ffaa60" font-size="12" font-weight="700" font-family="IBM Plex Sans,sans-serif">ДРЕНИРОВАНИЕ ПЛЕВРАЛЬНОЙ ПОЛОСТИ</text>
      <!-- Record initial output -->
      <line x1="410" y1="48" x2="410" y2="74" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a5)"/>
      <rect x="250" y="74" width="320" height="34" rx="10" fill="rgba(232,192,80,0.1)" stroke="#e8c050" stroke-width="1.5"/>
      <text x="410" y="91" text-anchor="middle" fill="#e8c050" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">Фиксация исходного объема + почасовой дебит</text>
      <text x="410" y="104" text-anchor="middle" fill="#8a7060" font-size="9.5" font-family="IBM Plex Sans,sans-serif">Оценка сброса воздуха: отсутствует / малый / умеренный / массивный</text>
      <!-- Branch decision -->
      <line x1="410" y1="108" x2="410" y2="136" stroke="#8a7060" stroke-width="1.5"/>
      <line x1="130" y1="136" x2="690" y2="136" stroke="#8a7060" stroke-width="1.5"/>
      <!-- Branch 1: >1500 -->
      <line x1="130" y1="136" x2="130" y2="158" stroke="#e84040" stroke-width="1.5" marker-end="url(#a5r)"/>
      <rect x="20" y="158" width="220" height="46" rx="10" fill="rgba(232,64,64,0.13)" stroke="#e84040" stroke-width="1.5"/>
      <text x="130" y="177" text-anchor="middle" fill="#ff7070" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">Одномоментно &gt;1500 мл</text>
      <text x="130" y="194" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">→ Экстренная торакотомия</text>
      <!-- Branch 2: 200 mL/h -->
      <line x1="320" y1="136" x2="320" y2="158" stroke="#e84040" stroke-width="1.5" marker-end="url(#a5r)"/>
      <rect x="230" y="158" width="180" height="46" rx="10" fill="rgba(232,64,64,0.1)" stroke="#e84040" stroke-width="1.2"/>
      <text x="320" y="177" text-anchor="middle" fill="#ff7070" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">&gt;200 мл/ч за 2–4 ч</text>
      <text x="320" y="194" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">→ Хирургическое кровотечение</text>
      <!-- Branch 3: persistent air leak -->
      <line x1="500" y1="136" x2="500" y2="158" stroke="#e87830" stroke-width="1.5" marker-end="url(#a5o)"/>
      <rect x="415" y="158" width="170" height="46" rx="10" fill="rgba(232,120,48,0.1)" stroke="#e87830" stroke-width="1.2"/>
      <text x="500" y="177" text-anchor="middle" fill="#ffaa60" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">Сброс воздуха &gt;24–48 ч</text>
      <text x="500" y="194" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">→ Бронхоскопия · ВАТС</text>
      <!-- Branch 4: clotted -->
      <line x1="690" y1="136" x2="690" y2="158" stroke="#2ab89a" stroke-width="1.5" marker-end="url(#a5t)"/>
      <rect x="600" y="158" width="200" height="46" rx="10" fill="rgba(42,184,154,0.1)" stroke="#2ab89a" stroke-width="1.2"/>
      <text x="700" y="177" text-anchor="middle" fill="#2ab89a" font-size="11" font-weight="700" font-family="IBM Plex Sans,sans-serif">Свернувшийся гемоторакс</text>
      <text x="700" y="194" text-anchor="middle" fill="#8a7060" font-size="10" font-family="IBM Plex Sans,sans-serif">→ Введение tPA или ВАТС</text>
      <!-- Converge: no surgical criteria -->
      <line x1="130" y1="204" x2="130" y2="290" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="320" y1="204" x2="320" y2="290" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="500" y1="204" x2="500" y2="290" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="700" y1="204" x2="700" y2="290" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="130" y1="290" x2="700" y2="290" stroke="#8a7060" stroke-width="1" stroke-dasharray="3,2"/>
      <line x1="410" y1="290" x2="410" y2="310" stroke="#8a7060" stroke-width="1.5" marker-end="url(#a5)"/>
      <rect x="230" y="310" width="360" height="38" rx="10" fill="rgba(42,184,154,0.1)" stroke="#2ab89a" stroke-width="1.5"/>
      <text x="410" y="328" text-anchor="middle" fill="#2ab89a" font-size="11.5" font-weight="700" font-family="IBM Plex Sans,sans-serif">Хирургические показания отсутствуют</text>
      <text x="410" y="343" text-anchor="middle" fill="#8a7060" font-size="9.5" font-family="IBM Plex Sans,sans-serif">Наблюдение · Ежедневный рентген · Удаление при &lt;150 мл/сут и без сброса газа</text>
    </svg>
  </div>

  <div class="footnote">
    Хирургические протоколы разработаны на основе: Mattox: Trauma (8th ed.) · Cohn: Cardiac Surgery in the Adult (5th ed.) · Sabiston &amp; Spencer: Surgery of the Chest (9th ed.) · Рекомендации профильных обществ сердечно-сосудистых хирургов и травматологов РФ (ФАР, АССХ, РОХ).<br><br>
    <strong>Данное интерактивное пособие предназначено исключительно для врачей и клинического обучения. Все оперативные вмешательства требуют соответствующей квалификации и строгого соблюдения клинических стандартов.</strong><br><br>
    Кардиоторакальное клиническое образование · StarleyBy · 2025
  </div>
</section>

</main>

<script>
// ── TAB SWITCHING ──
const tabs = document.querySelectorAll('.tab');
const nbs  = document.querySelectorAll('.nb');
function gt(i, b) {
  tabs.forEach(t => t.classList.remove('active'));
  nbs.forEach(n => n.classList.remove('active'));
  tabs[i].classList.add('active');
  b.classList.add('active');
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

// ── SHOCK INDEX ──
function calcSI() {
  const hr  = parseFloat(document.getElementById('si-hr').value);
  const sbp = parseFloat(document.getElementById('si-sbp').value);
  if (!hr || !sbp || sbp === 0) return;
  const si = (hr / sbp).toFixed(2);
  const r = document.getElementById('si-result');
  const v = document.getElementById('si-val');
  const i = document.getElementById('si-interp');
  r.classList.add('show');
  v.textContent = si;
  if (si < 0.6) {
    v.style.color='var(--green)';
    i.innerHTML='<strong style="color:var(--green)">Норма (ШИ &lt;0,6).</strong> Гемодинамически стабилен. Экстренной потребности в трансфузии нет.';
  } else if (si < 1.0) {
    v.style.color='var(--gold)';
    i.innerHTML='<strong style="color:var(--gold)">Пограничное значение (0,6–0,9).</strong> Тщательный динамический мониторинг. Повторная оценка после адекватной аналгезии и ревизии источников кровотечения.';
  } else if (si < 1.4) {
    v.style.color='var(--ora-l)';
    i.innerHTML='<strong style="color:var(--ora-l)">Умеренно повышен (ШИ 1,0–1,3).</strong> Высокая вероятность клинически значимой кровопотери (&gt;1,5 л). Мобилизовать травма-бригаду; подготовить Протокол массивной трансфузии (ПМТ).';
  } else {
    v.style.color='var(--red-l)';
    i.innerHTML='<strong style="color:var(--red-l)">Критический уровень (ШИ ≥1,4).</strong> Тяжелый декомпенсированный шок (потеря &gt;30–40% ОЦК). Немедленная активация ПМТ (1:1:1), экстренная подача в операционную. Допустима пермиссивная гипотензия до хирургического гемостаза.';
  }
}

// ── RTS ──
function calcRTS() {
  const gcs = parseInt(document.getElementById('rts-gcs').value);
  const sbp = parseInt(document.getElementById('rts-sbp').value);
  const rr  = parseInt(document.getElementById('rts-rr').value);
  const rts = (0.9368*gcs + 0.7326*sbp + 0.2908*rr).toFixed(2);
  const r = document.getElementById('rts-result');
  const v = document.getElementById('rts-val');
  const i = document.getElementById('rts-interp');
  r.classList.add('show');
  v.textContent = rts;
  if (rts >= 10) {
    v.style.color='var(--green)';
    i.innerHTML='<strong style="color:var(--green)">Благоприятный прогноз.</strong> Расчетная вероятность выживания &gt;90%. Стандартный клинический мониторинг.';
  } else if (rts >= 7) {
    v.style.color='var(--gold)';
    i.innerHTML='<strong style="color:var(--gold)">Травма умеренной тяжести.</strong> Вероятность выживания 50–90%. Обязательное привлечение травматологической бригады; непрерывный мониторинг в палате интенсивной терапии.';
  } else if (rts >= 4) {
    v.style.color='var(--ora-l)';
    i.innerHTML='<strong style="color:var(--ora-l)">Тяжелая политравма.</strong> Вероятность выживания 20–50%. Показана госпитализация в ОРИТ; экстренная хирургическая оценка и реанимационные мероприятия.';
  } else {
    v.style.color='var(--red-l)';
    i.innerHTML='<strong style="color:var(--red-l)">Критическое состояние.</strong> Вероятность выживания &lt;20%. Показаны неотложные жизнеспасающие вмешательства (Damage Control Surgery).';
  }
}

// ── ABC SCORE ──
function calcABC() {
  const pen  = parseInt(document.getElementById('abc-pen').value);
  const sbp  = parseInt(document.getElementById('abc-sbp').value);
  const hr   = parseInt(document.getElementById('abc-hr').value);
  const fast = parseInt(document.getElementById('abc-fast').value);
  const score = pen + sbp + hr + fast;
  const r = document.getElementById('abc-result');
  const v = document.getElementById('abc-val');
  const i = document.getElementById('abc-interp');
  r.classList.add('show');
  v.textContent = score + ' / 4';
  if (score <= 1) {
    v.style.color='var(--green)';
    i.innerHTML='<strong style="color:var(--green)">Низкий риск (0–1 балл).</strong> Потребность в массивной трансфузии маловероятна (~1–10%). Стандартная инфузионная терапия, лабораторный мониторинг.';
  } else if (score === 2) {
    v.style.color='var(--gold)';
    i.innerHTML='<strong style="color:var(--gold)">Промежуточный риск (2 балла).</strong> Вероятность потребности в массивной трансфузии ~41%. Подготовка ПМТ; срочный заказ и фенотипирование компонентов крови, контроль коагулограммы.';
  } else {
    v.style.color='var(--red-l)';
    i.innerHTML='<strong style="color:var(--red-l)">Высокий риск (3–4 балла).</strong> Массивная трансфузия высоковероятна (~71–100%). Немедленная активация Протокола массивной трансфузии (1:1:1), экстренная операционная.';
  }
}

// ── HAEMOTHORAX TRACKER ──
function calcHX() {
  const init = parseFloat(document.getElementById('hx-init').value) || 0;
  const rate = parseFloat(document.getElementById('hx-rate').value) || 0;
  const time = parseFloat(document.getElementById('hx-time').value) || 0;
  const r = document.getElementById('hx-result');
  const v = document.getElementById('hx-val');
  const interp = document.getElementById('hx-interp');
  r.classList.add('show');
  let rec = '';
  if (init >= 1500) {
    v.textContent = 'ХИРУРГИЧЕСКИЕ ПОКАЗАНИЯ'; v.style.color='var(--red-l)';
    rec = '<strong style="color:var(--red-l)">Экстренное хирургическое вмешательство.</strong> Одномоментное дренирование ≥1500 мл крови соответствует порогу массивного гемоторакса. Срочно подать пациента в операционную; выбор доступа (срединная стернотомия или переднебоковая/заднебоковая торакотомия) на основе предполагаемого источника.';
  } else if (rate >= 200 && time >= 2) {
    v.textContent = 'ХИРУРГИЧЕСКИЕ ПОКАЗАНИЯ'; v.style.color='var(--red-l)';
    rec = '<strong style="color:var(--red-l)">Критерий продолжающегося кровотечения выполнен.</strong> Темп сброса крови по дренажу ≥200 мл/ч на протяжении ≥2 часов. Продолжающееся артериальное кровотечение (межреберные, внутренние грудные артерии или сосуды легкого). Показана экстренная торакотомия.';
  } else if (rate >= 150 || init >= 1000) {
    v.textContent = 'УГЛУБЛЕННОЕ НАБЛЮДЕНИЕ'; v.style.color='var(--ora-l)';
    rec = '<strong style="color:var(--ora-l)">Высокий риск перехода порога.</strong> Показатели приближаются к хирургическим критериям. Повторная оценка через 30 минут. Подготовить операционную, оповестить хирургическую бригаду и отделение переливания крови.';
  } else {
    v.textContent = 'ДИНАМИЧЕСКИЙ КОНТРОЛЬ'; v.style.color='var(--green)';
    rec = '<strong style="color:var(--green)">Ниже порога хирургических показаний.</strong> Продолжать дренирование плевральной полости с почасовым учетом дебита. Контрольная рентгенография ОГК для подтверждения расправления легкого. Динамический контроль гемоглобина и гемодинамики.';
  }
  interp.innerHTML = rec;
}

// ── DECISION ASSISTANT STATE ──
const da_state = {};
function sel(el, group, val) {
  document.querySelectorAll(`[onclick*="'${group}'"]`).forEach(x => x.classList.remove('sel'));
  el.classList.add('sel');
  da_state[group] = val;
}

// ── PENETRATING CARDIAC TRAUMA ──
function decidePCT() {
  const mech = da_state['pct-mech'] || '';
  const hd   = da_state['pct-hd'] || '';
  const fast = da_state['pct-fast'] || '';
  const cpr  = da_state['pct-cpr'] || '';
  const out  = document.getElementById('pct-output');
  const action = document.getElementById('pct-action');
  const approach = document.getElementById('pct-approach');
  const steps = document.getElementById('pct-steps');
  out.classList.add('show');

  if (hd === 'arrest' && cpr === 'gt15') {
    action.innerHTML = '⛔ Реанимация бесперспективна (Futile)'; action.className = 'da-out-val urgent';
    approach.innerHTML = 'Длительность СЛР &gt;15 минут при проникающей травме без признаков жизни — вероятность выживания составляет &lt;1%. Рассмотреть прекращение реанимационных мероприятий в соответствии с протоколами.';
    steps.innerHTML = 'Коллегиальное решение с дежурной бригадой. Констатация биологической смерти. Документирование.';
  } else if (hd === 'arrest' || (hd === 'unstable' && fast === 'pos')) {
    const limit = cpr === 'lt15' ? 'СЛР &lt;15 мин — окно потенциального выживания' : 'оценить признаки жизни';
    action.innerHTML = '🔴 Экстренная реанимационная торакотомия (ERT) на месте (шоковый зал / ОРИТ)'; action.className = 'da-out-val urgent';
    approach.innerHTML = 'Левосторонняя переднебоковая торакотомия в 4–5-м межреберье. ' + limit + '. Необходимы признаки жизни (зрачковые реакции, дыхательные движения, электрическая активность миокарда).';
    steps.innerHTML = '1. Вскрытие перикарда кпереди от левого диафрагмального нерва<br>2. Быстрая эвакуация гемоперикарда и сгустков<br>3. Пальцевой гемостаз → баллон Фолея → П-образные швы Prolene 2-0 на прокладках<br>4. Прямой массаж сердца двумя руками со скоростью 100/мин<br>5. Зажим на нисходящую аорту для перфузии мозга и коронаров<br>6. Прямая дефибрилляция ложками 20 Дж при фибрилляции желудочков';
  } else if (hd === 'unstable') {
    action.innerHTML = '🟠 Немедленная подача в операционную — Срединная стернотомия'; action.className = 'da-out-val caution';
    approach.innerHTML = 'Гемодинамически нестабилен, но без остановки кровообращения. Экстренная транспортировка в развернутую операционную. Срединная стернотомия обеспечивает оптимальный доступ ко всем камерам сердца и сосудам.';
    steps.innerHTML = '1. Диагностическое подмечевидное окно (при сомнениях в диагнозе)<br>2. Продольная срединная стернотомия<br>3. Готовность аппарата ИК (на случай сложного разрыва / вовлечения клапанов)<br>4. Гемостаз под прямым визуальным контролем';
  } else if (fast === 'pos' || fast === 'unk') {
    action.innerHTML = '🟡 Срочная операционная — Контролируемая стернотомия'; action.className = 'da-out-val caution';
    approach.innerHTML = fast === 'pos' ? 'Положительный eFAST при стабильной гемодинамике — гемоперикард верифицирован. Подача в операционную для срединной стернотомии и ревизии.' : 'Сомнительный eFAST при проникающем ранении в области проекции сердца («cardiac box») — высокая настороженность. Подмечевидное окно в операционной с готовностью к немедленной стернотомии.';
    steps.innerHTML = '1. Срочная транспортировка в операционную без задержек на КТ<br>2. Перикардиальное окно (при сомнениях)<br>3. Стернотомия и окончательный шов<br>4. Мониторинг в ОРИТ; контрольная ЭхоКГ';
  } else {
    action.innerHTML = '🟢 Динамическое наблюдение + серийный eFAST'; action.className = 'da-out-val safe';
    approach.innerHTML = 'Отрицательный eFAST + стабильная гемодинамика. Низкая вероятность ранения сердца. Динамическое наблюдение в условиях реанимации.';
    steps.innerHTML = 'Повторный eFAST каждые 15–30 минут в течение первых 2 часов. При малейшем ухудшении гемодинамики — экстренная хирургическая ревизия. КТ ОГК с контрастированием при стабильности для исключения повреждения сосудов средостения.';
  }
}

// ── THORACIC TRAUMA TRIAGE ──
function decideTT() {
  const mech = da_state['tt-mech'] || '';
  const hd   = da_state['tt-hd'] || '';
  const fast = da_state['tt-fast'] || '';
  const ct   = da_state['tt-ct'] || '';
  const out  = document.getElementById('tt-output');
  const action = document.getElementById('tt-action');
  const interventions = document.getElementById('tt-interventions');
  const disposition = document.getElementById('tt-disposition');
  out.classList.add('show');

  if (hd === 'arrest') {
    action.innerHTML = '🔴 ЭКСТРЕННАЯ РЕАНИМАЦИОННАЯ ТОРАКОТОМИЯ (ERT)'; action.className = 'da-out-val urgent';
    interventions.innerHTML = 'Немедленная двусторонняя пальцевая торакостомия. Левосторонняя переднебоковая торакотомия при проникающей травме с СЛР &lt;15 мин или тупой травме с СЛР &lt;5 мин при наличии устранимой патологии.';
    disposition.innerHTML = 'Экстренная операционная при достижении ROSC. Бригада торакальных/кардиохирургов у стола. Готовность препаратов крови.';
  } else if (fast === 'tampo' || (fast === 'tampo' && hd === 'unstable')) {
    action.innerHTML = '🔴 ТАМПОНАДА СЕРДЦА — Экстренное жизнеспасающее вмешательство'; action.className = 'da-out-val urgent';
    interventions.innerHTML = 'Перикардиоцентез подмечевидным доступом под контролем УЗИ. При проникающем ранении — немедленная подача в операционную (не задерживать на пункцию). Избегать ИВЛ с высоким давлением до дренирования.';
    disposition.innerHTML = 'Экстренная операционная: стернотомия (проникающее ранение) или перикардиоцентез с последующей КТА и ревизией (тупая травма).';
  } else if (fast === 'ptx' && hd === 'unstable') {
    action.innerHTML = '🔴 НАПРЯЖЕННЫЙ ПНЕВМОТОРАКС — Немедленная декомпрессия'; action.className = 'da-out-val urgent';
    interventions.innerHTML = 'Игольная декомпрессия во 2-м м/р по среднеключичной линии СЕЙЧАС ЖЕ. Затем установка толстого плеврального дренажа (5-е м/р по передней подмышечной линии). Не ждать рентгенографии ОГК!';
    disposition.innerHTML = 'ОРИТ / противошоковая палата после дренирования. Контрольный рентген ОГК. При сохранении сброса воздуха — подозрение на разрыв бронха.';
  } else if (ct === 'massive' || (fast === 'hx' && hd === 'unstable')) {
    action.innerHTML = '🟠 МАССИВНЫЙ ГЕМОТОРАКС — Достигнут хирургический порог'; action.className = 'da-out-val caution';
    interventions.innerHTML = 'Дренирование плевральной полости толстой трубкой 32–36 Fr. Активация Протокола массивной трансфузии (1:1:1). Экстренное оповещение операционной.';
    disposition.innerHTML = ct === 'massive' ? 'Экстренная операционная — торакотомия / стернотомия.' : 'Дренирование → почасовой контроль дебита → операция при критериях &gt;200 мл/ч.';
  } else if (hd === 'stable' && (fast === 'normal' || fast === 'ptx') && (ct === 'none' || ct === 'lt500')) {
    if (mech === 'blunt') {
      action.innerHTML = '🟡 Стабильное состояние — Лучевая диагностика и мониторинг'; action.className = 'da-out-val caution';
      interventions.innerHTML = 'ЭКГ, уровень тропонинов, рентген ОГК. КТ ОГК с контрастом при высокоэнергетическом механизме (децелерация, перелом грудины, множественные переломы ребер). Дренирование при ПТ &gt;2 см или одышке.';
      disposition.innerHTML = 'Палата интенсивной терапии или профильное отделение в зависимости от сопутствующих повреждений. Серийный контроль.';
    } else {
      action.innerHTML = '🟡 Проникающее ранение — Тактика под контролем eFAST'; action.className = 'da-out-val caution';
      interventions.innerHTML = 'Повторный eFAST через 15–30 минут. КТ ОГК при стойкой гемодинамической стабильности. Перикардиальное окно при ранении около проекции сердца.';
      disposition.innerHTML = 'Операционная при любых положительных находках. Кардиореанимация при выборе консервативно-выжидательной тактики.';
    }
  } else {
    action.innerHTML = '🟢 Стабилен — Стандартный диагностический комплекс'; action.className = 'da-out-val safe';
    interventions.innerHTML = 'Обзорный рентген ОГК, ЭКГ, eFAST. Периферический венозный доступ. Мультимодальная аналгезия. Динамический мониторинг витальных функций.';
    disposition.innerHTML = 'Хирургическое отделение или палата наблюдения. Повторный осмотр через 2 часа.';
  }
}
</script>
</body>
</html>
"""

output_path = r"books_ru/cheatsheets/atls.html"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Successfully generated {output_path} with length {len(html_content)} characters.")
