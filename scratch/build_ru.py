# -*- coding: utf-8 -*-
"""
Script to generate the academic Russian version of steroids.html
"""

ru_html = """<!DOCTYPE html>
<html lang="ru">
<head>
<!--
metadata:
  title: "Системная терапия кортикостероидами в кардиохирургии и интенсивной терапии"
  tags: [corticosteroids, steroids, pharmacology, cardiac surgery, icu, shock, adrenal insufficiency, tapering]
  visible: true
-->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Системная терапия кортикостероидами | Клиническая поддержка решений</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#080f1a;--bg2:#0d1826;--bg3:#111f30;--bg4:#162438;
  --rim:rgba(255,255,255,.07);
  --text:#d8e8f8;--muted:#6a88a8;--dim:#3a5068;
  --cyan:#00c8e0;--cyan-d:rgba(0,200,224,.12);--cyan-b:rgba(0,200,224,.25);
  --red:#f05060;--red-d:rgba(240,80,96,.13);
  --blue:#4090f0;--blue-d:rgba(64,144,240,.13);
  --green:#30c880;--green-d:rgba(48,200,128,.12);
  --amber:#f0a030;--amber-d:rgba(240,160,48,.13);
  --purple:#a060f0;--purple-d:rgba(160,96,240,.13);
  --mono:'Space Mono',Consolas,monospace;--sans:'Space Grotesk',system-ui,-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
  --r:12px;--r2:20px;
}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--text);font-family:var(--sans);font-size:14px;line-height:1.65;overflow-x:hidden;min-height:100vh}
::selection{background:rgba(0,200,224,.3)}

.hdr{background:linear-gradient(135deg,#060d18 0%,#0a1830 55%,#0d2040 100%);border-bottom:1px solid var(--rim);padding:20px 20px 16px;text-align:center;position:relative;overflow:hidden}
.hdr::before{content:'';position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 50% -10%,rgba(0,200,224,.18) 0%,transparent 65%);pointer-events:none}
.hdr-title{font-family:var(--mono);font-size:19px;font-weight:700;letter-spacing:.05em;color:var(--cyan);text-shadow:0 0 28px rgba(0,200,224,.4);position:relative}
.hdr-title span{color:var(--text);opacity:.7}
.hdr-sub{font-size:12.5px;color:var(--muted);margin-top:5px;position:relative}
.hdr-badges{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin-top:10px;position:relative}
.hdr-bdg{font-size:10.5px;font-weight:600;padding:3px 11px;border-radius:20px;letter-spacing:.03em}
.hdr-bdg-c{background:var(--cyan-d);color:var(--cyan);border:1px solid var(--cyan-b)}
.hdr-bdg-r{background:var(--red-d);color:var(--red);border:1px solid rgba(240,80,96,.25)}
.hdr-bdg-g{background:var(--green-d);color:var(--green);border:1px solid rgba(48,200,128,.25)}
.hdr-bdg-a{background:var(--amber-d);color:var(--amber);border:1px solid rgba(240,160,48,.25)}
.hdr-bdg-p{background:var(--purple-d);color:var(--purple);border:1px solid rgba(160,96,240,.25)}

.tab-grid-wrap{background:var(--bg2);border-bottom:1px solid var(--rim);padding:10px 14px;position:sticky;top:0;z-index:200}
.tab-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;max-width:900px;margin:0 auto}
.tg{display:flex;flex-direction:column;align-items:center;gap:3px;background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:8px 4px 6px;cursor:pointer;transition:all .16s;font-family:inherit}
.tg:hover{border-color:var(--cyan-b);background:var(--cyan-d)}
.tg.active{background:var(--cyan-d);border-color:var(--cyan);box-shadow:0 0 0 1px var(--cyan)}
.tg-icon{font-size:17px;line-height:1}
.tg-lbl{font-size:9.5px;font-weight:600;color:var(--muted);text-align:center;line-height:1.25;letter-spacing:.02em}
.tg.active .tg-lbl{color:var(--cyan)}.tg:hover .tg-lbl{color:var(--text)}

.page{max-width:1100px;margin:0 auto;padding:20px 18px 60px}
.tab{display:none}.tab.active{display:block}

.sh{margin-bottom:16px}
.sh h2{font-family:var(--mono);font-size:15px;font-weight:700;color:var(--cyan);letter-spacing:.04em;display:flex;align-items:center;gap:9px}
.sh p{color:var(--muted);font-size:12.5px;margin-top:4px}
.stitle{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:22px 0 10px;padding-left:10px;border-left:2px solid var(--cyan)}

.card{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);padding:18px;margin-bottom:14px}
.card h3{font-size:13.5px;font-weight:700;margin-bottom:9px;display:flex;align-items:center;gap:7px}
.card h4{font-size:13px;font-weight:700;color:var(--text);margin:12px 0 5px}
.card p,.card li{color:var(--muted);font-size:13px;line-height:1.65}
.card ul,.card ol{padding-left:17px}.card li{margin-bottom:5px}.card li strong{color:var(--text)}

.g2{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px}
.g3{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.g4{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px}

.box{border-radius:var(--r);padding:11px 14px;margin:10px 0;font-size:13px;line-height:1.6;color:var(--text)}
.box-cyan  {background:var(--cyan-d);border-left:3px solid var(--cyan)}
.box-amber {background:var(--amber-d);border-left:3px solid var(--amber)}
.box-red   {background:var(--red-d);border-left:3px solid var(--red)}
.box-green {background:var(--green-d);border-left:3px solid var(--green)}
.box-purple{background:var(--purple-d);border-left:3px solid var(--purple)}
.box-blue  {background:var(--blue-d);border-left:3px solid var(--blue)}

.tw{overflow-x:auto;margin:14px 0;border-radius:var(--r);border:1px solid var(--rim)}
table{width:100%;border-collapse:collapse;font-size:12.5px}
th{background:var(--bg3);color:var(--cyan);font-family:var(--mono);font-size:11px;font-weight:700;padding:8px 12px;text-align:left;border-bottom:1px solid var(--rim);white-space:nowrap}
td{padding:8px 12px;border-bottom:1px solid rgba(255,255,255,.04);color:var(--muted);vertical-align:top}
tr:last-child td{border-bottom:none}
tr:hover td{background:rgba(255,255,255,.015);color:var(--text)}
.tdv{font-weight:700;color:var(--cyan)}

.bdg{display:inline-block;padding:2px 7px;border-radius:6px;font-size:10.5px;font-weight:600;white-space:nowrap}
.bdg-c{background:var(--cyan-d);color:var(--cyan)}
.bdg-r{background:var(--red-d);color:var(--red)}
.bdg-g{background:var(--green-d);color:var(--green)}
.bdg-a{background:var(--amber-d);color:var(--amber)}
.bdg-p{background:var(--purple-d);color:var(--purple)}
.bdg-b{background:var(--blue-d);color:var(--blue)}

.calc-panel{background:var(--bg2);border:1px solid var(--rim);border-radius:var(--r2);padding:18px;margin-bottom:16px}
.calc-panel h3{font-family:var(--mono);font-size:13.5px;color:var(--cyan);margin-bottom:14px;display:flex;align-items:center;gap:8px}
.calc-row{display:flex;gap:12px;flex-wrap:wrap;align-items:flex-end;margin-bottom:12px}
.calc-field{display:flex;flex-direction:column;gap:5px;flex:1;min-width:140px}
.calc-field label{font-size:11px;color:var(--muted);font-weight:600;letter-spacing:.02em}
.calc-field select,.calc-field input{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:8px 11px;color:var(--text);font-family:inherit;font-size:13px;outline:none;transition:.15s}
.calc-field select:focus,.calc-field input:focus{border-color:var(--cyan)}
.btn-calc{background:var(--cyan);color:#000;border:none;border-radius:var(--r);padding:9px 20px;font-weight:700;font-size:13px;cursor:pointer;font-family:var(--sans);transition:.15s;white-space:nowrap;height:38px;align-self:flex-end}
.btn-calc:hover{background:#5de8f8}
.calc-result{background:var(--bg3);border:1px solid var(--cyan-b);border-radius:var(--r);padding:14px;margin-top:12px;display:none}
.calc-result.active{display:block}
.result-main{font-family:var(--mono);font-size:17px;font-weight:700;color:var(--cyan);margin-bottom:4px}
.result-sub{font-size:12.5px;color:var(--muted);line-height:1.6}
.risk-low{color:var(--green);font-weight:700}
.risk-mid{color:var(--amber);font-weight:700}
.risk-high{color:var(--red);font-weight:700}

.protocol-card{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:14px;margin-bottom:10px}
.protocol-card h4{font-size:13px;font-weight:700;color:var(--cyan);margin-bottom:6px;display:flex;justify-content:space-between;align-items:center}
.protocol-card .regimen{font-family:var(--mono);font-size:12.5px;color:var(--text);background:var(--bg4);border-radius:6px;padding:6px 10px;margin:5px 0}
.protocol-card .evidence{font-size:11px;color:var(--muted);margin-top:5px}
.ev-a{color:var(--green);font-weight:700}.ev-b{color:var(--amber);font-weight:700}.ev-c{color:var(--muted)}

.taper-table{width:100%;font-size:12px;margin-top:10px}
.taper-table th{background:var(--bg4);color:var(--cyan)}
.taper-table td{padding:6px 10px;border-bottom:1px solid rgba(255,255,255,.05)}

.mon-check{color:var(--green);font-size:15px;text-align:center}
.mon-opt{color:var(--amber);font-size:12px;text-align:center}
.footnote{font-size:11px;color:var(--dim);margin-top:20px;line-height:1.6;border-top:1px solid var(--rim);padding-top:10px}

/* Wizard */
.wiz-steps{display:flex;margin-bottom:18px;border-radius:var(--r);overflow:hidden;border:1px solid var(--rim)}
.wiz-step{flex:1;text-align:center;padding:9px 4px;font-size:11px;font-weight:700;font-family:var(--mono);letter-spacing:.03em;color:var(--dim);background:var(--bg3);border-right:1px solid var(--rim);transition:.2s;cursor:pointer}
.wiz-step:last-child{border-right:none}
.wiz-step.active{background:var(--cyan-d);color:var(--cyan)}
.wiz-step.done{background:rgba(48,200,128,.1);color:var(--green)}
.wiz-panel{display:none}.wiz-panel.active{display:block}
.wiz-title{font-family:var(--mono);font-size:13px;font-weight:700;color:var(--cyan);letter-spacing:.04em;margin-bottom:14px;text-transform:uppercase}
.wiz-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:8px;margin-bottom:14px}
.wiz-opt{background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:10px 12px;cursor:pointer;transition:.15s;font-size:12.5px;color:var(--muted)}
.wiz-opt:hover{border-color:var(--cyan-b);background:var(--cyan-d);color:var(--text)}
.wiz-opt.sel{border-color:var(--cyan);background:var(--cyan-d);color:var(--cyan);font-weight:700}
.wiz-opt .opt-icon{font-size:18px;display:block;margin-bottom:4px}
.wiz-opt .opt-label{font-size:12px;font-weight:700;color:inherit;display:block}
.wiz-opt .opt-sub{font-size:10.5px;color:var(--muted);display:block;margin-top:2px}
.wiz-nav{display:flex;gap:8px;margin-top:14px;flex-wrap:wrap;align-items:center}
.btn-wiz-next{background:var(--cyan);color:#000;border:none;border-radius:var(--r);padding:9px 20px;font-weight:700;font-size:13px;cursor:pointer;font-family:var(--sans)}
.btn-wiz-back{background:var(--bg3);color:var(--muted);border:1px solid var(--rim);border-radius:var(--r);padding:9px 20px;font-weight:700;font-size:13px;cursor:pointer;font-family:var(--sans)}
.btn-wiz-next:hover{background:#5de8f8}.btn-wiz-back:hover{color:var(--text)}
.sev-btn{flex:1;min-width:120px;background:var(--bg3);border:1px solid var(--rim);border-radius:var(--r);padding:11px 8px;text-align:center;cursor:pointer;transition:.15s}
.sev-btn:hover{border-color:var(--cyan-b)}.sev-btn.sel{border-color:var(--cyan);background:var(--cyan-d)}
.sev-btn .sev-label{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.04em}
.sev-mild .sev-label{color:var(--green)}.sev-mod .sev-label{color:var(--amber)}
.sev-sev .sev-label{color:var(--red)}.sev-life .sev-label{color:#ff3030}
/* Protocol output */
.proto-result{background:var(--bg3);border:1px solid var(--cyan-b);border-radius:var(--r2);padding:18px;margin-top:10px;display:none}
.proto-result h3{font-family:var(--mono);font-size:13px;color:var(--cyan);letter-spacing:.04em;margin-bottom:12px}
.regimen-block{background:var(--bg);border-left:3px solid var(--cyan);border-radius:0 var(--r) var(--r) 0;padding:10px 14px;margin:8px 0;font-family:var(--mono);font-size:13px;color:var(--text)}
.regimen-block .reg-label{font-size:10px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;margin-bottom:4px}
.ev-pill{display:inline-block;font-size:10px;font-weight:700;padding:2px 8px;border-radius:20px;margin:2px}
.ev-A{background:var(--green-d);color:var(--green)}.ev-B{background:var(--amber-d);color:var(--amber)}.ev-C{background:var(--bg3);color:var(--muted)}
</style>
</head>
<body>

<div class="hdr">
  <div class="hdr-title">СИСТЕМНАЯ ТЕРАПИЯ КОРТИКОСТЕРОИДАМИ <span>/</span> СППР</div>
  <div class="hdr-sub">Клиническая поддержка решений &middot; Пересчет эквивалентных доз &middot; Калькулятор ступенчатой отмены &middot; Риск супрессии оси ГГН &middot; Стресс-дозы периоперационно &middot; Протоколы интенсивной терапии</div>
  <div class="hdr-badges">
    <span class="hdr-bdg hdr-bdg-c">Фармакология</span>
    <span class="hdr-bdg hdr-bdg-a">Калькуляторы</span>
    <span class="hdr-bdg hdr-bdg-g">Клинические протоколы</span>
    <span class="hdr-bdg hdr-bdg-r">Ступенчатая отмена</span>
    <span class="hdr-bdg hdr-bdg-p">Безопасность и мониторинг</span>
  </div>
</div>

<div class="tab-grid-wrap">
  <div class="tab-grid">
    <button class="tg active" onclick="gt(0,this)"><span class="tg-icon">&#128138;</span><span class="tg-lbl">Фармакология и справочник</span></button>
    <button class="tg" onclick="gt(1,this)"><span class="tg-icon">&#128290;</span><span class="tg-lbl">Калькуляторы</span></button>
    <button class="tg" onclick="gt(2,this)"><span class="tg-icon">&#128203;</span><span class="tg-lbl">Клинические протоколы</span></button>
    <button class="tg" onclick="gt(3,this)"><span class="tg-icon">&#128200;</span><span class="tg-lbl">Ступенчатая отмена</span></button>
    <button class="tg" onclick="gt(4,this)"><span class="tg-icon">&#9888;&#65039;</span><span class="tg-lbl">Безопасность и мониторинг</span></button>
  </div>
</div>

<main class="page">

<!-- ════ TAB 0: PHARMACOLOGY ════════════════════════════════════ -->
<section class="tab active" id="t0">
  <div class="sh"><h2>&#128138; Фармакология и справочные данные</h2><p>Фармакология глюкокортикоидных рецепторов, таблица эквивалентности доз, детальные профили препаратов и классификация.</p></div>

  <div class="stitle">Механизм действия</div>
  <div class="g2">
    <div class="card">
      <h3 style="color:var(--cyan)">&#129516; Сигналинг через глюкокортикоидные рецепторы</h3>
      <ul>
        <li><strong>Геномный механизм (медленный, часы&ndash;сутки):</strong> связывание ГКС с цитозольными рецепторами (GR) &rarr; димеризация и ядерная транслокация комплекса &rarr; связывание с элементами ответа на глюкокортикоиды (GRE) на ДНК &rarr; <em>трансактивация</em> (экспрессия противовоспалительных белков: липокортин-1 / аннексин A1, ИЛ-10, I&kappa;B-&alpha;) или <em>трансрепрессия</em> (ингибирование провоспалительных транскрипционных факторов AP-1 и NF-&kappa;B &rarr; &#8595; ИЛ-1&beta;, ИЛ-6, ФНО-&alpha;, ЦОГ-2, iNOS, молекул адгезии ICAM-1/VCAM-1).</li>
        <li><strong>Негеномный механизм (быстрый, секунды&ndash;минуты):</strong> прямое физико-химическое взаимодействие с биомембранами и мембраносвязанными GR &rarr; быстрое подавление фосфолипазы A2 и выхода арахидоновой кислоты, стабилизация эндотелия, модуляция трансмембранного потока ионов; объясняет немедленный гемодинамический и вазоактивный эффект при в/в пульс-терапии и высоких болюсных дозах.</li>
        <li><strong>Отрицательная обратная связь по оси ГГН:</strong> эндогенный кортизол и экзогенные ГКС подавляют секрецию кортиколиберина (КРГ) гипоталамусом и АКТГ передней долей гипофиза &rarr; прогрессирующая атрофия пучковой и сетчатой зон коры надпочечников при длительной терапии (&gt;3 недель).</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--amber)">&#9888;&#65039; Ось ГГН &mdash; факторы и критерии супрессии</h3>
      <div class="tw" style="margin:0"><table>
        <tr><th>Риск супрессии</th><th>Клинические критерии</th></tr>
        <tr><td><span style="color:var(--green);font-weight:700">Низкий</span></td><td>&lt;10 мг/сут преднизолон-эквивалента любой длительности, ЛИБО любая доза продолжительностью &lt;3 недель, ЛИБО однократный утренний прием &lt;5 мг</td></tr>
        <tr><td><span style="color:var(--amber);font-weight:700">Промежуточный</span></td><td>10&ndash;20 мг/сут преднизолон-эквивалента на протяжении &gt;3 недель; либо любая доза с вечерним или дробным приемом &gt;3 недель</td></tr>
        <tr><td><span style="color:var(--red);font-weight:700">Высокий</span></td><td>&gt;20 мг/сут преднизолон-эквивалента &gt;3 недель; наличие кушингоидного фенотипа; утренний кортизол сыворотки &lt;100 нмоль/л (&lt;3,6 мкг/дл)</td></tr>
      </table></div>
    </div>
  </div>

  <div class="stitle">Таблица эквивалентности кортикостероидов</div>
  <div class="card" style="padding:0;overflow:hidden">
    <div class="tw" style="margin:0;border:none">
      <table>
        <thead><tr>
          <th>Препарат</th><th>Эквив. доза (мг)</th><th>ГКС-активность</th><th>МКС-активность</th><th>Т&frac12; плазмы</th><th>Биол. длительность</th><th>МКС-эффект</th>
        </tr></thead>
        <tbody>
          <tr><td><strong>Кортизон</strong></td><td>25</td><td>0.8</td><td>0.8</td><td>0.5 ч</td><td>8&ndash;12 ч</td><td><span class="bdg bdg-a">Умеренный</span></td></tr>
          <tr><td><strong>Гидрокортизон</strong> (кортизол)</td><td>20</td><td>1 (эталон)</td><td>1 (эталон)</td><td>1.5&ndash;2 ч</td><td>8&ndash;12 ч</td><td><span class="bdg bdg-a">Умеренный</span></td></tr>
          <tr><td><strong>Преднизон</strong></td><td>5</td><td>4</td><td>0.8</td><td>3.4&ndash;3.8 ч (пролекарство)</td><td>12&ndash;36 ч</td><td><span class="bdg bdg-g">Низкий</span></td></tr>
          <tr><td><strong>Преднизолон</strong></td><td>5</td><td>4</td><td>0.8</td><td>2&ndash;4 ч</td><td>12&ndash;36 ч</td><td><span class="bdg bdg-g">Низкий</span></td></tr>
          <tr><td><strong>Метилпреднизолон</strong></td><td>4</td><td>5</td><td>0.5</td><td>2.5&ndash;3.5 ч</td><td>12&ndash;36 ч</td><td><span class="bdg bdg-g">Минимальный</span></td></tr>
          <tr><td><strong>Триамцинолон</strong></td><td>4</td><td>5</td><td>0</td><td>2&ndash;5 ч</td><td>24&ndash;36 ч</td><td><span class="bdg bdg-g">Отсутствует</span></td></tr>
          <tr><td><strong>Дексаметазон</strong></td><td>0.75</td><td>25</td><td>0</td><td>3&ndash;4.5 ч</td><td>36&ndash;72 ч</td><td><span class="bdg bdg-g">Отсутствует</span></td></tr>
          <tr><td><strong>Бетаметазон</strong></td><td>0.6</td><td>25&ndash;30</td><td>0</td><td>5&ndash;6 ч</td><td>36&ndash;72 ч</td><td><span class="bdg bdg-g">Отсутствует</span></td></tr>
          <tr><td><strong>Флудрокортизон</strong></td><td>&mdash; (только МКС)</td><td>15</td><td>150</td><td>3.5 ч</td><td>18&ndash;36 ч</td><td><span class="bdg bdg-r">Крайне высокий</span></td></tr>
        </tbody>
      </table>
    </div>
    <div style="padding:8px 14px;font-size:11px;color:var(--dim)">ГКС = глюкокортикоидная (противовоспалительная) сила относительно гидрокортизона (= 1). МКС = минералокортикоидная (натрийсберегающая) активность. Преднизон &mdash; пролекарство, превращающееся в преднизолон в печени; избегать при тяжелой печеночной недостаточности.</div>
  </div>

  <div class="stitle">Клинико-фармакологические профили препаратов</div>
  <div class="g2">
    <div class="card">
      <h3 style="color:var(--cyan)">Гидрокортизон (Кортизол)</h3>
      <ul>
        <li><strong>Пути введения:</strong> per os, в/в, в/м, местно</li>
        <li><strong>Ключевые показания:</strong> заместительная терапия при надпочечниковой недостаточности, надпочечниковый криз, стресс-дозы периоперационно, септический шок, анафилаксия</li>
        <li><strong>Преимущество:</strong> собственная минералокортикоидная активность &rarr; препарат первого выбора для заместительной терапии. Короткий период полувыведения имитирует физиологический циркадный профиль.</li>
        <li><strong>Почечная недостаточность:</strong> коррекция дозы не требуется; предпочтительнее дексаметазона при ЗТ надпочечниковой недостаточности</li>
        <li><strong>Печеночная недостаточность:</strong> безопасен (активное вещество, в отличие от преднизона, не требующее печеночной биотрансформации)</li>
        <li><strong>Беременность:</strong> препарат выбора при надпочечниковой недостаточности у беременных (эффективно инактивируется плацентарной 11&beta;-ГСД2 до кортизона)</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--blue)">Преднизолон / Преднизон</h3>
      <ul>
        <li><strong>Пути введения:</strong> per os (преднизон &mdash; пролекарство), в/в и per os (преднизолон)</li>
        <li><strong>Ключевые показания:</strong> большинство системных воспалительных и аутоиммунных заболеваний (РА, СКВ, РПМ, ГКА, ВЗК, БА, обострение РС), поддерживающая терапия после трансплантации органов</li>
        <li><strong>Преимущество:</strong> огромная доказательная база, гибкое титрование доз, однократный утренний прием минимизирует супрессию оси ГГН</li>
        <li><strong>Печеночная недостаточность:</strong> применять преднизолон (не преднизон!) &mdash; преднизон требует активации в печени</li>
        <li><strong>Беременность:</strong> допустим при строгих показаниях; минимальный трансплацентарный переход (~88% инактивируется 11&beta;-ГСД2)</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--purple)">Метилпреднизолон (МП)</h3>
      <ul>
        <li><strong>Пути введения:</strong> per os, в/в, в/м; пульс-терапия в/в (500&ndash;1000 мг)</li>
        <li><strong>Ключевые показания:</strong> обострение РС, волчаночные нефриты (пульс при СКВ), острое отторжение трансплантата, тяжелые васкулиты, кардиохирургия</li>
        <li><strong>Преимущество:</strong> минимальный минералокортикоидный эффект (оптимален при сердечной недостаточности и ограничении инфузии). Высокая липофильность и отличное проникновение через ГЭБ.</li>
        <li><strong>Пульс-терапия:</strong> 500&ndash;1000 мг в/в инфузия за 30&ndash;60 мин ежедневно &times; 3 дня. Строгий мониторинг: АД, гликемия, ЭКГ-мониторинг (удлинение QT, риск аритмий).</li>
        <li><strong>Кардиохирургия:</strong> периоперационное применение при СВР (SIRS) после искусственного кровообращения (ИК), вазоплегическом синдроме (см. Протоколы)</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--amber)">Дексаметазон</h3>
      <ul>
        <li><strong>Пути введения:</strong> per os, в/в, в/м</li>
        <li><strong>Ключевые показания:</strong> отек головного мозга, стенозирующий ларинготрахеит (круп), профилактика и лечение ПОТР (PONV), тяжелый COVID-19 (исследование RECOVERY), противорвотное при химиотерапии, профилактика РДС плода, компрессия спинного мозга, диагностические дексаметазоновые тесты</li>
        <li><strong>Преимущество:</strong> высочайшая ГКС-активность. Полное отсутствие МКС-эффекта (не задерживает натрий и воду). Длительный биологический эффект (36&ndash;72 ч) &rarr; прием 1 раз в сутки.</li>
        <li><strong>Недостаток:</strong> максимальная супрессия оси ГГН на миллиграмм дозы. Не пригоден для длительной ЗТ надпочечниковой недостаточности.</li>
        <li><strong>Полностью проникает через плаценту</strong> (не инактивируется 11&beta;-ГСД2) &rarr; целенаправленно применяется для ускорения созревания сурфактанта легких плода или лечения внутриутробной поперечной блокады сердца</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--green)">Флудрокортизон</h3>
      <ul>
        <li><strong>Путь введения:</strong> только per os</li>
        <li><strong>Ключевые показания:</strong> минералокортикоидное замещение при первичной надпочечниковой недостаточности (болезнь Аддисона), сольтеряющей форме ВДКН, ортостатической гипотензии, рефрактерном септическом шоке (в комбинации с гидрокортизоном)</li>
        <li><strong>Дозировка:</strong> 0.05&ndash;0.2 мг/сут. Титрование по уровню АД (лежа/стоя), натрию, калию и активности ренина плазмы.</li>
        <li><strong>Важно:</strong> НЕ повышать дозу при интеркуррентных стрессах и инфекциях (доза МКС остается постоянной). При стрессе удваивается только доза глюкокортикоида (гидрокортизона)!</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--red)">Пульс-терапия</h3>
      <ul>
        <li><strong>Определение:</strong> внутривенное введение сверхвысоких доз ГКС за короткий промежуток времени (как правило, 3 последовательных дня)</li>
        <li><strong>Стандартные дозировки:</strong> метилпреднизолон 250 / 500 / 1000 мг в/в капельно за 30&ndash;60 мин ежедневно &times; 3 дня</li>
        <li><strong>Показания:</strong> кризы обострения РС, активный волчаночный нефрит, системные васкулиты с висцеральными поражениями, острое кризовое отторжение трансплантата, ОРЭМ (ADEM), оптикомиелит, быстропрогрессирующий гломерулонефрит (БПГН)</li>
        <li><strong>Мониторинг:</strong> АД, почасовой контроль гликемии, непрерывный ЭКГ-мониторинг (риск брадикардии и фибрилляции желудочков при быстром струйном введении!), электролиты сыворотки, инфекционный скрининг</li>
      </ul>
      <div class="box box-red"><strong>Абсолютные противопоказания к пульс-терапии:</strong> активная несанированная инфекция (включая туберкулез, глубокие микозы) &middot; острое желудочно-кишечное кровотечение &middot; тяжелый неконтролируемый декомпенсированный сахарный диабет &middot; острый психоз &middot; декомпенсированная сердечная недостаточность (относительное)</div>
    </div>
  </div>

  <div class="footnote">Schimmer BP, Funder JW. ACTH, Adrenal Steroids, and Pharmacology of the Adrenal Cortex. In: Goodman &amp; Gilman&rsquo;s 13th ed. &middot; Dinsen S et al. Why glucocorticoid withdrawal may sometimes need to be gradual. BMJ 2013. &middot; Furst DE &amp; Saag KG. Glucocorticoid Withdrawal. UpToDate 2024. &middot; Клинические рекомендации ФАР и РКО по интенсивной терапии.</div>
</section>

<!-- ════ TAB 1: CALCULATORS ═════════════════════════════════════ -->
<section class="tab" id="t1">
  <div class="sh"><h2>&#128290; Клинические калькуляторы</h2><p>Мастер выбора терапии, пересчет эквивалентности стероидов, оценка риска супрессии оси ГГН и расчет периоперационных стресс-доз.</p></div>

  <!-- THERAPY WIZARD -->
  <div class="calc-panel" id="wizardPanel">
    <h3>&#127358; Мастер подбора терапии &mdash; Старт терапии кортикостероидами</h3>
    <p style="color:var(--muted);font-size:12.5px;margin-bottom:16px">Укажите клинические параметры пациента, нозологию и степень тяжести для формирования персонализированного доказательного режима дозирования согласно клиническим рекомендациям.</p>

    <div class="wiz-steps">
      <div class="wiz-step active" id="ws0">1 &mdash; ПАЦИЕНТ</div>
      <div class="wiz-step" id="ws1">2 &mdash; ПОКАЗАНИЕ</div>
      <div class="wiz-step" id="ws2">3 &mdash; ТЯЖЕСТЬ</div>
      <div class="wiz-step" id="ws3">4 &mdash; РЕЖИМ</div>
    </div>

    <!-- Step 0: Patient -->
    <div class="wiz-panel active" id="wp0">
      <div class="wiz-title">Шаг 1 &mdash; Параметры пациента</div>
      <div class="calc-row">
        <div class="calc-field"><label>Масса тела (кг)</label><input type="number" id="wWt" value="70" min="30" max="200"></div>
        <div class="calc-field"><label>Возраст (лет)</label><input type="number" id="wAge" value="55" min="1" max="100"></div>
        <div class="calc-field">
          <label>Биологический пол</label>
          <select id="wSex"><option value="M">Мужской</option><option value="F">Женский</option></select>
        </div>
        <div class="calc-field">
          <label>Беременность?</label>
          <select id="wPreg"><option value="no">Нет / Не применимо</option><option value="yes">Да</option></select>
        </div>
      </div>
      <div class="calc-row">
        <div class="calc-field">
          <label>Функция печени</label>
          <select id="wLiver"><option value="normal">Нормальная</option><option value="impaired">Нарушена / Цирроз</option><option value="severe">Тяжелая (Child-Pugh C)</option></select>
        </div>
        <div class="calc-field">
          <label>Функция почек</label>
          <select id="wRenal"><option value="normal">Нормальная</option><option value="ckd">ХБП (СКФ &lt;60 мл/мин)</option><option value="esrd">ТХПН / Диализ</option></select>
        </div>
        <div class="calc-field">
          <label>Сахарный диабет?</label>
          <select id="wDM"><option value="no">Нет</option><option value="yes">Да</option></select>
        </div>
        <div class="calc-field">
          <label>Активная инфекция?</label>
          <select id="wInfx"><option value="no">Нет / Санирована</option><option value="yes">Да (нелеченая)</option></select>
        </div>
      </div>
      <div class="wiz-nav"><button class="btn-wiz-next" onclick="wizNext(0)">Далее &rarr;</button></div>
    </div>

    <!-- Step 1: Indication -->
    <div class="wiz-panel" id="wp1">
      <div class="wiz-title">Шаг 2 &mdash; Выберите клиническое показание</div>
      <div style="font-family:var(--mono);font-size:10px;color:var(--muted);letter-spacing:.06em;margin-bottom:8px">ПУЛЬМОНОЛОГИЯ</div>
      <div class="wiz-grid">
        <div class="wiz-opt" onclick="selInd('asthma',this)"><span class="opt-icon">&#128165;</span><span class="opt-label">Обострение БА</span><span class="opt-sub">GINA 2024</span></div>
        <div class="wiz-opt" onclick="selInd('copd',this)"><span class="opt-icon">&#129752;</span><span class="opt-label">Обострение ХОБЛ</span><span class="opt-sub">GOLD 2024</span></div>
        <div class="wiz-opt" onclick="selInd('covid',this)"><span class="opt-icon">&#128138;</span><span class="opt-label">COVID-19</span><span class="opt-sub">RECOVERY 2021</span></div>
        <div class="wiz-opt" onclick="selInd('op',this)"><span class="opt-icon">&#129752;</span><span class="opt-label">Организующаяся пневмония</span><span class="opt-sub">ATS/ERS</span></div>
        <div class="wiz-opt" onclick="selInd('ici_lung',this)"><span class="opt-icon">&#128138;</span><span class="opt-label">Пневмонит на фоне ИКТ</span><span class="opt-sub">ESMO/SITC 2023</span></div>
      </div>
      <div style="font-family:var(--mono);font-size:10px;color:var(--muted);letter-spacing:.06em;margin-bottom:8px">РЕВМАТОЛОГИЯ</div>
      <div class="wiz-grid">
        <div class="wiz-opt" onclick="selInd('gca',this)"><span class="opt-icon">&#129302;</span><span class="opt-label">Гигантоклеточный артериит</span><span class="opt-sub">ACR/EULAR 2021</span></div>
        <div class="wiz-opt" onclick="selInd('pmr',this)"><span class="opt-icon">&#129302;</span><span class="opt-label">Ревматическая полимиалгия</span><span class="opt-sub">EULAR 2015</span></div>
        <div class="wiz-opt" onclick="selInd('sle',this)"><span class="opt-icon">&#127462;&#127466;</span><span class="opt-label">СКВ / Волчанка</span><span class="opt-sub">EULAR 2023</span></div>
        <div class="wiz-opt" onclick="selInd('anca',this)"><span class="opt-icon">&#129530;</span><span class="opt-label">АНЦА-васкулит</span><span class="opt-sub">ACR/EULAR 2022</span></div>
        <div class="wiz-opt" onclick="selInd('myositis',this)"><span class="opt-icon">&#128137;</span><span class="opt-label">Воспалительный миозит</span><span class="opt-sub">EULAR 2019</span></div>
        <div class="wiz-opt" onclick="selInd('ra',this)"><span class="opt-icon">&#128137;</span><span class="opt-label">Мост-терапия при РА</span><span class="opt-sub">EULAR RA 2022</span></div>
      </div>
      <div style="font-family:var(--mono);font-size:10px;color:var(--muted);letter-spacing:.06em;margin-bottom:8px">НЕВРОЛОГИЯ</div>
      <div class="wiz-grid">
        <div class="wiz-opt" onclick="selInd('ms',this)"><span class="opt-icon">&#129504;</span><span class="opt-label">Обострение РС</span><span class="opt-sub">AAN / ECTRIMS</span></div>
        <div class="wiz-opt" onclick="selInd('adem',this)"><span class="opt-icon">&#129504;</span><span class="opt-label">Энцефалит / ОРЭМ (ADEM)</span><span class="opt-sub">Консенсус экспертов</span></div>
      </div>
      <div style="font-family:var(--mono);font-size:10px;color:var(--muted);letter-spacing:.06em;margin-bottom:8px">ГАСТРОЭНТЕРОЛОГИЯ</div>
      <div class="wiz-grid">
        <div class="wiz-opt" onclick="selInd('uc',this)"><span class="opt-icon">&#129760;</span><span class="opt-label">Язвенный колит (ТЯК)</span><span class="opt-sub">ECCO 2023</span></div>
        <div class="wiz-opt" onclick="selInd('crohn',this)"><span class="opt-icon">&#129760;</span><span class="opt-label">Обострение болезни Крона</span><span class="opt-sub">ECCO 2023</span></div>
      </div>
      <div style="font-family:var(--mono);font-size:10px;color:var(--muted);letter-spacing:.06em;margin-bottom:8px">ОРИТ / КАРДИОХИРУРГИЯ</div>
      <div class="wiz-grid">
        <div class="wiz-opt" onclick="selInd('shock',this)"><span class="opt-icon">&#128680;</span><span class="opt-label">Септический шок</span><span class="opt-sub">Surviving Sepsis 2021</span></div>
        <div class="wiz-opt" onclick="selInd('vasoplegia',this)"><span class="opt-icon">&#10084;&#65039;</span><span class="opt-label">Вазоплегический синдром</span><span class="opt-sub">После ИК</span></div>
        <div class="wiz-opt" onclick="selInd('adrenal_crisis',this)"><span class="opt-icon">&#9889;</span><span class="opt-label">Надпочечниковый криз</span><span class="opt-sub">Endocrine Society</span></div>
        <div class="wiz-opt" onclick="selInd('transplant_reject',this)"><span class="opt-icon">&#10084;&#65039;</span><span class="opt-label">Отторжение трансплантата сердца</span><span class="opt-sub">ISHLT 2010</span></div>
        <div class="wiz-opt" onclick="selInd('anaphylaxis',this)"><span class="opt-icon">&#9888;&#65039;</span><span class="opt-label">Анафилаксия (адъювант)</span><span class="opt-sub">WAO 2020</span></div>
      </div>
      <div class="wiz-nav">
        <button class="btn-wiz-back" onclick="wizBack(1)">&#8592; Назад</button>
        <button class="btn-wiz-next" id="wizNextInd" onclick="wizNext(1)" style="opacity:.4;pointer-events:none">Далее &rarr;</button>
      </div>
    </div>

    <!-- Step 2: Severity -->
    <div class="wiz-panel" id="wp2">
      <div class="wiz-title">Шаг 3 &mdash; Клиническая тяжесть состояния</div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-bottom:14px">
        <div class="sev-btn sev-mild" onclick="selSev('mild',this)"><div class="sev-label">ЛЕГКАЯ</div><div style="font-size:11px;color:var(--muted);margin-top:4px">Минимальные функциональные<br>нарушения</div></div>
        <div class="sev-btn sev-mod" onclick="selSev('moderate',this)"><div class="sev-label">СРЕДНЯЯ</div><div style="font-size:11px;color:var(--muted);margin-top:4px">Выраженные симптомы;<br>амбулаторно возможно</div></div>
        <div class="sev-btn sev-sev" onclick="selSev('severe',this)"><div class="sev-label">ТЯЖЕЛАЯ</div><div style="font-size:11px;color:var(--muted);margin-top:4px">Необходима госпитализация<br>в стационар</div></div>
        <div class="sev-btn sev-life" onclick="selSev('lifethreatening',this)"><div class="sev-label">ЖИЗНЕУГРОЖАЮЩАЯ</div><div style="font-size:11px;color:var(--muted);margin-top:4px">ОРИТ / полиорганная<br>недостаточность</div></div>
      </div>
      <div class="wiz-nav">
        <button class="btn-wiz-back" onclick="wizBack(2)">&#8592; Назад</button>
        <button class="btn-wiz-next" id="wizNextSev" onclick="wizNext(2)" style="opacity:.4;pointer-events:none">Получить рекомендацию &rarr;</button>
      </div>
    </div>

    <!-- Step 3: Result -->
    <div class="wiz-panel" id="wp3">
      <div class="wiz-title">Шаг 4 &mdash; Рекомендованный режим терапии</div>
      <div class="proto-result" id="wizResult" style="display:block">
        <div id="wizResultContent"></div>
      </div>
      <div class="wiz-nav" style="margin-top:14px">
        <button class="btn-wiz-back" onclick="wizBack(3)">&#8592; Изменить тяжесть</button>
        <button class="btn-wiz-next" onclick="wizReset()">&#8635; Новая оценка</button>
      </div>
    </div>
  </div>

  <!-- CONVERTER -->
  <div class="calc-panel">
    <h3>&#128260; Калькулятор пересчета эквивалентности кортикостероидов</h3>
    <div class="calc-row">
      <div class="calc-field">
        <label>Исходный препарат</label>
        <select id="convFrom">
          <option value="Hydrocortisone">Гидрокортизон (эквив. 20 мг)</option>
          <option value="Prednisone">Преднизон / Преднизолон (эквив. 5 мг)</option>
          <option value="Methylprednisolone" selected>Метилпреднизолон (эквив. 4 мг)</option>
          <option value="Triamcinolone">Триамцинолон (эквив. 4 мг)</option>
          <option value="Dexamethasone">Дексаметазон (эквив. 0.75 мг)</option>
          <option value="Betamethasone">Бетаметазон (эквив. 0.6 мг)</option>
          <option value="Cortisone">Кортизон (эквив. 25 мг)</option>
        </select>
      </div>
      <div class="calc-field">
        <label>Доза (мг)</label>
        <input type="number" id="convDose" value="32" step="0.1" min="0">
      </div>
      <div class="calc-field">
        <label>Целевой препарат</label>
        <select id="convTo">
          <option value="Hydrocortisone">Гидрокортизон</option>
          <option value="Prednisone">Преднизон / Преднизолон</option>
          <option value="Methylprednisolone">Метилпреднизолон</option>
          <option value="Triamcinolone">Триамцинолон</option>
          <option value="Dexamethasone" selected>Дексаметазон</option>
          <option value="Betamethasone">Бетаметазон</option>
          <option value="Cortisone">Кортизон</option>
        </select>
      </div>
      <button class="btn-calc" onclick="convertSteroid()">Пересчитать</button>
    </div>
    <div class="calc-result" id="convResult">
      <div class="result-main" id="convMainResult"></div>
      <div class="result-sub" id="convDetails"></div>
    </div>
    <div class="box box-amber" style="margin-top:8px"><strong>Примечание:</strong> Представлены фармакологические эквиваленты на основе противовоспалительной активности. Клинические дозы могут варьировать в зависимости от пути введения, лекарственной формы и органной патологии. Биодоступность при переходе с в/в на per os составляет приблизительно 70&ndash;90% для большинства препаратов (пероральная доза &asymp; 1.1&ndash;1.2&times; в/в дозы).</div>
  </div>

  <!-- HPA RISK -->
  <div class="calc-panel">
    <h3>&#129504; Калькулятор риска супрессии оси ГГН</h3>
    <div class="calc-row">
      <div class="calc-field">
        <label>Препарат</label>
        <select id="hpaDrug">
          <option value="Hydrocortisone">Гидрокортизон</option>
          <option value="Prednisone" selected>Преднизон / Преднизолон</option>
          <option value="Methylprednisolone">Метилпреднизолон</option>
          <option value="Dexamethasone">Дексаметазон</option>
          <option value="Betamethasone">Бетаметазон</option>
        </select>
      </div>
      <div class="calc-field">
        <label>Суточная доза (мг)</label>
        <input type="number" id="hpaDose" value="20" step="1" min="0">
      </div>
      <div class="calc-field">
        <label>Длительность (недель)</label>
        <input type="number" id="hpaDuration" value="8" step="1" min="0">
      </div>
      <div class="calc-field">
        <label>Режим дозирования</label>
        <select id="hpaTiming">
          <option value="morning">Однократный утренний прием</option>
          <option value="divided" selected>Дробный прием в течение дня</option>
          <option value="evening">Вечерний прием / на ночь</option>
          <option value="altday">Интермиттирующий прием через день</option>
        </select>
      </div>
      <button class="btn-calc" onclick="calcHPA()">Оценить риск</button>
    </div>
    <div class="calc-result" id="hpaResult">
      <div class="result-main" id="hpaMainResult"></div>
      <div class="result-sub" id="hpaDetails"></div>
    </div>
  </div>

  <!-- STRESS DOSE -->
  <div class="calc-panel">
    <h3>&#9889; Периоперационный калькулятор стресс-доз ГКС</h3>
    <p style="color:var(--muted);font-size:12.5px;margin-bottom:14px">Для пациентов на хронической терапии кортикостероидами, которым предстоит хирургическое вмешательство. На основе клинических рекомендаций Endocrine Society 2024.</p>
    <div class="calc-row">
      <div class="calc-field">
        <label>Хроническая суточная доза (мг преднизолон-эквив.)</label>
        <input type="number" id="sdDose" value="10" step="1" min="0">
      </div>
      <div class="calc-field">
        <label>Риск супрессии оси ГГН</label>
        <select id="sdRisk">
          <option value="low">Низкий риск</option>
          <option value="intermediate" selected>Промежуточный риск</option>
          <option value="high">Высокий риск</option>
        </select>
      </div>
      <div class="calc-field">
        <label>Объем хирургического вмешательства</label>
        <select id="sdSurgery">
          <option value="minor">Малая операция (стоматология, кожа, эндоскопия)</option>
          <option value="moderate">Средняя операция (грыжи, артроскопия колена, ЛХЭ)</option>
          <option value="major" selected>Большая операция (торакальная, абдоминальная хирургия)</option>
          <option value="cardiac">Кардиохирургия (в условиях ИК)</option>
        </select>
      </div>
      <button class="btn-calc" onclick="calcStressDose()">Рассчитать дозу</button>
    </div>
    <div class="calc-result" id="sdResult">
      <div class="result-main" id="sdMainResult"></div>
      <div class="result-sub" id="sdDetails"></div>
    </div>
  </div>

  <!-- INITIAL DOSE ESTIMATOR -->
  <div class="calc-panel">
    <h3>&#128209; Калькулятор стартовой дозы по массе тела</h3>
    <div class="calc-row">
      <div class="calc-field">
        <label>Масса тела пациента (кг)</label>
        <input type="number" id="wbWeight" value="70" step="1" min="20">
      </div>
      <div class="calc-field">
        <label>Препарат</label>
        <select id="wbDrug">
          <option value="Prednisone">Преднизон / Преднизолон</option>
          <option value="Methylprednisolone" selected>Метилпреднизолон</option>
          <option value="Hydrocortisone">Гидрокортизон</option>
          <option value="Dexamethasone">Дексаметазон</option>
        </select>
      </div>
      <div class="calc-field">
        <label>Протокол дозирования</label>
        <select id="wbProtocol">
          <option value="0.5">0.5 мг/кг/сут (низкая/умеренная доза)</option>
          <option value="1" selected>1.0 мг/кг/сут (стандартная высокая доза)</option>
          <option value="1.5">1.5 мг/кг/сут (высокая доза)</option>
          <option value="2">2.0 мг/кг/сут (сверхвысокая доза)</option>
        </select>
      </div>
      <button class="btn-calc" onclick="calcWtBased()">Рассчитать</button>
    </div>
    <div class="calc-result" id="wbResult">
      <div class="result-main" id="wbMainResult"></div>
      <div class="result-sub" id="wbDetails"></div>
    </div>
  </div>

  <div class="footnote">Bornstein SR et al. Diagnosis and Treatment of Primary Adrenal Insufficiency. Endocrine Society 2016 &middot; Liu D et al. A practical guide to the monitoring and management of the complications of systemic corticosteroid therapy. Allergy Asthma Clin Immunol 2013 &middot; Perioperative management of adrenal insufficiency. Endocrine Society CPG 2024.</div>
</section>

<!-- ════ TAB 2: CLINICAL PROTOCOLS ══════════════════════════════ -->
<section class="tab" id="t2">
  <div class="sh"><h2>&#128203; Клинические протоколы по нозологиям</h2><p>Доказательные терапевтические схемы дозирования с указанием уровней доказательности, клинических источников и параметров контроля.</p></div>

  <div class="stitle">Пульмонология</div>
  <div class="g2">
    <div>
      <div class="protocol-card">
        <h4>Обострение бронхиальной астмы</h4>
        <div class="regimen">Преднизолон 40&ndash;60 мг/сут per os &times; 5&ndash;7 дней</div>
        <div class="regimen">Метилпреднизолон 40&ndash;80 мг в/в каждые 12&ndash;24 ч (при невозможности приема per os)</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> GINA 2024 &middot; При длительности курса &lt;3 недель ступенчатая отмена не требуется</div>
      </div>
      <div class="protocol-card">
        <h4>Обострение ХОБЛ</h4>
        <div class="regimen">Преднизолон 40 мг/сут per os &times; 5 дней</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> GOLD 2024 &middot; Более длительные курсы не имеют преимуществ (исследование REDUCE) &middot; Ступенчатая отмена не требуется</div>
      </div>
      <div class="protocol-card">
        <h4>COVID-19 &mdash; тяжелое течение (с потребностью в O&#8322; / ОРИТ)</h4>
        <div class="regimen">Дексаметазон 6 мг в/в или per os 1 раз в сутки &times; 10 дней (или до выписки)</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> Исследование RECOVERY &middot; NNT ~8 для снижения летальности у пациентов на ИВЛ &middot; Избегать при легком течении без гипоксемии</div>
      </div>
    </div>
    <div>
      <div class="protocol-card">
        <h4>Организующаяся пневмония (ОП / КОП)</h4>
        <div class="regimen">Преднизолон 0.75&ndash;1 мг/кг/сут (макс. 60 мг) &times; 4&ndash;8 недель</div>
        <div class="regimen">Далее снижение: 40 мг &times; 4 нед &rarr; 20 мг &times; 4 нед &rarr; 10 мг &times; 4 нед &rarr; 5 мг &times; 4 нед &rarr; отмена</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> Клинические рекомендации ATS/ERS по ИЗЛ &middot; Общая длительность: 6&ndash;12 месяцев &middot; КТ-контроль рецидива</div>
      </div>
      <div class="protocol-card">
        <h4>Тяжелый пневмонит (лекарственный / токсичность ИКТ)</h4>
        <div class="regimen">Grade 2: Преднизолон 1&ndash;2 мг/кг/сут</div>
        <div class="regimen">Grade 3&ndash;4: Метилпреднизолон 1&ndash;2 мг/кг/сут в/в; при отсутствии эффекта через 48 ч: добавить ВВИГ или инфликсимаб</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> Рекомендации SITC и ESMO по иммуноопосредованной токсичности 2023</div>
      </div>
      <div class="protocol-card">
        <h4>ОРДС (рефрактерный, длительность &gt;7 суток)</h4>
        <div class="regimen">Метилпреднизолон 1 мг/кг/сут в/в &times; 14 дней, затем ступенчатая отмена в течение 4 недель</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> ARDS Network &middot; Избегать старта после 14 суток от начала ОРДС (ACCP). При COVID-ОРДС &mdash; дексаметазон 6 мг/сут.</div>
      </div>
    </div>
  </div>

  <div class="stitle">Ревматология</div>
  <div class="g2">
    <div>
      <div class="protocol-card">
        <h4>Гигантоклеточный артериит (ГКА) / височный артериит</h4>
        <div class="regimen">Преднизолон 1 мг/кг/сут (макс. 60 мг) &times; 4 недели, затем медленная отмена в течение 12&ndash;18 месяцев</div>
        <div class="regimen">При зрительных нарушениях / угрозе слепоты: ПЕРВООЧЕРЕДНО пульс МП 500&ndash;1000 мг в/в &times; 3 дня</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> ACR/EULAR 2021 &middot; Тоцилизумаб позволяет ускорить отмену &middot; Профилактика PJP при дозе &gt;20 мг</div>
      </div>
      <div class="protocol-card">
        <h4>Ревматическая полимиалгия (РПМ)</h4>
        <div class="regimen">Преднизолон 15&ndash;25 мг/сут исходно &rarr; снижение на 2.5 мг каждые 2&ndash;4 недели до 10 мг/сут</div>
        <div class="regimen">Затем снижение на 1 мг каждые 4&ndash;8 недель (общая длительность 12&ndash;18 месяцев)</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> EULAR 2015 / ACR 2021 &middot; Ежемесячный контроль СРБ/СОЭ &middot; Частые рецидивы при быстрой отмене</div>
      </div>
      <div class="protocol-card">
        <h4>Тяжелое обострение СКВ (волчаночный криз)</h4>
        <div class="regimen">Умеренное: Преднизолон 0.5 мг/kg/сут</div>
        <div class="regimen">Тяжелое: пульс-терапия МП 500&ndash;1000 мг в/в &times; 3 дня &rarr; Преднизолон 1 мг/кг/сут</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> EULAR SLE 2023 &middot; Базисно гидроксихлорохин &middot; Скрининг ВГВ перед пульс-терапией</div>
      </div>
    </div>
    <div>
      <div class="protocol-card">
        <h4>Системные васкулиты (АНЦА-ассоциированные &mdash; индукция)</h4>
        <div class="regimen">МП 500&ndash;1000 мг в/в &times; 3 дня (при угрозе органной недостаточности) &rarr; Преднизолон 1 мг/кг/сут</div>
        <div class="regimen">Снижение дозы до &lt;5 мг/сут к 3 месяцам (редуцированный протокол PEXIVAS)</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> Исследование PEXIVAS &middot; Рекомендации ACR/EULAR ANCA 2022</div>
      </div>
      <div class="protocol-card">
        <h4>Воспалительные миопатии (ДМ / ПМ)</h4>
        <div class="regimen">Преднизолон 1 мг/кг/сут (макс. 80 мг) &times; 4&ndash;6 недель</div>
        <div class="regimen">Затем медленная ступенчатая отмена в течение 2 лет; раннее добавление цитостатиков (азатиоприн, МТХ)</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> EULAR/ACR Myositis 2019</div>
      </div>
      <div class="protocol-card">
        <h4>Ревматоидный артрит (мост-терапия)</h4>
        <div class="regimen">Преднизолон 5&ndash;10 мг/сут как временный мост до развития эффекта БПВП</div>
        <div class="regimen">Цель: снижение до &lt;5 мг/сут или полная отмена по мере начала действия БПВП</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> EULAR RA 2022 &middot; Минимально эффективные дозы; монотерапия ГКС недопустима</div>
      </div>
    </div>
  </div>

  <div class="stitle">Неврология</div>
  <div class="g2">
    <div class="protocol-card">
      <h4>Обострение рассеянного склероза</h4>
      <div class="regimen">Метилпреднизолон 1000 мг в/в капельно 1 раз в сутки &times; 3&ndash;5 дней (ступенчатая отмена не требуется)</div>
      <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> AAN/ECTRIMS &middot; Ускоряет регресс неврологического дефицита. Пероральный МП 625 мг/сут не уступает в/в форме (исследование COPOUSEP).</div>
    </div>
    <div class="protocol-card">
      <h4>Аутоиммунный энцефалит / ОРЭМ (ADEM)</h4>
      <div class="regimen">МП 1000 мг в/в ежедневно &times; 5 дней &rarr; Преднизолон 1 мг/кг/сут &times; 4&ndash;6 недель &rarr; отмена за 3&ndash;6 месяцев</div>
      <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> &middot; Добавить ВВИГ и/или плазмаферез при неполном ответе к 5-м суткам</div>
    </div>
  </div>

  <div class="stitle">Гастроэнтерология</div>
  <div class="g2">
    <div class="protocol-card">
      <h4>Тяжелый острый язвенный колит (ASUC / ТЯК)</h4>
      <div class="regimen">Гидрокортизон 100 мг в/в каждые 6 ч &times; 3&ndash;5 дней (критерии Truelove &amp; Witts)</div>
      <div class="regimen">При отсутствии ответа к 3-м суткам: циклоспорин 2&ndash;4 мг/кг или инфликсимаб 5 мг/кг</div>
      <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> ECCO IBD 2023 &middot; Хирургическая колэктомия при неэффективности консервативной терапии к 7-м суткам</div>
    </div>
    <div class="protocol-card">
      <h4>Болезнь Крона (активное обострение)</h4>
      <div class="regimen">Преднизолон 40&ndash;60 мг/сут &times; 4&ndash;8 недель с последующим снижением по 5 мг/неделю</div>
      <div class="regimen">Будесонид 9 мг/сут (при локализации в подвздошной / слепой кишке) &mdash; минимум системных побочных эффектов</div>
      <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> ECCO 2023 &middot; Стероиды не применяются для поддерживающей ремиссию терапии при болезни Крона</div>
    </div>
  </div>

  <div class="stitle">ОРИТ и кардиохирургия</div>
  <div class="g2">
    <div>
      <div class="protocol-card">
        <h4>Септический шок (рефрактерный к вазопрессорам)</h4>
        <div class="regimen">Гидрокортизон 200 мг/сут в/в (50 мг каждые 6 ч или непрерывная инфузия 200 мг/сут)</div>
        <div class="regimen">&plusmn; Флудрокортизон 50 мкг per os / через зонд ежедневно (исследование APROCCHSS &mdash; преимущество выживаемости)</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> Surviving Sepsis Campaign 2021 (Класс 2B &mdash; при потребности в норадреналине &gt;0.25 мкг/кг/мин) &middot; Исследования ADRENAL и APROCCHSS &middot; Постепенное снижение после отмены вазопрессоров</div>
      </div>
      <div class="protocol-card">
        <h4>Вазоплегический синдром после ИК</h4>
        <div class="regimen">Гидрокортизон 200&ndash;300 мг/сут в/в (аналогично протоколу септического шока) &mdash; терапия выбора при рефрактерности наряду с вазопрессином и метиленовым синим</div>
        <div class="regimen">Метилпреднизолон 1 мг/кг в/в как альтернатива (минимальная задержка жидкости)</div>
        <div class="evidence"><span class="ev-b">&#11036; Консенсус экспертов</span> &middot; Bojar RM 6th ed. &middot; Исключить скрытую надпочечниковую недостаточность</div>
      </div>
      <div class="protocol-card">
        <h4>Острая надпочечниковая недостаточность (надпочечниковый криз)</h4>
        <div class="regimen">Гидрокортизон 100 мг в/в болюс НЕМЕДЛЕННО &rarr; 50&ndash;100 мг в/в каждые 6&ndash;8 ч ИЛИ 200 мг/сут непрерывной инфузией</div>
        <div class="regimen">Инфузионная регидратация: 0.9% NaCl 1000 мл за 30&ndash;60 мин (коррекция гипонатриемии и гиповолемии)</div>
        <div class="evidence"><span class="ev-a">&#11035; Уровень A</span> Рекомендации Endocrine Society 2016 &middot; НЕ задерживать введение ради анализов &middot; Переход на таблетированный гидрокортизон при стабилизации гемодинамики</div>
      </div>
      <div class="protocol-card">
        <h4>Постперикардиотомный синдром (синдром Дресслера)</h4>
        <div class="regimen">1-я линия: НПВП (ибупрофен 600 мг каждые 8 ч или аспирин 750–1000 мг каждые 8 ч) + колхицин 0.5 мг 1–2 раза/сут &times; 1–3 мес</div>
        <div class="regimen">2-я линия (рефрактерность/противопоказания к НПВП): Преднизолон 0.2–0.5 мг/кг/сут</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> Рекомендации ESC / РКО по перикардитам (исследования COPPS / ICAP) &middot; Крайне медленная ступенчатая отмена ГКС только после нормализации СРБ во избежание рецидива!</div>
      </div>
    </div>
    <div>
      <div class="protocol-card">
        <h4>Острое клеточное отторжение сердечного трансплантата</h4>
        <div class="regimen">Отторжение Grade 2R/3R: Метилпреднизолон 500&ndash;1000 мг в/в ежедневно &times; 3 дня</div>
        <div class="regimen">Затем пероральный преднизолон 1 мг/кг &rarr; снижение до поддерживающей дозы в течение 4&ndash;6 недель</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> Клинические рекомендации ISHLT &middot; Контрольная биопсия миокарда через 2 недели &middot; При гемодинамических расстройствах &mdash; АТГ и ВАБК/ЭКМО</div>
      </div>
      <div class="protocol-card">
        <h4>Анафилаксия (адъювантная терапия)</h4>
        <div class="regimen">Гидрокортизон 200 мг в/в или Метилпреднизолон 125 мг в/в</div>
        <div class="regimen">ЭПИНЕФРИН (АДРЕНАЛИН) ВСЕГДА ЯВЛЯЕТСЯ ПРЕПАРАТОМ ПЕРВОЙ ЛИНИИ. ГКС вводятся адъювантно для предупреждения второй (двухфазной) волны реакции.</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B / 2C</span> Клинические рекомендации WAO 2020 / ФАР &middot; Мониторинг минимум 24 ч при тяжелой анафилаксии</div>
      </div>
      <div class="protocol-card">
        <h4>Подавление СВР при искусственном кровообращении (ИК)</h4>
        <div class="regimen">Метилпреднизолон 10&ndash;15 мг/кг в/в в первичный объем заполнения контура ИК (профилактика SIRS)</div>
        <div class="regimen">ИЛИ Дексаметазон 0.6 мг/кг однократно до операции (исследование DECS &mdash; снижение частоты послеоперационной ФП)</div>
        <div class="evidence"><span class="ev-b">&#11036; Уровень B</span> Исследование DECS &middot; Достоверное снижение частоты ФП; отсутствие влияния на общую летальность. Вызывает транзиторную гипергликемию.</div>
      </div>
    </div>
  </div>

  <div class="footnote">GINA 2024 &middot; GOLD 2024 &middot; RECOVERY Trial NEJM 2021 &middot; ACR/EULAR GCA 2021 &middot; EULAR SLE 2023 &middot; PEXIVAS NEJM 2020 &middot; Surviving Sepsis 2021 &middot; APROCCHSS NEJM 2018 &middot; Bojar RM Perioperative Care 6th ed. &middot; Рекомендации ФАР, РКО, ESC.</div>
</section>

<!-- ════ TAB 3: TAPERING ASSISTANT ══════════════════════════════ -->
<section class="tab" id="t3">
  <div class="sh"><h2>&#128200; Ассистент ступенчатой отмены кортикостероидов</h2><p>Генерация персонализированной схемы снижения дозы на основе выбранного препарата, стартовой дозы, длительности приема и клинического диагноза.</p></div>

  <div class="calc-panel">
    <h3>&#128203; Генератор ступенчатой схемы отмены</h3>
    <div class="calc-row">
      <div class="calc-field">
        <label>Препарат</label>
        <select id="tapDrug">
          <option value="Prednisone" selected>Преднизон / Преднизолон</option>
          <option value="Methylprednisolone">Метилпреднизолон</option>
          <option value="Hydrocortisone">Гидрокортизон</option>
          <option value="Dexamethasone">Дексаметазон</option>
        </select>
      </div>
      <div class="calc-field">
        <label>Стартовая доза (мг/сут)</label>
        <input type="number" id="tapStart" value="60" step="1" min="1">
      </div>
      <div class="calc-field">
        <label>Длительность приема этой дозы (недель)</label>
        <input type="number" id="tapDuration" value="4" step="1" min="1">
      </div>
      <div class="calc-field">
        <label>Нозология / темп отмены</label>
        <select id="tapCondition">
          <option value="standard">Стандартный (большинство воспалительных заболеваний)</option>
          <option value="gca">Гигантоклеточный артериит (ГКА)</option>
          <option value="pmr">Ревматическая полимиалгия (РПМ)</option>
          <option value="sle">СКВ / Системная красная волчанка</option>
          <option value="anca">АНЦА-ассоциированные васкулиты</option>
          <option value="op">Организующаяся пневмония (ОП/КОП)</option>
          <option value="fast">Короткий курс &mdash; ХОБЛ / БА (&lt;3 недель)</option>
          <option value="transplant">Поддерживающая терапия трансплантата</option>
        </select>
      </div>
      <button class="btn-calc" onclick="genTaper()">Сформировать схему</button>
    </div>
    <div class="calc-result" id="tapResult" style="overflow-x:auto">
      <div id="tapContent"></div>
    </div>
  </div>

  <div class="stitle">Общие принципы ступенчатой отмены</div>
  <div class="g2">
    <div class="card">
      <h3 style="color:var(--cyan)">&#128204; Когда требуется ступенчатая отмена, а когда НЕТ</h3>
      <div class="tw" style="margin:0"><table>
        <tr><th>Длительность / доза</th><th>Нужна ли отмена?</th><th>Клиническое обоснование</th></tr>
        <tr><td>Любая доза &lt;3 недель</td><td class="tdv" style="color:var(--green);font-weight:700">Нет</td><td>Недостаточно времени для развития супрессии оси ГГН; возможна одномоментная отмена</td></tr>
        <tr><td>Любая доза через день &lt;6 недель</td><td style="color:var(--green);font-weight:700">Обычно нет</td><td>Интермиттирующий прием через день сохраняет функцию коры надпочечников</td></tr>
        <tr><td>&lt;10 мг преднизолон-эквив./сут любой длительности</td><td style="color:var(--green);font-weight:700">Обычно нет</td><td>Доза находится ниже порога физиологической супрессии оси ГГН</td></tr>
        <tr><td>&gt;3 недель в диапазоне 5&ndash;10 мг/сут</td><td style="color:var(--amber);font-weight:700">Да &mdash; медленно</td><td>Риск вторичной надпочечниковой недостаточности; необходимо время для восстановления коры</td></tr>
        <tr><td>&gt;3 недель в дозе &gt;20 мг/сут</td><td style="color:var(--red);font-weight:700">Да &mdash; строго обязательно</td><td>Высокая вероятность глубокой супрессии оси ГГН; резкая отмена грозит фатальным кризом</td></tr>
      </table></div>
    </div>
    <div class="card">
      <h3 style="color:var(--amber)">&#9888;&#65039; Симптомы надпочечниковой недостаточности при отмене</h3>
      <p style="margin-bottom:10px">Заподозрить функциональную недостаточность оси ГГН в процессе отмены при наличии:</p>
      <ul>
        <li>Выраженной астении, утомляемости, миалгий, несоразмерных активности основного заболевания</li>
        <li>Тошноты, анорексии, болей в эпигастрии, снижения массы тела</li>
        <li>Ортостатической гипотензии, постурального головокружения, тахикардии</li>
        <li>Гипонатриемии, гиперкалиемии, склонности к гипогликемии</li>
        <li>Эозинофилии в общем анализе крови</li>
      </ul>
      <div class="box box-amber"><strong>Лабораторная верификация:</strong> утренний кортизол сыворотки (08:00) &lt;100 нмоль/л (&lt;3.6 мкг/дл) &mdash; надпочечниковая недостаточность подтверждена. Кортизол &gt;500 нмоль/л &mdash; функция надпочечников сохранена. 100&ndash;500 нмоль/л &mdash; серая зона &rarr; выполнить стимулирующий тест с синактеном (тетракозактидом 250 мкг в/в; пик кортизола &gt;500 нмоль/л через 30&ndash;60 мин свидетельствует об адекватном резерве).</div>
    </div>
  </div>

  <div class="stitle">Специфические протоколы ступенчатой отмены</div>
  <div class="g2">
    <div class="protocol-card" style="background:var(--bg2);border:1px solid var(--rim)">
      <h4>ГКА &mdash; сверхмедленная отмена (12&ndash;18 месяцев)</h4>
      <div style="font-family:var(--mono);font-size:12px;color:var(--muted);line-height:1.9">
        60 мг &times; 4 нед &rarr; 50 мг &times; 2 нед &rarr; 40 мг &times; 2 нед &rarr; 30 мг &times; 2 нед &rarr; 25 мг &times; 2 нед &rarr; 20 мг &times; 2 нед &rarr; 17.5 мг &times; 4 нед &rarr; 15 мг &times; 4 нед &rarr; 12.5 мг &times; 4 нед &rarr; 10 мг &times; 8 нед &rarr; снижение по 1 мг каждые 4&ndash;8 недель &rarr; отмена
      </div>
      <div class="evidence">Ежемесячный мониторинг СРБ &middot; Любой подъем = реактивация васкулита &middot; Тоцилизумаб ускоряет отмену</div>
    </div>
    <div class="protocol-card" style="background:var(--bg2);border:1px solid var(--rim)">
      <h4>РПМ &mdash; медленная отмена (18&ndash;24 месяца)</h4>
      <div style="font-family:var(--mono);font-size:12px;color:var(--muted);line-height:1.9">
        20 мг &times; 4 нед &rarr; 17.5 мг &times; 4 нед &rarr; 15 мг &times; 4 нед &rarr; 12.5 мг &times; 4 нед &rarr; 10 мг &times; 6 нед &rarr; 9 мг &times; 4 нед &rarr; 8 мг &rarr; 7 мг &rarr; 6 мг &rarr; 5 мг (каждые по 4 нед) &rarr; 4 мг &rarr; 3 мг &rarr; 2 мг &rarr; 1 мг (каждые по 8 нед) &rarr; отмена
      </div>
      <div class="evidence">Мониторинг СОЭ/СРБ ежемесячно &middot; Частота рецидивов ~50% &mdash; при рецидиве возврат к предшествующей эффективной дозе</div>
    </div>
    <div class="protocol-card" style="background:var(--bg2);border:1px solid var(--rim)">
      <h4>Стандартная схема (ревматология / терапия)</h4>
      <div style="font-family:var(--mono);font-size:12px;color:var(--muted);line-height:1.9">
        Выше 40 мг: &darr; на 10 мг каждые 1&ndash;2 недели<br>
        20&ndash;40 мг: &darr; на 5 мг каждые 1&ndash;2 недели<br>
        10&ndash;20 мг: &darr; на 2.5 мг каждые 2&ndash;4 недели<br>
        5&ndash;10 мг: &darr; на 1 мг каждые 4 недели<br>
        &lt;5 мг: &darr; на 0.5&ndash;1 мг каждые 4&ndash;8 недель &rarr; полная отмена
      </div>
    </div>
    <div class="protocol-card" style="background:var(--bg2);border:1px solid var(--rim)">
      <h4>Короткий курс при ХОБЛ / БА &mdash; без ступенчатой отмены</h4>
      <div style="font-family:var(--mono);font-size:12px;color:var(--muted);line-height:1.9">
        Курс &lt;2 недель: одномоментная резкая отмена<br>
        Риск супрессии оси ГГН при стандартных коротких пульсах отсутствует<br>
        Возобновить базисную терапию ингаляционными ГКС
      </div>
      <div class="evidence">GOLD 2024 &middot; GINA 2024</div>
    </div>
  </div>

  <div class="footnote">Dinsen S et al. Why glucocorticoid withdrawal may sometimes need to be gradual. BMJ 2013 &middot; Furst DE, Saag KG. Glucocorticoid withdrawal. UpToDate 2024 &middot; EULAR PMR 2015 &middot; ACR/EULAR GCA 2021.</div>
</section>

<!-- ════ TAB 4: SAFETY & MONITORING ═════════════════════════════ -->
<section class="tab" id="t4">
  <div class="sh"><h2>&#9888;&#65039; Безопасность, побочные эффекты и мониторинг</h2><p>Систематизированный обзор нежелательных реакций, кардиохирургических осложнений, протоколов профилактики, графиков мониторинга и ведения особых категорий пациентов.</p></div>

  <div class="stitle">Нежелательные реакции по системам органов</div>
  <div class="g2">
    <div class="card">
      <h3 style="color:var(--amber)">&#9877;&#65039; Метаболические и эндокринные нарушения</h3>
      <ul>
        <li><strong>Стероидный диабет / гипергликемия:</strong> развивается практически у всех пациентов на высоких дозах. Скрининг гликемии обязателен. Характерны преимущественно постпрандиальные пики. Коррекция инсулином по скользящей шкале; при хроническом приеме &mdash; добавление пролонгированного базального инсулина.</li>
        <li><strong>Кушингоидное перераспределение жировой ткани:</strong> отложение жира в области шейно-грудного отдела ("бычий горб"), лунообразное лицо, висцеральное абдоминальное ожирение. Дозо- и время-зависимый эффект.</li>
        <li><strong>Дислипидемия:</strong> &#8593; ЛПНП, &#8593; триглицериды, &#8595; ЛПВП. Статинотерапия по общепринятым сердечно-сосудистым показаниям.</li>
        <li><strong>Супрессия оси ГГН:</strong> подавление надпочечникового резерва. Риск развития острого надпочечникового криза при операциях, инфекциях и травмах.</li>
        <li><strong>Вторичный гипогонадизм:</strong> при длительном применении &rarr; &#8595; тестостерон, &#8595; эстрогены, аменорея, снижение либидо, эректильная дисфункция.</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--red)">&#129460; Сердечно-сосудистая система</h3>
      <ul>
        <li><strong>Артериальная гипертензия:</strong> обусловлена задержкой натрия и воды (как за счет ГКС, так и МКС), а также повышением сосудистой чувствительности к катехоламинам. Препараты выбора для контроля &mdash; иАПФ / БРА.</li>
        <li><strong>Задержка жидкости и периферические отеки:</strong> особенно выражены у препаратов с собственной МКС-активностью (гидрокортизон, преднизолон). Риск острой декомпенсации сердечной недостаточности.</li>
        <li><strong>Аритмии и остановка сердца при пульс-терапии:</strong> быстрое болюсное в/в введение метилпреднизолона способно вызывать тяжелую синусовую брадикардию, полиморфную ЖТ и асистолию! Вводить строго капельно за 30&ndash;60 мин под мониторингом ЭКГ.</li>
        <li><strong>Прогрессирование атеросклероза:</strong> опосредовано стойкой гипергликемией, дислипидемией и артериальной гипертензией. Повышает долгосрочный сердечно-сосудистый риск.</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--red)">&#129461; Опорно-двигательный аппарат и миопатия</h3>
      <ul>
        <li><strong>Глюкокортикоидный остеопороз (ГИОП):</strong> ведущая ятрогенная причина вторичного остеопороза. Наиболее интенсивная потеря минеральной плотности кости &mdash; в первые 3&ndash;6 месяцев терапии (трабекулярная кость &gt; кортикальная).</li>
        <li><strong>Базисная профилактика:</strong> Кальций 1000&ndash;1200 мг/сут + Витамин D 800&ndash;1000 МЕ/сут ВСЕМ пациентам, получающим &gt;5 мг преднизолон-эквивалента &gt;3 месяцев.</li>
        <li><strong>Бисфосфонаты:</strong> алендронат или золедроновая кислота &mdash; при дозе &ge;5 мг/сут длительностью &ge;3 месяцев и умеренном/высоком риске переломов по FRAX (рекомендации ACR GIOP 2022).</li>
        <li><strong>Стероидная миопатия и миопатия критических состояний:</strong> симметричная слабость проксимальных мышечных групп (сгибатели бедра, тазовый пояс, плечевой пояс). Фторированные ГКС (дексаметазон, триамцинолон) обладают максимальной миотоксичностью; для длительного лечения предпочтительны нефторированные молекулы. В ОРИТ усугубляется миорелаксантами (миопатия критических состояний).</li>
        <li><strong>Асептический некроз кости (АВН):</strong> преимущественно головки бедренной кости. Риск коррелирует с высокими дозами и курсами пульс-терапии. Манифестирует болями в паховой области и тазобедренном суставе.</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--purple)">&#129504; Психические и неврологические расстройства</h3>
      <ul>
        <li><strong>Аффективная сфера и когнитивные функции:</strong> инсомния, эйфория, эмоциональная лабильность, раздражительность (в дебюте высоких доз); депрессия (при длительной терапии). Редко: стероидный психоз, галлюцинации, маниакальный синдром.</li>
        <li><strong>Идиопатическая внутричерепная гипертензия (псевдоопухоль мозга):</strong> редкое осложнение при быстрой ступенчатой отмене. Проявляется головными болями и отеком дисков зрительных нервов.</li>
        <li><strong>Заднекапсулярная катаракта:</strong> формируется после месяцев или лет постоянной терапии. Ежегодный осмотр офтальмолога.</li>
        <li><strong>Стероидная глаукома:</strong> повышение внутриглазного давления (ВГД). Измерение ВГД до старта и ежегодно.</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--blue)">&#129434; Инфекционная безопасность</h3>
      <ul>
        <li><strong>Бактериальные инфекции:</strong> риск прямо пропорционален кумулятивной дозе и длительности. Развитие оппортунистических инфекций при дозах &gt;20 мг/сут.</li>
        <li><strong>Пневмоцистная пневмония (PJP):</strong> первичная медикаментозная профилактика ко-тримоксазолом 480 мг/сут (или 960 мг 3 раза в неделю) показана при дозе &gt;20 мг преднизолон-эквивалента/сут продолжительностью &gt;4 недель.</li>
        <li><strong>Реактивация вируса гепатита B (ВГВ):</strong> скрининг HBsAg и anti-HBc перед стартом. При HBsAg(+) &mdash; противовирусная профилактика (тенофовир / энтекавир). При скрытом носительстве (anti-HBc+) &mdash; профилактика при дозе &gt;10 мг &gt;4 недель.</li>
        <li><strong>Туберкулез:</strong> скрининг (IGRA / Диаскинтест) до назначения длительных курсов. Превентивная терапия латентной туберкулезной инфекции до высоких доз ГКС.</li>
        <li><strong>Живые аттенуированные вакцины строго противопоказаны</strong> при приеме &gt;20 мг преднизолон-эквивалента (выраженная иммуносупрессия).</li>
      </ul>
    </div>
    <div class="card">
      <h3 style="color:var(--green)">&#129704; ЖКТ и раневые осложнения (кардиохирургия)</h3>
      <ul>
        <li><strong>Стресс-язвы и эрозии ЖКТ:</strong> риск перфорации и кровотечения многократно возрастает при сочетании ГКС с НПВП и антикоагулянтами. Обязательна гастропротекция ингибиторами протонной помпы (ИПП: омепразол 20 мг/сут или пантопразол 40 мг/сут).</li>
        <li><strong>Нарушение заживления стернотомной раны:</strong> катаболический эффект ГКС, ингибирование синтеза коллагена и пролиферации фибробластов приводят к выраженному истончению кожи, атрофии подкожной клетчатки, замедлению консолидации грудины. Резко возрастает риск диастаза грудины, несостоятельности стернотомного шва и глубокой инфекции (медиастинита)!</li>
        <li><strong>Задержка линейного роста у детей:</strong> при хроническом применении супрафизиологических доз; использование схем через день снижает негативное влияние.</li>
      </ul>
    </div>
  </div>

  <div class="stitle">Надпочечниковый криз &mdash; диагностика и неотложная терапия</div>
  <div class="g2">
    <div class="card">
      <h3 style="color:var(--red)">&#128680; Клиническая картина</h3>
      <p style="margin-bottom:10px">Острая надпочечниковая недостаточность (надпочечниковый криз) &mdash; жизнеугрожающее неотложное состояние. Подозревать у любого пациента на длительной терапии ГКС при развитии гемодинамической нестабильности в условиях хирургического стресса, инфекции или рвоты.</p>
      <div class="g2" style="gap:10px;margin-bottom:0">
        <div>
          <h4>Симптомы</h4>
          <ul>
            <li><strong>Тяжелая рефрактерная артериальная гипотензия</strong> &mdash; вазоплегия, резистентность к катехоламинам</li>
            <li>Тошнота, упорная рвота, боли в животе (синдром псевдоперитонита)</li>
            <li>Гипертермия или гипотермия</li>
            <li>Выраженная заторможенность, спутанность сознания, кома</li>
            <li>Гипогликемические судороги</li>
          </ul>
        </div>
        <div>
          <h4>Лабораторные признаки</h4>
          <ul>
            <li><strong>Гипонатриемия</strong> (Na &lt;130 ммоль/л)</li>
            <li><strong>Гиперкалиемия</strong> (K &gt;5.5 ммоль/л)</li>
            <li>Гипогликемия (&lt;3.5 ммоль/л)</li>
            <li>Эозинофилия (патогномоничный маркер дефицита кортизола)</li>
            <li>Преренальная азотемия (повышение мочевины и креатинина)</li>
            <li>Случайный кортизол &lt;100 нмоль/л = надпочечниковая недостаточность</li>
          </ul>
        </div>
      </div>
    </div>
    <div class="card">
      <h3 style="color:var(--red)">&#9889; Протокол неотложной помощи</h3>
      <div class="box box-red"><strong>НЕ задерживать начало терапии в ожидании лабораторных результатов!</strong> Произвести забор крови на кортизол и АКТГ и немедленно начать введение гидрокортизона.</div>
      <ol style="padding-left:17px;font-size:13px;color:var(--muted);line-height:2">
        <li><strong style="color:var(--text)">Гидрокортизон 100 мг в/в струйно немедленно</strong></li>
        <li><strong style="color:var(--text)">0.9% NaCl 1000 мл в/в за 30&ndash;60 мин</strong> (быстрая ликвидация гиповолемии и гипонатриемии)</li>
        <li>40% раствор глюкозы 40&ndash;60 мл в/в при гипогликемии (гликемия &lt;3.5 ммоль/л)</li>
        <li>Гидрокортизон <strong>50 мг в/в каждые 6 ч</strong> ИЛИ <strong>200 мг/сут постоянной инфузией</strong></li>
        <li>Идентификация и санация провоцирующего фактора (сепсис, инфаркт миокарда, операция, пропуск доз)</li>
        <li>Почасовой мониторинг гликемии; электролиты каждые 4&ndash;6 ч; инвазивный мониторинг АД</li>
        <li>Переход на таблетированный гидрокортизон (20 мг утром / 10 мг днем) после стабилизации гемодинамики с последующим снижением до поддерживающей дозы</li>
        <li>Флудрокортизон в острой фазе НЕ требуется &mdash; гидрокортизон в дозе &gt;50 мг/сут обеспечивает достаточный МКС-эффект</li>
      </ol>
      <div class="box box-amber"><strong>Профилактика:</strong> Все пациенты на хронической терапии ГКС (&ge;5 мг/сут &ge;1 месяца) должны иметь при себе <strong>Паспорт пациента на стероидной терапии (Steroid Emergency Card)</strong>. Обучить: удваивать дозу при лихорадке и травмах; немедленно обращаться за медпомощью при невозможности приема per os.</div>
    </div>
  </div>

  <div class="stitle">Глюкокортикоидная гипергликемия и стероидный диабет</div>
  <div class="g2">
    <div class="card">
      <h3 style="color:var(--amber)">&#128208; Профиль и мониторинг гликемии</h3>
      <p style="margin-bottom:10px">ГКС вызывают преимущественно <strong>постпрандиальную гипергликемию</strong> путем активации глюконеогенеза в печени и индукции периферической инсулинорезистентности. Гликемия натощак может оставаться в пределах нормы, в то время как после приема пищи отмечаются выраженные гипергликемические пики. Уровень HbA1c не отражает острую стероидную гипергликемию.</p>
      <div class="tw" style="margin-bottom:0"><table>
        <tr><th>Клинический сценарий</th><th>Частота контроля</th><th>Целевой уровень гликемии</th></tr>
        <tr><td>Низкие дозы (&lt;10 мг/сут), без СД</td><td>Гликемия натощак исходно</td><td>Натощак &lt;7.0 ммоль/л</td></tr>
        <tr><td>Умеренные дозы (10&ndash;40 мг/сут)</td><td>Перед каждым приемом пищи ежедневно</td><td>Перед едой &lt;10.0 ммоль/л</td></tr>
        <tr><td>Высокие дозы (&gt;40 мг/сут) / пульс-терапия</td><td>Гликемия каждые 4&ndash;6 ч</td><td>8&ndash;12 ммоль/л в острой фазе</td></tr>
        <tr><td>ОРИТ / после кардиохирургических операций</td><td>Почасовой мониторинг / непрерывный датчик</td><td>6&ndash;10 ммоль/л (стандарты ФАР/ADA/SCCM)</td></tr>
      </table></div>
    </div>
    <div class="card">
      <h3 style="color:var(--amber)">&#128138; Алгоритмы инсулинотерапии</h3>
      <h4>Утренний прием преднизолона (однократно)</h4>
      <ul>
        <li>Пик гипергликемии развивается через 6&ndash;12 часов после утреннего приема таблеток</li>
        <li><strong>Инсулин средней длительности (НПХ / изофан) в обеденное время</strong> оптимально перекрывает фармакокинетический пик ГКС</li>
        <li>Альтернатива: прандиальный инсулин ультракороткого действия перед основным приемом пищи + коррекционная скользящая шкала</li>
      </ul>
      <h4>Дробный прием или непрерывная в/в инфузия ГКС</h4>
      <ul>
        <li>Стойкая круглосуточная гипергликемия</li>
        <li>Базис-болюсная схема подкожного введения; непрерывная в/в инфузия инсулина (ИИТ) через перфузор при дозах ГКС &gt;200 мг гидрокортизона/сут</li>
      </ul>
      <h4>Снижение дозы ГКС</h4>
      <ul>
        <li>Снижать дозы инсулина синхронно с деэскалацией ГКС во избежание тяжелых гипогликемий!</li>
        <li>После коротких пульс-курсов чувствительность к инсулину восстанавливается стремительно</li>
      </ul>
      <div class="box box-red"><strong>Пульс-терапия метилпреднизолоном 500&ndash;1000 мг:</strong> частый подъем гликемии &gt;20 ммоль/л. Контроль каждые 2&ndash;4 ч. Необходима активная инфузия инсулина. Высокий риск гиперосмолярного гипергликемического состояния (ГГС) у пожилых пациентов с СД 2 типа!</div>
    </div>
  </div>

  <div class="stitle">Сводная таблица профилактики осложнений</div>
  <div class="tw"><table>
    <thead><tr><th>Направление профилактики</th><th>Клинические показания</th><th>Рекомендованный медикаментозный режим</th></tr></thead>
    <tbody>
      <tr><td><strong>Кальций + Витамин D</strong></td><td>Любая терапия ГКС &gt;3 месяцев в дозе &ge;5 мг/сут</td><td>Кальций 1000&ndash;1200 мг/сут + Витамин D 800&ndash;1000 МЕ/сут</td></tr>
      <tr><td><strong>Бисфосфонаты (per os)</strong></td><td>&ge;5 мг/сут в течение &ge;3 месяцев; высокий риск по FRAX</td><td>Алендронат 70 мг 1 раз в неделю или Ризедронат 35 мг 1 раз в неделю</td></tr>
      <tr><td><strong>Бисфосфонаты (в/в)</strong></td><td>Непереносимость пероральных форм; эзофагит</td><td>Золедроновая кислота 5 мг в/в 1 раз в год или Ибандронат 3 мг в/в каждые 3 мес</td></tr>
      <tr><td><strong>Гастропротекция (ИПП)</strong></td><td>ГКС + НПВП, анамнез язвы ЖКТ, прием антикоагулянтов/дезагрегантов</td><td>Омепразол 20 мг/сут или Пантопразол 40 мг/сут 1 раз в сутки утром</td></tr>
      <tr><td><strong>Профилактика PJP</strong></td><td>&gt;20 мг преднизолон-эквив./сут продолжительностью &gt;4 недель</td><td>Ко-тримоксазол 480 мг ежедневно (либо 960 мг 3 раза в неделю)</td></tr>
      <tr><td><strong>Профилактика реактивации ВГВ</strong></td><td>HBsAg+, либо anti-HBc+ при приеме &gt;10 мг/сут</td><td>Тенофовир 300 мг/сут или Энтекавир 0.5 мг/сут до 6 месяцев после отмены ГКС</td></tr>
      <tr><td><strong>Лечение латентного ТБ (ЛТИ)</strong></td><td>Положительный IGRA / Диаскинтест до курса высоких доз ГКС</td><td>Изониазид 300 мг/сут &times; 9 месяцев (начинать до старта ГКС при возможности)</td></tr>
      <tr><td><strong>Вакцинопрофилактика</strong></td><td>До инициации плановой иммуносупрессивной терапии</td><td>Пневмококковая (ПКВ15/ППВ23), грипп, COVID-19, гепатит B, рекомбинантный зостер (безопасен)</td></tr>
    </tbody>
  </table></div>

  <div class="stitle">График клинико-лабораторного мониторинга</div>
  <div class="tw"><table>
    <thead><tr><th>Контролируемый параметр</th><th>Исходно</th><th>Ежемесячно (высокие дозы)</th><th>Каждые 3&ndash;6 мес (длительно)</th><th>Ежегодно</th></tr></thead>
    <tbody>
      <tr><td>Артериальное давление</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td></tr>
      <tr><td>Масса тела / ИМТ</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td></tr>
      <tr><td>Гликемия натощак / HbA1c</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td></tr>
      <tr><td>Липидный профиль</td><td class="mon-check">&#10003;</td><td></td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td></tr>
      <tr><td>Электролиты (K, Na, Ca) / СКФ</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td><td class="mon-check">&#10003;</td><td></td></tr>
      <tr><td>Денситометрия DEXA</td><td class="mon-check">&#10003;</td><td></td><td></td><td class="mon-check">&#10003;</td></tr>
      <tr><td>Осмотр офтальмолога (ВГД / катаракта)</td><td class="mon-check">&#10003;</td><td></td><td></td><td class="mon-check">&#10003;</td></tr>
      <tr><td>25-OH витамин D</td><td class="mon-check">&#10003;</td><td></td><td class="mon-check">&#10003;</td><td></td></tr>
      <tr><td>Утренний кортизол крови</td><td></td><td class="mon-opt">При отмене</td><td class="mon-opt">При отмене</td><td></td></tr>
    </tbody>
  </table></div>

  <div class="stitle">Особые клинические популяции</div>
  <div class="g2">
    <div class="card">
      <h3 style="color:var(--cyan)">Специальные клинические соображения</h3>
      <div class="tw" style="margin:0"><table>
        <tr><th>Популяция</th><th>Ключевые рекомендации и особенности</th></tr>
        <tr><td><strong>Беременность</strong></td><td>Препараты выбора &mdash; гидрокортизон и преднизолон (высокий уровень инактивации плацентарной 11&beta;-ГСД2). Избегать дексаметазона и бетаметазона за исключением целенаправленной индукции созревания легких плода (12 мг в/м &times; 2 дозы). Мониторинг гестационного диабета и преэклампсии. При надпочечниковой недостаточности у роженицы &mdash; стресс-доза гидрокортизона 100 мг в/в в родах.</td></tr>
        <tr><td><strong>Пожилые пациенты (&gt;70 лет)</strong></td><td>Максимальный риск остеопороза, когнитивных нарушений, стероидного психоза, тяжелой гипергликемии и тяжелых бактериальных инфекций. Стремиться к минимально эффективным дозам. Профилактика бисфосфонатами с 1-го дня при приеме &ge;5 мг &ge;3 месяцев. Оценка риска падений.</td></tr>
        <tr><td><strong>Педиатрическая практика</strong></td><td>Задержка линейного роста при хронических супрафизиологических дозах. Расчет строго по площади поверхности или массе тела. Применение режимов через день при поддерживающей терапии. Физиологическая ЗТ при надпочечниковой недостаточности: гидрокортизон 8&ndash;10 мг/м&sup2;/сут в 3 приема.</td></tr>
        <tr><td><strong>Печеночная недостаточность</strong></td><td>Категорически избегать преднизона (требует печеночной трансформации). Назначать преднизолон напрямую. Безопасные альтернативы: гидрокортизон, метилпреднизолон, дексаметазон.</td></tr>
        <tr><td><strong>Почечная недостаточность</strong></td><td>Предпочтительны гидрокортизон и метилпреднизолон. Кумуляция метаболитов при тяжелой ХБП. Задержка жидкости выражена при использовании препаратов с МКС-активностью. Гемодиализ незначительно элиминирует ГКС.</td></tr>
        <tr><td><strong>Сахарный диабет</strong></td><td>ГКС вызывают резкую постпрандиальную гипергликемию. Необходима коррекция доз сахароснижающих препаратов или инициация базис-болюсной инсулинотерапии (обеденный НПХ-инсулин). Контроль 4 раза в сутки. Риск ГГС при пульс-терапии.</td></tr>
      </table></div>
    </div>
  </div>

  <div class="footnote">
    Liu D et al. A practical guide to monitoring and management of complications of systemic corticosteroid therapy. Allergy Asthma Clin Immunol 2013 &middot; ACR GIOP Guideline 2022 &middot; Endocrine Society Primary AI CPG 2016 &middot; ECCO 2023 &middot; Surviving Sepsis 2021 &middot; Kaplan&rsquo;s Cardiac Anesthesia 8th ed. &middot; Goodman &amp; Gilman&rsquo;s 13th ed.<br><br>
    Кардиохирургическое клиническое образование &middot; StarleyBy &middot; 2025
  </div>
</section>

</main>

<script>
// ══ WIZARD DATA & PROTOCOLS (RUSSIAN CLINICAL CDSS) ════════════
let wizInd = null, wizSev = null;

const PROTOCOLS = {
asthma:{
  label:'Обострение бронхиальной астмы',
  mild:    [{d:'Ингаляционный сальбутамол + мониторинг. Короткий курс преднизолона при отсутствии ответа.',r:'Преднизолон 40 мг/сут per os × 5 дней при неэффективности бронходилататоров',ev:'A',ref:'GINA 2024'}],
  moderate:[{d:'Преднизолон 40–60 мг/сут per os × 5–7 дней',r:'Преднизолон 40–60 мг/сут per os × 5–7 дней',ev:'A',ref:'GINA 2024'},{d:'В/в при нарушении глотания',r:'Метилпреднизолон 40–80 мг в/в каждые 12–24 ч',ev:'A',ref:'GINA 2024'}],
  severe:  [{d:'В/в метилпреднизолон + немедленная эскалация терапии',r:'Метилпреднизолон 80 мг в/в 1 раз в сутки или 40 мг каждые 12 ч',ev:'A',ref:'GINA 2024 / BTS'},{d:'Без постепенной отмены при курсе <3 недель',r:'Ступенчатая отмена не требуется при длительности курса <3 недель',ev:'A',ref:'GINA'}],
  lifethreatening:[{d:'ОРИТ + парентеральные стероиды + готовность к интубации и в/в сульфат магния',r:'Метилпреднизолон 125 мг в/в каждые 6 ч; либо гидрокортизон 100 мг каждые 6 ч альтернативно',ev:'A',ref:'BTS Critical Asthma 2023'}]
},
copd:{
  label:'Обострение ХОБЛ',
  mild:    [{r:'Преднизолон 40 мг/сут per os × 5 дней',ev:'A',ref:'GOLD 2024 — исследование REDUCE: 5 дней не уступают 14 дням'}],
  moderate:[{r:'Преднизолон 40 мг/сут per os × 5 дней',ev:'A',ref:'GOLD 2024'},{d:'Ступенчатая отмена не требуется',r:'Одномоментная отмена после 5 дней терапии клинически оправдана',ev:'A',ref:'Исследование REDUCE, NEJM 2013'}],
  severe:  [{r:'Преднизолон 40 мг per os или метилпреднизолон 40 мг в/в 1 раз в сутки × 5 дней',ev:'A',ref:'GOLD 2024'},{d:'Продление до 7–14 дней только при отсутствии улучшения',r:'При отсутствии улучшения: продление максимум до 14 дней (более длительные курсы не имеют преимуществ)',ev:'B',ref:'GOLD 2024'}],
  lifethreatening:[{d:'В/в стероиды + НИВЛ/ИВЛ по протоколу ОРДС',r:'Метилпреднизолон 40–80 мг в/в 1 раз в сутки; комбинация с НИВЛ или инвазивной ИВЛ по показаниям',ev:'B',ref:'GOLD 2024 / ATS'}]
},
covid:{
  label:'COVID-19',
  mild:    [{d:'Без потребности в кислороде — ГКС ПРОТИВОПОКАЗАНЫ (повышают летальность)',r:'Применение кортикостероидов не показано при легком течении COVID-19 без потребности в оксигенотерапии',ev:'A',ref:'Исследование RECOVERY — повышение летальности в группе без оксигенотерапии'}],
  moderate:[{r:'Дексаметазон 6 мг per os или в/в 1 раз в сутки × 10 дней (при потребности в дополнительном O₂)',ev:'A',ref:'Исследование RECOVERY, NEJM 2021 — NNT ~25 для группы оксигенотерапии'}],
  severe:  [{r:'Дексаметазон 6 мг в/в 1 раз в сутки × 10 дней (или до выписки из стационара)',ev:'A',ref:'Исследование RECOVERY — NNT ~8 для пациентов на инвазивной ИВЛ'},{d:'Альтернатива при недоступности дексаметазона',r:'Гидрокортизон 50 мг в/в каждые 8 ч или метилпреднизолон 32 мг/сут',ev:'A',ref:'Метаанализ ВОЗ REACT 2020'}],
  lifethreatening:[{r:'Дексаметазон 6 мг в/в 1 раз в сутки × 10 дней + рассмотреть тоцилизумаб или барицитиниб при цитокиновом шторме',ev:'A',ref:'RECOVERY 2021; ACTT-2 / WHO Solidarity'}]
},
op:{
  label:'Организующаяся пневмония (ОП / КОП)',
  mild:    [{r:'Преднизолон 0.5 мг/кг/сут × 4–6 недель, далее медленное снижение в течение 6 месяцев',ev:'B',ref:'Клинические рекомендации ATS/ERS по ИЗЛ'}],
  moderate:[{r:'Преднизолон 0.75–1 мг/кг/сут (макс. 60 мг) × 4–8 недель, затем медленная ступенчатая отмена за 6–12 месяцев',ev:'B',ref:'ATS/ERS; Travis WD et al.'}],
  severe:  [{d:'В/в индукция с переходом на per os',r:'Метилпреднизолон 1 мг/кг в/в 1 раз в сутки × 3–5 дней → Преднизолон 1 мг/кг/сут × 4–8 недель → медленная отмена 6–12 месяцев',ev:'B',ref:'ATS/ERS ILD Guidelines 2022'}],
  lifethreatening:[{r:'Метилпреднизолон 1000 мг в/в × 3 дня → Преднизолон 1 мг/кг/сут; рассмотреть ВВИГ при рефрактерности',ev:'C',ref:'Консенсус экспертов'}]
},
ici_lung:{
  label:'Пневмонит на фоне ингибиторов контрольных точек (ИКТ)',
  mild:    [{r:'Временно приостановить ИКТ. Преднизолон 1 мг/кг/сут при персистировании токсичности Grade 2 более 1–2 недель',ev:'B',ref:'ESMO/SITC ICI Toxicity Guidelines 2023'}],
  moderate:[{r:'Приостановить ИКТ. Преднизолон 1–2 мг/кг/сут; ступенчатая отмена в течение 4–6 недель',ev:'B',ref:'ESMO 2023; SITC 2021'}],
  severe:  [{r:'Полная отмена ИКТ навсегда. Метилпреднизолон 2 мг/кг/сут в/в; при отсутствии ответа через 48 ч: добавить инфликсимаб 5 мг/кг или ВВИГ',ev:'B',ref:'ESMO 2023 Grade 3–4'}],
  lifethreatening:[{r:'ОРИТ. Метилпреднизолон 2 мг/кг в/в + инфликсимаб 5 мг/кг в/в немедленно + ВВИГ 2 г/кг за 5 дней',ev:'C',ref:'Консенсус экспертов; ESMO 2023'}]
},
gca:{
  label:'Гигантоклеточный артериит (ГКА)',
  mild:    [{d:'Истинно легких форм не существует — высокий риск необратимой слепоты',r:'Преднизолон 1 мг/кг/сут (минимум 40–60 мг/сут) × 4 недели, затем медленная ступенчатая отмена',ev:'A',ref:'ACR/EULAR GCA 2021'}],
  moderate:[{r:'Преднизолон 1 мг/кг/сут (макс. 60 мг) × 4 недели, затем отмена в течение 12–18 месяцев',ev:'A',ref:'ACR/EULAR GCA 2021'},{d:'Тоцилизумаб ускоряет отмену',r:'Рассмотреть тоцилизумаб 162 мг п/к 1 раз в неделю для ускорения отмены ГКС и снижения кумулятивной дозы',ev:'A',ref:'Исследование GiACTA'}],
  severe:  [{d:'Нарушения зрения / амавроз — неотложное состояние',r:'Метилпреднизолон 500–1000 мг в/в капельно × 3 дня ПЕРВООЧЕРЕДНО → Преднизолон 1 мг/кг/сут',ev:'A',ref:'ACR/EULAR GCA 2021'}],
  lifethreatening:[{r:'Метилпреднизолон 1000 мг в/в × 3–5 дней + консультация офтальмолога/ревматолога + тоцилизумаб',ev:'A',ref:'ACR/EULAR 2021'}]
},
pmr:{
  label:'Ревматическая полимиалгия (РПМ)',
  mild:    [{r:'Преднизолон 12.5–15 мг/сут per os; быстрое купирование симптомов подтверждает диагноз',ev:'A',ref:'EULAR/ACR PMR Guidelines 2015'}],
  moderate:[{r:'Преднизолон 15–25 мг/сут × 4 недели → снижение на 2.5 мг каждые 2–4 недели до 10 мг/сут → затем на 1 мг каждые 4–8 недель',ev:'A',ref:'EULAR 2015'}],
  severe:  [{d:'Высокая воспалительная активность (СОЭ >60, СРБ >50)',r:'Преднизолон 20–25 мг/сут; рассмотреть метотрексат 10–15 мг/нед как стероидсберегающий агент',ev:'B',ref:'EULAR 2015'}],
  lifethreatening:[{d:'Исключить гигантоклеточный артериит (ассоциирован в 15–20% случаев)',r:'При головных болях, нарушении зрения, симптоме "перемежающейся челюсти" — вести по протоколу ГКА (60 мг/сут или пульс-терапия)',ev:'A',ref:'ACR/EULAR 2021'}]
},
sle:{
  label:'Системная красная волчанка (СКВ)',
  mild:    [{r:'Преднизолон ≤7.5 мг/сут per os + гидроксихлорохин 5 мг/кг/сут (базис для всех пациентов с СКВ)',ev:'A',ref:'EULAR SLE Guidelines 2023'}],
  moderate:[{r:'Преднизолон 0.5 мг/кг/сут × 4 недели; добавить азатиоприн, ММФ или белимумаб',ev:'A',ref:'EULAR 2023'}],
  severe:  [{d:'Люпус-нефрит Class III/IV, тяжелые цитопении, цереброваскулит',r:'Метилпреднизолон 500–1000 мг в/в капельно × 3 дня → Преднизолон 0.5–0.7 мг/кг/сут + микофенолата мофетил (ММФ) или циклофосфамид',ev:'A',ref:'EULAR/EDTA Lupus Nephritis 2019'}],
  lifethreatening:[{d:'Катастрофический АФС, диффузный альвеолярный геморраж, кома',r:'Пульс МП 1000 мг в/в × 3 дня + плазмаферез + ВВИГ 2 г/кг + антикоагуляция гепарином',ev:'B',ref:'Консенсус по CAPS / EULAR 2023'}]
},
anca:{
  label:'АНЦА-ассоциированные васкулиты (ГПА, ЭГПА, МПА)',
  mild:    [{d:'Локализованная форма без органных поражений',r:'Преднизолон 0.5–0.75 мг/кг/сут + метотрексат или микофенолата мофетил',ev:'B',ref:'ACR/EULAR ANCA 2022'}],
  moderate:[{r:'Преднизолон 1 мг/кг/сут (макс. 60–80 мг) + ритуксимаб 375 мг/м² × 4 нед или циклофосфамид; снижение дозы по протоколу PEXIVAS',ev:'A',ref:'ACR/EULAR 2022; PEXIVAS'}],
  severe:  [{d:'Быстропрогрессирующий гломерулонефрит (БПГН), легочное кровотечение',r:'Метилпреднизолон 500–1000 мг в/в × 3 дня → редуцированный протокол преднизолона PEXIVAS (цель <5 мг/сут к 3 месяцам) + ритуксимаб',ev:'A',ref:'PEXIVAS Trial, NEJM 2020'}],
  lifethreatening:[{r:'МП 1000 мг в/в × 3 дня + ритуксимаб + плазмаферез (при анти-ГБМ синдроме или креатинине >500 мкмоль/л) + ИВЛ при альвеолярном кровотечении',ev:'B',ref:'ACR/EULAR 2022'}]
},
myositis:{
  label:'Воспалительные миопатии (полимиозит / дерматомиозит)',
  mild:    [{r:'Преднизолон 0.5 мг/кг/сут + ранний старт азатиоприна или метотрексата',ev:'B',ref:'EULAR/ACR Myositis 2019'}],
  moderate:[{r:'Преднизолон 1 мг/кг/сут (макс. 80 мг) × 4–6 недель → постепенное снижение на 5 мг каждые 2–4 недели при снижении КФК',ev:'A',ref:'EULAR 2019'}],
  severe:  [{d:'Дисфагия, слабость дыхательной мускулатуры, быстропрогрессирующее ИЗЛ (анти-MDA5)',r:'Метилпреднизолон 1000 мг в/в × 3 дня → Преднизолон 1 мг/кг/сут + ингибиторы кальциневрина (такролимус) или циклофосфамид',ev:'B',ref:'EULAR 2019'}],
  lifethreatening:[{r:'МП 1000 мг в/в × 3–5 дней + ВВИГ 2 г/кг за 2–5 дней + плазмаферез при анти-MDA5 с быстропрогрессирующим ИЗЛ',ev:'C',ref:'Консенсус экспертов'}]
},
ra:{
  label:'Ревматоидный артрит (мост-терапия)',
  mild:    [{d:'Моноартрит / олигоартрит',r:'Внутрисуставное введение триамцинолона гексацетонида 20–40 мг (избегать системных ГКС при возможности)',ev:'A',ref:'EULAR RA Guidelines 2022'}],
  moderate:[{d:'Мост-терапия до развития эффекта БПВП',r:'Преднизолон 5–10 мг/сут per os; отмена в течение 3 месяцев по мере начала действия метотрексата',ev:'A',ref:'EULAR RA 2022 — ГКС только как краткосрочный мост'}],
  severe:  [{d:'Активный полиартрит, эрозивный процесс, мост к генно-инженерным БПВП',r:'Преднизолон 15–20 мг/сут; рассмотреть в/м триамцинолон 80 мг при невозможности приема per os; полная отмена за 3–6 месяцев',ev:'A',ref:'EULAR 2022'}],
  lifethreatening:[{d:'Ревматоидный васкулит / тяжелый перикардит',r:'Метилпреднизолон 500–1000 мг в/в × 3 дня; терапия по протоколу системных васкулитов',ev:'B',ref:'EULAR 2022'}]
},
ms:{
  label:'Обострение рассеянного склероза',
  mild:    [{d:'Легкое обострение без нарушения функций — возможно динамическое наблюдение',r:'Рассмотреть метилпреднизолон 1000 мг в/в × 3 дня при функционально значимых симптомах',ev:'A',ref:'AAN/ECTRIMS — ускоряет восстановление, не влияет на долгосрочную инвалидизацию'}],
  moderate:[{r:'Метилпреднизолон 1000 мг в/в 1 раз в сутки × 3–5 дней (ступенчатая отмена не требуется)',ev:'A',ref:'AAN 2018; ECTRIMS 2014. Пероральный МП 625 мг/сут не уступает в/в форме (исследование COPOUSEP)'}],
  severe:  [{r:'Метилпреднизолон 1000 мг в/в × 5 дней; при неполном ответе через 3 недели — плазмаферез (5–7 сеансов)',ev:'A',ref:'AAN; Keegan BM et al. (терапевтический плазмаферез)'}],
  lifethreatening:[{d:'Опухолеподобный РС (тумефактивный), вариант Марбурга',r:'МП 1000 мг в/в × 5 дней + плазмаферез 5–7 сеансов + мониторинг в нейро-ОРИТ',ev:'C',ref:'Консенсус экспертов'}]
},
adem:{
  label:'Аутоиммунный энцефалит / ОРЭМ (ADEM)',
  mild:    [{r:'Метилпреднизолон 1000 мг в/в × 3–5 дней → Преднизолон 1 мг/кг/сут × 4 недели → ступенчатая отмена за 3–6 месяцев',ev:'B',ref:'Рекомендации AAN по аутоиммунному энцефалиту 2021'}],
  moderate:[{r:'МП 1000 мг в/в × 5 дней → Преднизолон 1 мг/кг/сут × 4–6 недель → отмена за 6 месяцев',ev:'B',ref:'AAN 2021; ECTRIMS'},{d:'Добавить ВВИГ при неполном ответе',r:'При отсутствии четкой динамики к 5-му дню: ВВИГ 2 г/кг за 5 дней или плазмаферез',ev:'B',ref:'AAN 2021'}],
  severe:  [{r:'МП 1000 мг в/в × 5 дней + ВВИГ 2 г/кг одновременно; мониторинг в условиях ОРИТ',ev:'B',ref:'AAN 2021'}],
  lifethreatening:[{r:'Трехкомпонентная терапия: МП 1000 мг в/в × 5 дней + ВВИГ 2 г/кг + плазмаферез. Ритуксимаб при рефрактерном течении.',ev:'C',ref:'Консенсус экспертов; AAN 2021'}]
},
uc:{
  label:'Язвенный колит (тяжелая атака — ТЯК)',
  mild:    [{r:'Преднизолон 40 мг/сут per os; рассмотреть пероральный будесонид ММХ 9 мг/сут при легком/умеренном течении',ev:'A',ref:'Клинические рекомендации ECCO 2023'}],
  moderate:[{r:'Преднизолон 40 мг/сут per os; при отсутствии эффекта через 3–5 дней — госпитализация для в/в терапии',ev:'A',ref:'ECCO 2023'}],
  severe:  [{d:'Критерии Truelove & Witts: >6 дефекаций с кровью в сутки + системные проявления',r:'Гидрокортизон 100 мг в/в каждые 6 ч × 3–5 дней (протокол Truelove & Witts)',ev:'A',ref:'ECCO 2023; Truelove & Witts landmark'},{d:'Оценка эффективности на 3-и сутки',r:'При неэффективности к 3-м суткам: добавить циклоспорин 2 мг/кг/сут или инфликсимаб 5 мг/кг; колэктомия при неудаче к 7-м суткам',ev:'A',ref:'ECCO 2023; критерии Oxford/Ho'}],
  lifethreatening:[{d:'Токсический мегаколон, угроза перфорации',r:'Гидрокортизон 100 мг в/в каждые 6 ч + экстренная консультация колопроктолога; экстренная колэктомия при перфорации или мегаколоне',ev:'A',ref:'ECCO 2023; BSG Guidelines'}]
},
crohn:{
  label:'Болезнь Крона (активное обострение)',
  mild:    [{r:'Преднизолон 40 мг/сут per os × 4 недели со снижением по 5 мг/неделю. Либо будесонид 9 мг/сут при илеоцекальной локализации (меньше системных эффектов)',ev:'A',ref:'ECCO 2023'}],
  moderate:[{r:'Преднизолон 40–60 мг/сут × 4–8 недель; снижение по 5 мг/неделю. Ранний старт азатиоприна или метотрексата как стероидсберегающей базы',ev:'A',ref:'ECCO 2023 — ГКС не применяются для поддержания ремиссии'}],
  severe:  [{r:'Преднизолон 60 мг/сут per os или метилпреднизолон 40 мг/сут в/в; настоятельно рекомендована генно-инженерная биологическая терапия (инфликсимаб, адалимумаб)',ev:'A',ref:'ECCO 2023'}],
  lifethreatening:[{d:'Септические осложнения, кишечная непроходимость, свищи',r:'Метилпреднизолон 40–60 мг/сут в/в; срочная консультация хирурга; голод + парентеральное питание',ev:'B',ref:'ECCO 2023; ESPEN'}]
},
shock:{
  label:'Септический шок',
  mild:    [{d:'Септический шок по определению требует вазопрессоров — легкой категории нет',r:'Не применимо: септический шок всегда требует вазопрессоров. Стероиды показаны при дозе норадреналина >0.25 мкг/кг/мин.',ev:'A',ref:'Surviving Sepsis Campaign 2021'}],
  moderate:[{d:'Вазопрессор-зависимый шок (норадреналин 0.1–0.25 мкг/кг/мин)',r:'Гидрокортизон 200 мг/сут в/в непрерывной инфузией или по 50 мг в/в каждые 6 ч',ev:'B',ref:'Surviving Sepsis 2021 (Класс 2B); исследование ADRENAL NEJM 2018'}],
  severe:  [{r:'Гидрокортизон 200 мг/сут в/в + Флудрокортизон 50 мкг per os / зонд 1 раз в сутки',ev:'A',ref:'Исследование APROCCHSS, NEJM 2018 — достоверное снижение летальности при комбинации ГК+Флудрокортизон'},{d:'Длительность: до стабилизации гемодинамики',r:'Продолжать до прекращения потребности в вазопрессорах × 24 ч, затем ступенчатая отмена в течение 48 ч',ev:'A',ref:'Surviving Sepsis 2021'}],
  lifethreatening:[{r:'Гидрокортизон 200 мг/сут в/в + флудрокортизон 50 мкг/сут. При рефрактерности: исключить надпочечниковый криз (случайный кортизол). Метиленовый синий 1.5–2 мг/кг при катехоламин-рефрактерной вазоплегии.',ev:'A',ref:'APROCCHSS; Surviving Sepsis 2021'}]
},
vasoplegia:{
  label:'Вазоплегический синдром (после ИК)',
  mild:    [{r:'Норадреналин — первая линия. При дозе НА >0.1 мкг/кг/мин: добавить вазопрессин 0.03 Ед/мин. Гидрокортизон 200 мг/сут в/в при рефрактерности.',ev:'B',ref:'Bojar RM 6th ed; Консенсус по вазоплегии после кардиохирургических операций'}],
  moderate:[{r:'Гидрокортизон 200 мг/сут в/в (50 мг каждые 6 ч или непрерывная инфузия). Вазопрессин 0.03 Ед/мин. Рассмотреть метиленовый синий 1.5 мг/кг в/в при персистировании.',ev:'B',ref:'Bojar RM; Consensus statement on vasoplegia 2019'}],
  severe:  [{r:'Гидрокортизон 300 мг/сут в/в + вазопрессин 0.04 Ед/мин + метиленовый синий 1.5–2 мг/кг в/в. Исключить острый надпочечниковый криз. Отмена по мере снижения вазопрессоров.',ev:'B',ref:'Менеджмент SIRS и вазоплегии после ИК; Bojar 6th ed'}],
  lifethreatening:[{r:'Трехкомпонентная вазопрессорная поддержка + гидрокортизон 300 мг/сут + метиленовый синий. При постреакции на протамин: адреналин + дифенгидрамин (анафилаксия). Веноартериальная ЭКМО при рефрактерном кардиогенном шоке.',ev:'C',ref:'Консенсус экспертов; Bojar RM'}]
},
adrenal_crisis:{
  label:'Острая надпочечниковая недостаточность (надпочечниковый криз)',
  mild:    [{d:'Продромальный период / правила интеркуррентных заболеваний',r:'Удвоить пероральную дозу гидрокортизона на период лихорадки/болезни. При рвоте (невозможности приема per os): гидрокортизон 100 мг в/м немедленно и экстренная госпитализация.',ev:'A',ref:'Endocrine Society AI CPG 2016'}],
  moderate:[{r:'Гидрокортизон 100 мг в/в болюс → 50 мг в/в каждые 6–8 ч + 0.9% NaCl 500–1000 мл в/в',ev:'A',ref:'Endocrine Society 2016; ESE 2020'}],
  severe:  [{r:'Гидрокортизон 100 мг в/в болюс НЕМЕДЛЕННО (не дожидаясь результатов кортизола) → 200 мг/сут непрерывной инфузией или 50 мг каждые 6 ч. 0.9% NaCl 1000 мл за 30–60 мин. Лечение провоцирующей причины.',ev:'A',ref:'Endocrine Society AI CPG 2016'},{d:'Мониторинг',r:'Гликемия ежечасно; электролиты (Na/K) каждые 4–6 ч; постоянный мониторинг АД. Переход на per os при стабилизации (24–48 ч).',ev:'A',ref:'Endocrine Society 2016'}],
  lifethreatening:[{r:'Гидрокортизон 100 мг в/в болюс stat + 200 мг/сут постоянная инфузия + 2 л 0.9% NaCl. 40% глюкоза при гликемии <3.5 ммоль/л. Госпитализация в ОРИТ. Санация триггера (сепсис, ОИМ, операция).',ev:'A',ref:'Endocrine Society 2016; ESE 2020'}]
},
transplant_reject:{
  label:'Острое клеточное отторжение трансплантата сердца',
  mild:    [{d:'Grade 1R — при гемодинамической стабильности',r:'Усиление пероральной иммуносупрессии; увеличение преднизолона до 1 мг/кг/сут × 3–5 дней со снижением до поддерживающей дозы',ev:'B',ref:'ISHLT 2010; обновление 2016'}],
  moderate:[{d:'Grade 2R',r:'Метилпреднизолон 500 мг в/в × 3 дня → Преднизолон 1 мг/кг/сут × 2 недели → ступенчатая отмена до поддерживающей дозы за 4–6 недель',ev:'B',ref:'ISHLT 2010'}],
  severe:  [{d:'Grade 2R/3R с гемодинамической компрометацией',r:'Метилпреднизолон 1000 мг в/в × 3 дня; рассмотреть антитимоцитарный глобулин (АТГ) при стероид-рефрактерном отторжении; механическая поддержка (ВАБК/ЭКМО) по показаниям',ev:'B',ref:'ISHLT 2010; Kobashigawa JA'}],
  lifethreatening:[{d:'Гемодинамический коллапс / Гуморальное отторжение (AMR)',r:'МП 1000 мг в/в × 3 дня + ВВИГ 2 г/кг + плазмаферез (5–7 сеансов) при AMR. ВАБК / ВА-ЭКМО как мост к восстановлению или ретрансплантации.',ev:'C',ref:'ISHLT 2010; консенсус по AMR 2017'}]
},
anaphylaxis:{
  label:'Анафилаксия',
  mild:    [{d:'Эпинефрин (адреналин) ВСЕГДА препарат первой линии. Стероиды — лишь адъювант.',r:'Гидрокортизон 200 мг в/в (адъювантно к адреналину); профилактика второй (двухфазной) волны',ev:'B',ref:'WAO Anaphylaxis Guidelines 2020 — ГКС не являются заменой адреналина'}],
  moderate:[{r:'Эпинефрин (адреналин) в/м 0.5 мг ПЕРВООЧЕРЕДНО, затем гидрокортизон 200 мг в/в или метилпреднизолон 125 мг в/в',ev:'B',ref:'WAO 2020; EAACI 2021'}],
  severe:  [{r:'Непрерывная инфузия адреналина + гидрокортизон 200 мг в/в каждые 6 ч. Наблюдение в ОРИТ минимум 24 ч для исключения двухфазной реакции.',ev:'B',ref:'WAO 2020; EAACI 2021 — двухфазные реакции развиваются в 1–20% случаев'}],
  lifethreatening:[{d:'Рефрактерный анафилактический шок / сосудистый коллапс',r:'Инфузия адреналина + норадреналин + гидрокортизон 200 мг каждые 4 ч. ВА-ЭКМО при остановке кровообращения.',ev:'C',ref:'Консенсус экспертов; WAO 2020'}]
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
      if (!confirm('⚠️ Обнаружена активная несанированная инфекция. Назначение системных кортикостероидов в высоких дозах относительно противопоказано без одновременной этиотропной антимикробной терапии. Продолжайте только после начала адекватной антибиотикотерапии или если клиническая польза превышает инфекционные риски. Продолжить?')) return;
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

  const sevLabelsRu = {
    mild: 'Легкая степень тяжести',
    moderate: 'Средняя степень тяжести',
    severe: 'Тяжелое течение',
    lifethreatening: 'Жизнеугрожающее состояние (ОРИТ)'
  };
  const sevTitle = sevLabelsRu[wizSev] || wizSev;

  let html = '<h3>' + proto.label + ' &mdash; ' + sevTitle + '</h3>';

  // Предупреждения по беременности
  if (preg === 'yes') {
    html += '<div class="box box-purple"><strong>🤰 Беременность:</strong> предпочтительны гидрокортизон и преднизолон (высокая плацентарная инактивация ферментом 11β-ГСД2). Избегать дексаметазона/бетаметазона, за исключением случаев намеренной индукции созревания легких плода. Необходим строгий мониторинг гестационного диабета и преэклампсии.</div>';
  }
  if (liver === 'severe') {
    html += '<div class="box box-amber"><strong>⚠️ Тяжелая печеночная недостаточность:</strong> использовать преднизолон напрямую (НЕ преднизон, требующий активации в печени). Гидрокортизон и метилпреднизолон также являются безопасными альтернативами.</div>';
  }
  if (dm === 'yes') {
    html += '<div class="box box-red"><strong>📊 Сахарный диабет:</strong> прогнозируется выраженная постпрандиальная гипергликемия. Контроль гликемии каждые 4–6 часов. Рассмотреть введение НПХ-инсулина в обеденное время при утреннем приеме ГКС либо инфузию инсулина через перфузор при высоких дозах.</div>';
  }

  regimens.forEach((reg, i) => {
    html += '<div class="regimen-block">';
    if (reg.d) html += '<div class="reg-label">Вариант ' + (i+1) + (reg.d ? ' — ' + reg.d : '') + '</div>';
    html += '<div style="font-size:14px;margin:4px 0">' + reg.r + '</div>';
    html += '<div style="margin-top:6px"><span class="ev-pill ev-' + (reg.ev||'C') + '">Уровень ' + (reg.ev||'C') + '</span> <span style="font-size:11px;color:var(--muted)">' + (reg.ref||'') + '</span></div>';
    // Расчет на массу тела
    if (reg.r.includes('мг/кг') || reg.r.includes('mg/kg')) {
      const match = reg.r.match(/([\d.]+)\s*(?:мг\/кг|mg\/kg)/);
      if (match) {
        const calc = (parseFloat(match[1]) * wt).toFixed(0);
        html += '<div style="font-size:11.5px;color:var(--cyan);margin-top:4px">🩺 Расчетная доза на массу ' + wt + ' кг: ' + calc + ' мг/сут</div>';
      }
    }
    html += '</div>';
  });

  html += '<div class="box box-cyan" style="margin-top:12px"><strong>⚠️ Клиническое примечание:</strong> Представленные схемы являются алгоритмической выжимкой доказательных клинических рекомендаций. Они не заменяют врачебного суждения и индивидуальной клинической оценки. Перед назначением сверяйтесь с локальными формулярами и протоколами медицинской организации.</div>';

  document.getElementById('wizResultContent').innerHTML = html;
}

// ══ STEROID DATA ═══════════════════════════════════════════════
const GC = {
  Hydrocortisone:     { equiv: 20, gc: 1, mc: 1, nameRu: 'Гидрокортизон' },
  Cortisone:          { equiv: 25, gc: 0.8, mc: 0.8, nameRu: 'Кортизон' },
  Prednisone:         { equiv: 5, gc: 4, mc: 0.8, nameRu: 'Преднизолон/Преднизон' },
  Methylprednisolone: { equiv: 4, gc: 5, mc: 0.5, nameRu: 'Метилпреднизолон' },
  Triamcinolone:      { equiv: 4, gc: 5, mc: 0, nameRu: 'Триамцинолон' },
  Dexamethasone:      { equiv: 0.75, gc: 25, mc: 0, nameRu: 'Дексаметазон' },
  Betamethasone:      { equiv: 0.6, gc: 27.5, mc: 0, nameRu: 'Бетаметазон' }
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

  const fromRu = fromData.nameRu || from;
  const toRu   = toData.nameRu || to;

  const div = document.getElementById('convResult');
  div.style.display = 'block';
  document.getElementById('convMainResult').textContent =
    toRu + ': ' + result.toFixed(2) + ' мг/сут';
  document.getElementById('convDetails').innerHTML =
    'Преднизолон-эквивалент: <strong>' + predEquiv.toFixed(1) + ' мг/сут</strong><br>' +
    fromRu + ' ' + dose + ' мг &rarr; Преднизолон-эквив. ' + predEquiv.toFixed(1) +
    ' мг &rarr; ' + toRu + ' ' + result.toFixed(2) + ' мг<br>' +
    '<small>Относительная ГКС-активность: ' + fromRu + ' ' + fromData.gc + 'x | ' + toRu + ' ' + toData.gc +
    'x (относительно гидрокортизона = 1)</small>';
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
    explanation.push('Длительность терапии <3 недель — клинически значимая супрессия оси ГГН маловероятна у большинства пациентов. Исключения: повторные частые курсы, вечерний прием, сверхвысокие мегадозы, кушингоидный фенотип.');
  } else if (predEquiv < 10) {
    risk = 'low';
    explanation.push('Суточная доза менее 10 мг преднизолон-эквивалента — низкий риск подавления оси ГГН.');
  } else if (predEquiv >= 20 || (predEquiv >= 10 && timing !== 'morning' && timing !== 'altday')) {
    risk = 'high';
    explanation.push('Доза ≥20 мг преднизолон-эквивалента ИЛИ дробный/вечерний прием ≥10 мг длительностью более 3 недель — высокая вероятность глубокой супрессии оси ГГН.');
  } else {
    risk = 'intermediate';
    explanation.push('Доза 10–20 мг преднизолон-эквивалента на протяжении >3 недель — промежуточный риск супрессии оси ГГН.');
  }

  if (timing === 'altday') {
    risk = risk === 'high' ? 'intermediate' : 'low';
    explanation.push('Прием через день снижает риск супрессии оси ГГН на одну категорию.');
  }
  if (timing === 'evening') {
    explanation.push('Вечерний прием максимально подавляет физиологический ночной пик КРГ/АКТГ — наивысший риск супрессии для данной дозы.');
  }

  let pjpNote = '';
  if (predEquiv >= 20 && weeks >= 4) {
    pjpNote = '<br><span style="color:var(--amber);font-weight:700">⚠️ Показана медикаментозная профилактика PJP:</span> доза ≥20 мг преднизолон-эквивалента/сут продолжительностью ≥4 недель → Ко-тримоксазол 480 мг/сут. Также показан скрининг ВГВ (HBsAg, anti-HBc) и туберкулеза (IGRA) перед длительной терапией.';
  } else if (predEquiv >= 10 && weeks >= 4) {
    pjpNote = '<br><span style="color:var(--muted)">Рассмотреть профилактику PJP при одновременном назначении дополнительных иммуносупрессантов (ритуксимаб, микофенолат, цитостатики).</span>';
  }
  const labels = { low: '🟢 Низкий риск супрессии', intermediate: '🟡 Промежуточный риск', high: '🔴 Высокий риск супрессии' };
  const colours = { low: 'risk-low', intermediate: 'risk-mid', high: 'risk-high' };
  const advice = {
    low: 'Ступенчатая отмена по эндокринным показаниям, как правило, не требуется. Возможна быстрая редукция дозы или одномоментное прекращение.',
    intermediate: 'Рекомендована плавная ступенчатая отмена. Перед полной отменой показана оценка базального утреннего кортизола (08:00) или проба с синактеном.',
    high: 'Строго обязательна медленная структурированная ступенчатая отмена. Контроль утреннего кортизола при снижении дозы до <5 мг/сут. Пациент должен иметь при себе карточку стероидной терапии (Steroid Card).'
  };

  const div = document.getElementById('hpaResult');
  div.style.display = 'block';
  document.getElementById('hpaMainResult').innerHTML =
    '<span class="' + colours[risk] + '">' + labels[risk] + '</span>';
  document.getElementById('hpaDetails').innerHTML =
    'Преднизолон-эквивалент: <strong>' + predEquiv.toFixed(1) + ' мг/сут</strong> × ' + weeks + ' нед.<br>' +
    explanation.join(' ') + '<br><br>' +
    '<strong>Клиническая тактика:</strong> ' + advice[risk] +
    pjpNote;
}

// ══ PERIOPERATIVE STRESS DOSE ══════════════════════════════════
function calcStressDose() {
  const dose    = parseFloat(document.getElementById('sdDose').value);
  const risk    = document.getElementById('sdRisk').value;
  const surgery = document.getElementById('sdSurgery').value;

  const div = document.getElementById('sdResult');
  div.style.display = 'block';

  let regimen = '', note = '';

  if (risk === 'low') {
    regimen = 'Продолжить стандартную утреннюю дозу кортикостероида. Дополнительное периоперационное стресс-дозирование не требуется.';
    note = 'Низкий риск супрессии оси ГГН — собственный надпочечниковый резерв достаточен для перенесения операционной травмы.';
  } else {
    const protocols = {
      minor:    'Принять обычную утреннюю дозу. Дополнительное введение ГКС не требуется. Контроль АД и признаков гиповолемии.',
      moderate: 'Гидрокортизон 50 мг в/в при вводной анестезии + 25 мг в/в каждые 8 ч в течение 24 ч, затем возврат к стандартной дозе.',
      major:    'Гидрокортизон 100 мг в/в при индукции + 50 мг в/в каждые 8 ч в течение 48–72 ч, затем быстрое снижение до обычной дозы за 1–3 дня.',
      cardiac:  'Гидрокортизон 100 мг в/в при индукции анестезии + 50 мг в/в каждые 6–8 ч в течение 48–72 ч (в условиях ИК). В ряде современных центров используется редуцированный протокол: 100 мг на индукции + 50 мг каждые 8 ч только в первые 24 ч. Возврат к привычной дозе при стабилизации гемодинамики. ⚠️ Сверяйтесь с локальным протоколом кардиоанестезиологии и ОРИТ.'
    };
    regimen = protocols[surgery];
    note = 'Источник: Клинические рекомендации Endocrine Society по периоперационному ведению надпочечниковой недостаточности 2024. Гидрокортизон предпочтителен благодаря наличию минералокортикоидного действия. Снижать дозу до базисной по мере стабилизации состояния.';
  }

  const surgeryRu = {
    minor: 'Малая операция:',
    moderate: 'Средняя операция:',
    major: 'Большая полостная операция:',
    cardiac: 'Кардиохирургическое вмешательство (с ИК):'
  };

  document.getElementById('sdMainResult').textContent = surgeryRu[surgery] || 'Хирургическое вмешательство:';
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
  const predEquivMg = weight * protocol;
  const actualMg = predEquivMg / 5 * drugData.equiv;
  const tablets5 = Math.round(actualMg / 5);
  const drugRu = drugData.nameRu || drug;

  const div = document.getElementById('wbResult');
  div.style.display = 'block';
  document.getElementById('wbMainResult').textContent =
    actualMg.toFixed(1) + ' мг/сут (' + drugRu + ')';
  document.getElementById('wbDetails').innerHTML =
    'Преднизолон-эквивалент: <strong>' + predEquivMg.toFixed(1) + ' мг/сут</strong> (' + protocol + ' мг/кг/сут)<br>' +
    drugRu + ': ' + actualMg.toFixed(1) + ' мг/сут' +
    (drug === 'Prednisone' ? ' ≈ ' + tablets5 + ' таб. по 5 мг в сутки' : '') + '<br>' +
    '<small>Расчет основан на фактической массе тела. У пациентов с выраженным ожирением (ИМТ >35 кг/м²) рассмотрите расчет на идеальную массу тела (IBW) для исключения передозировки.</small>';
}

// ══ TAPER GENERATOR ══════════════════════════════════════════
const condCfg = {
  fast:      { noTaper:true, note:'Короткий курс: одномоментная резкая отмена оправдана у большинства пациентов. Возобновите базисные ингаляционные ГКС. При повторных частых курсах или кушингоидном фенотипе проведите индивидуальную оценку.' },
  gca:       { stepFn:d=>d>30?5:d>15?2.5:d>5?1:0.5, daysFn:d=>d>20?14:28, minDose:0,
               note:'ГКА: сверхмедленная ступенчатая отмена в течение 12–24 месяцев (ACR/EULAR 2021). Ежемесячный контроль СРБ/СОЭ. Тоцилизумаб позволяет быстрее снизить дозу. Минимальная длительность терапии 12 месяцев.' },
  pmr:       { stepFn:d=>d>15?2.5:d>10?2.5:d>5?1:0.5, daysFn:d=>d>10?28:56, minDose:0,
               note:'РПМ: снижение на 2.5 мг каждые 4 недели до 10 мг/сут, затем по 1 мг каждые 4–8 недель (EULAR 2015). Рецидивы возникают примерно у 50% больных. Контроль СОЭ/СРБ ежемесячно. Общая длительность 12–24 месяца.' },
  sle:       { stepFn:d=>d>30?5:d>15?2.5:d>5?1:0.5, daysFn:d=>28, minDose:5,
               note:'СКВ часто требует длительной низкодозовой поддерживающей терапии (≤5 мг/сут). Полная отмена не всегда достижима. Гидроксихлорохин обязателен как базисный стероидсберегающий препарат.' },
  anca:      { stepFn:d=>d>20?5:d>10?2.5:d>5?1:0.5, daysFn:d=>14, minDose:0,
               note:'АНЦА-васкулиты (протокол PEXIVAS): целевая доза <5 мг/сут к 3 месяцам (ACR/EULAR 2022). Ритуксимаб или азатиоприн как стероидсберегающие компоненты.' },
  op:        { stepFn:d=>d>40?10:d>20?10:d>10?5:2.5, daysFn:d=>28, minDose:0,
               note:'Организующаяся пневмония: медленная отмена в течение 6–12 месяцев. Высокий риск рецидивов при ускоренном темпе. Контрольная КТ ОГК через 3 и 6 месяцев.' },
  transplant:{ stepFn:d=>d>20?5:2.5, daysFn:d=>14, minDose:5,
               note:'Протоколы трансплантации варьируют в зависимости от органа и трансплант-центра. Не модифицировать без согласования с трансплантологом! Риск криза отторжения при быстрой отмене.' },
  standard:  { stepFn:d=>d>40?10:d>20?5:d>10?2.5:d>5?1:0.5, daysFn:d=>d>20?7:d>10?14:28, minDose:0,
               note:'Общесоматическая схема отмены. Корректируйте скорость снижения с учетом активности болезни, симптоматики и восстановления оси ГГН.' }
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
  const drugRu = drugData.nameRu || drug;

  if (cfg.noTaper) {
    document.getElementById('tapResult').style.display = 'block';
    document.getElementById('tapContent').innerHTML =
      '<div class="result-main" style="color:var(--green)">Ступенчатая отмена не требуется в большинстве случаев</div>' +
      '<div class="box box-green" style="margin-top:10px">' + cfg.note + '</div>' +
      '<div class="box box-amber"><strong>Исключения, требующие индивидуальной оценки:</strong> повторные частые курсы за последние 3 месяца · кушингоидный фенотип · вечерний или дробный прием · сверхвысокие ударные дозы (>80 мг/сут). При сомнениях: оцените утренний уровень кортизола крови.</div>';
    return;
  }

  if (duration < 3 && condition === 'fast') {
    document.getElementById('tapResult').style.display = 'block';
    document.getElementById('tapContent').innerHTML =
      '<div class="result-main" style="color:var(--green)">Ступенчатая отмена не требуется</div>' +
      '<p>Длительность курса менее 3 недель: препарат можно отменить одномоментно. Супрессия оси ГГН маловероятна.</p>';
    return;
  }

  // Генерация шагов отмены
  let schedule = [];
  let current = predEquivStart;
  let week = 0;
  week += duration;

  const getStep = (dose, cond) => cfg.stepFn(dose);
  const getDays = (dose, cond) => cfg.daysFn(dose);

  schedule.push({ week: week, dose: current, note: 'Стартовая доза (прием данной дозы в течение ' + duration + ' нед.)' });

  let safetyLimit = 0;
  while (current > 0 && safetyLimit < 60) {
    safetyLimit++;
    const step = getStep(current, condition);
    const days = getDays(current, condition);
    const weeks = Math.round(days / 7);
    const next = Math.max(0, Math.round((current - step) * 10) / 10);
    week += weeks;
    if (next <= 0) {
      schedule.push({ week: week, dose: 0, note: 'ПОЛНАЯ ОТМЕНА' });
      break;
    }
    schedule.push({ week: week, dose: next, note: weeks + (weeks === 1 ? ' неделя на этой дозе' : ' недели на этой дозе') });
    current = next;
  }

  // Пересчет в реальные дозы препарата
  let html = '<div class="result-main">Схема отмены ' + drugRu + ' — ' + schedule.length + ' этапов</div>';
  html += '<div class="result-sub" style="margin-bottom:12px">Старт: ' + startDose + ' мг/сут ' + drugRu +
    ' (' + predEquivStart.toFixed(1) + ' мг преднизолон-эквив.). Расчетная длительность: ~' + (week - duration) + ' недель до полной отмены.</div>';
  html += '<div class="tw" style="margin:0"><table class="taper-table">';
  html += '<thead><tr><th>Срок</th><th>Доза ' + drugRu + '</th><th>Преднизолон-эквив.</th><th>Инструкции и примечания</th></tr></thead><tbody>';

  schedule.forEach(s => {
    const actualDose = s.dose === 0 ? 0 : (s.dose / 5 * drugData.equiv);
    const cls = s.dose === 0 ? 'color:var(--red)' : s.dose <= 10 ? 'color:var(--amber)' : '';
    html += '<tr><td>Неделя ' + s.week + '</td><td style="' + cls + ';font-weight:700">' +
      (s.dose === 0 ? 'ОТМЕНА' : actualDose.toFixed(1) + ' мг/сут') + '</td><td>' +
      (s.dose === 0 ? '—' : s.dose.toFixed(1) + ' мг/сут') + '</td><td>' + s.note + '</td></tr>';
  });

  html += '</tbody></table></div>';
  html += '<div class="box box-amber" style="margin-top:10px"><strong>Примечание:</strong> Представлен алгоритмический ориентировочный расчет. Темп отмены должен индивидуально корректироваться в зависимости от динамики заболевания, клинических симптомов и восстановления функции коры надпочечников. Рекомендуется исследование утреннего кортизола при достижении дозы менее 5 мг/сут преднизолон-эквивалента.</div>';

  if (cfg.note) html += '<div class="box box-blue" style="margin-top:8px"><strong>Особенности нозологии:</strong> ' + cfg.note + '</div>';
  html += '<div class="box box-amber" style="margin-top:6px"><strong>⚠️ Алгоритмический расчет носит справочный характер и не является готовым назначением.</strong> Решение принимает лечащий врач на основе оценки клинического статуса. При возникновении симптомов надпочечниковой недостаточности снизьте темп отмены.</div>';
  document.getElementById('tapResult').style.display = 'block';
  document.getElementById('tapContent').innerHTML = html;
}
</script>
</body>
</html>
"""

with open('books_ru/cheatsheets/steroids.html', 'w', encoding='utf-8') as f:
    f.write(ru_html.strip() + '\n')

print("Successfully wrote Russian steroids cheatsheet to books_ru/cheatsheets/steroids.html")
