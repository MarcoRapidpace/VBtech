# =============================================================================
#  SYNC: READ THIS BEFORE EDITING
#
#  The twice-daily Hub sync rebuilds SENDS from the CRM Hub. That is correct.
#  But it must NOT remove the OVERRIDES block or the apply_overrides() call
#  further down. They hold decisions taken after the Hub was last written, and
#  without them the sync reverts live facts twice a day.
#
#  Rebuild SENDS and LIB freely. Leave OVERRIDES and apply_overrides() alone.
# =============================================================================

import re, glob, json

BASE = ""   # relative: works on GitHub Pages and inside the Claude artifact (sandbox blocks cross-origin iframes)

def title(f):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<title>(.*?)</title>', s, re.S)
    return m.group(1).strip() if m else f

SHELL = r"""<!DOCTYPE html>
<html lang="en" data-theme="cv">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Send calendar — CasinoVibes &amp; Arcanebet</title>
<meta name="description" content="Every CasinoVibes and Arcanebet CRM send by date, with the brief and a link to preview each template.">
<style>
*{box-sizing:border-box}
/* neutral, both brands */
:root{
 --bg:#14161A; --panel:#1C1F24; --panel2:#23272E; --line:#2E333B; --line2:#3C424C;
 --ink:#F2F3F5; --mid:#A3A9B4; --dim:#6E7480;
 --accent:#8EA0B8; --onaccent:#14161A; --accentsoft:rgba(142,160,184,.14);
 --cv:#FF4F00; --ab:#2FB3C4;
 --ok:#4ADE80; --okbg:rgba(74,222,128,.13); --okline:rgba(74,222,128,.32);
 --warn:#E8A33D; --warnbg:rgba(232,163,61,.14); --warnline:rgba(232,163,61,.35);
 --bad:#F87171; --badbg:rgba(248,113,113,.13); --badline:rgba(248,113,113,.32);
 --shadow:0 1px 2px rgba(0,0,0,.4);
}
/* CasinoVibes */
html[data-theme="cv"]{
 --bg:#F5F7FB; --panel:#FFFFFF; --panel2:#F5F7FB; --line:#DDE0F4; --line2:#C9CEE6;
 --ink:#242540; --mid:#38404C; --dim:#7A889D;
 --accent:#FF4F00; --onaccent:#FFFFFF; --accentsoft:rgba(255,79,0,.10);
 --ok:#1F7A4D; --okbg:rgba(31,122,77,.10); --okline:rgba(31,122,77,.30);
 --warn:#9A6400; --warnbg:rgba(232,163,61,.14); --warnline:rgba(154,100,0,.30);
 --bad:#B4231F; --badbg:rgba(180,35,31,.09); --badline:rgba(180,35,31,.28);
 --shadow:0 1px 2px rgba(36,37,64,.06);
}
/* Arcanebet */
html[data-theme="ab"]{
 --bg:#03242A; --panel:#07424C; --panel2:#052F37; --line:#095965; --line2:#0C6E7D;
 --ink:#FFFFFF; --mid:#B9D2D7; --dim:#8FB0B7;
 --accent:#FFB960; --onaccent:#042B32; --accentsoft:rgba(255,185,96,.12);
 --ok:#6EE7A8; --okbg:rgba(110,231,168,.12); --okline:rgba(110,231,168,.30);
 --warn:#FFB960; --warnbg:rgba(255,185,96,.14); --warnline:rgba(255,185,96,.35);
 --bad:#FF9B8A; --badbg:rgba(255,155,138,.12); --badline:rgba(255,155,138,.30);
 --shadow:0 1px 2px rgba(0,0,0,.3);
}
html,body{margin:0;padding:0;background:var(--bg);color:var(--ink);
 font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Roboto,Helvetica,Arial,sans-serif;
 font-size:14px;line-height:1.5;-webkit-font-smoothing:antialiased;transition:background .18s,color .18s}
a{color:inherit}
.wrap{display:flex;min-height:100vh}

.side{width:208px;flex:0 0 208px;border-right:1px solid var(--line);padding:22px 0 24px;position:sticky;top:0;height:100vh;display:flex;flex-direction:column}
.mark{display:flex;align-items:center;gap:8px;padding:0 20px 20px;font-size:16px;font-weight:700}
.dot{width:8px;height:8px;border-radius:2px;display:inline-block}
.side nav{display:flex;flex-direction:column;gap:1px;padding:0 10px}
.side nav a{display:block;padding:8px 10px;border-radius:7px;font-size:13.5px;color:var(--mid);text-decoration:none}
.side nav a:hover{background:var(--panel2);color:var(--ink)}
.side nav a.on{background:var(--panel2);color:var(--ink);font-weight:600}
.side nav a .n{float:right;color:var(--dim);font-size:12px}
.sidefoot{margin-top:auto;padding:18px 20px 0;font-size:11.5px;line-height:1.6;color:var(--dim)}

.main{flex:1;min-width:0;padding:20px 26px 60px}
.chips{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:22px}
.chipset{display:flex;background:var(--panel2);border:1px solid var(--line);border-radius:9px;padding:3px}
.chip{border:0;background:transparent;color:var(--mid);font:inherit;font-size:13px;padding:5px 13px;border-radius:7px;cursor:pointer;display:flex;align-items:center;gap:6px}
.chip:hover{color:var(--ink)}
.chip[aria-pressed="true"]{background:var(--panel);color:var(--ink);font-weight:600;box-shadow:var(--shadow)}
h1{font-size:21px;font-weight:700;margin:0 0 8px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.tag{font-size:11.5px;font-weight:500;color:var(--mid);background:var(--panel2);border:1px solid var(--line);border-radius:6px;padding:3px 9px}
.lede{color:var(--mid);font-size:13.5px;margin:0 0 6px;max-width:74ch}
.lede.small{font-size:12.5px;margin-bottom:20px;color:var(--dim)}

/* week grid */
.week{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;align-items:start}
.col{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px;min-height:120px}
.colhead{display:flex;align-items:baseline;justify-content:space-between;font-size:11.5px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--dim);margin-bottom:12px}
.colhead .cnt{color:var(--line2);font-weight:600}
.ev{display:block;width:100%;text-align:left;background:var(--panel2);border:1px solid var(--line);border-left:3px solid var(--line2);border-radius:9px;padding:10px 11px;margin-bottom:9px;cursor:pointer;color:inherit;font:inherit}
.ev:hover{border-color:var(--accent)}
.ev.ready{border-left-color:var(--ok)}
.ev.prep{border-left-color:var(--warn)}
.ev.blocked{border-left-color:var(--bad)}
.ev .top{display:flex;align-items:center;gap:7px;margin-bottom:6px;flex-wrap:wrap}
.ev .nm{display:block;font-size:13px;font-weight:600;line-height:1.35;margin:0 0 7px}
.ev .sub{font-size:11.5px;color:var(--dim)}
.ev .pill{display:inline-block;max-width:100%;white-space:normal}
.bchip{font-size:10px;font-weight:700;letter-spacing:.04em;border-radius:4px;padding:2px 7px;white-space:nowrap}
.bchip.cv{background:rgba(255,79,0,.15);color:#FF7B3D;border:1px solid rgba(255,79,0,.4)}
.bchip.ab{background:rgba(47,179,196,.15);color:#5CCBD9;border:1px solid rgba(47,179,196,.4)}
html[data-theme="cv"] .bchip.cv{background:rgba(255,79,0,.12);color:#C33C00;border-color:rgba(255,79,0,.35)}
html[data-theme="ab"] .bchip.ab{background:rgba(255,185,96,.14);color:#FFB960;border-color:rgba(255,185,96,.4)}
.vip{font-size:10px;font-weight:700;color:var(--warn);border:1px solid var(--warnline);border-radius:4px;padding:1px 5px}
.pill{font-size:11px;font-weight:600;border-radius:6px;padding:2px 9px;white-space:nowrap;display:inline-block}
.pill.ready{background:var(--okbg);color:var(--ok);border:1px solid var(--okline)}
.pill.prep{background:var(--warnbg);color:var(--warn);border:1px solid var(--warnline)}
.pill.blocked{background:var(--badbg);color:var(--bad);border:1px solid var(--badline)}

.grouplabel{font-size:11px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--dim);margin:22px 0 7px}
.grouplabel .n{color:var(--line2);margin-left:5px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:8px 20px}
.librow{display:flex;align-items:center;gap:12px;padding:9px 10px;margin:0 -10px;border-radius:8px;border:1px solid transparent}
.librow:hover{background:var(--panel2);border-color:var(--line)}
.librow .s{flex:1 1 auto;min-width:0;font-size:13px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.btns{display:flex;gap:6px;flex:0 0 auto;flex-wrap:wrap}
.btn{font-size:11.5px;font-weight:600;text-decoration:none;border-radius:6px;padding:4px 12px;border:1px solid var(--line2);color:var(--mid);background:var(--panel2);white-space:nowrap}
.btn:hover{border-color:var(--accent);color:var(--ink)}
.btn.pri{background:var(--accent);border-color:var(--accent);color:var(--onaccent)}
.btn.pri:hover{opacity:.88;color:var(--onaccent)}

.panel{position:fixed;top:0;right:0;width:470px;max-width:100%;height:100vh;background:var(--panel);border-left:1px solid var(--line);
 padding:22px 26px 60px;overflow-y:auto;transform:translateX(100%);transition:transform .18s ease;z-index:50}
.panel.open{transform:none}
.panel .close{position:absolute;top:16px;right:20px;background:none;border:0;color:var(--mid);font:inherit;font-size:13px;cursor:pointer}
.panel h2{font-size:16px;font-weight:700;margin:0 0 6px;padding-right:50px}
.panelmeta{font-size:12.5px;color:var(--mid);margin-bottom:18px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.flabel{font-size:10.5px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--dim);margin:15px 0 3px}
.fval{font-size:13.5px;line-height:1.55}
.panel .btns{margin-top:20px}
.panel .btn{padding:8px 16px;font-size:12.5px}

.prevhead{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:15px 0 8px;flex-wrap:wrap}
.prevbox{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff;position:relative}
.prevbox iframe{border:0;display:block;transform-origin:0 0;background:#fff}
.prevnote{font-size:11.5px;color:var(--dim);margin:7px 0 0}
.prevtoggle .chip{font-size:12px;padding:4px 11px}
.scrim{position:fixed;inset:0;background:rgba(0,0,0,.5);opacity:0;pointer-events:none;transition:opacity .18s;z-index:40}
.scrim.on{opacity:1;pointer-events:auto}

@media(max-width:860px){
 .side{display:none}
 .main{padding:16px 14px 60px}
 .week{grid-template-columns:1fr}
 .librow{flex-wrap:wrap}
 .librow .s{flex:1 1 100%;white-space:normal}
}
</style>
</head>
<body>
<div class="wrap">
<aside class="side">
  <div class="mark"><span class="dot" style="background:var(--ab)"></span><span class="dot" style="background:var(--cv)"></span>Send calendar</div>
  <nav>
    <a class="on" href="#week">This week <span class="n" id="n-week"></span></a>
    <a href="#library">Template library <span class="n" id="n-lib"></span></a>
    <a href="journeys.html#cv">Journeys &amp; flows</a>
    <a href="launch-plan.html">Launch plan</a>
    <a href="casinovibes.html">CasinoVibes library</a>
    <a href="arcanebet.html">Arcanebet library</a>
  </nav>
  <div class="sidefoot">Previews only. Nothing here sends email or changes a live setting. Figures come from the CRM Hub and from Bogdan's send lists.</div>
</aside>

<main class="main">
  <div class="chips">
    <div class="chipset" id="brandchips">
      <button class="chip" data-brand="all" aria-pressed="false">All brands</button>
      <button class="chip" data-brand="cv" aria-pressed="true"><span class="dot" style="background:var(--cv)"></span>CasinoVibes</button>
      <button class="chip" data-brand="ab" aria-pressed="false"><span class="dot" style="background:var(--ab)"></span>Arcanebet</button>
    </div>
    <div class="chipset" id="statechips">
      <button class="chip" data-state="all" aria-pressed="true">All</button>
      <button class="chip" data-state="ready" aria-pressed="false">Ready</button>
      <button class="chip" data-state="prep" aria-pressed="false">Needs preparation</button>
      <button class="chip" data-state="blocked" aria-pressed="false">Blocked</button>
    </div>
  </div>

  <h1 id="week">This week <span class="tag">Previews only &ndash; nothing is sent</span></h1>
  <p class="lede">28 December to 1 January. Every send with its brief as it stands in the CRM Hub, and a button that opens the template exactly as a player will receive it.</p>
  <p class="lede small">Click a card for the full brief. Merge tags such as <code>{{username}}</code> stay unresolved in a preview, and the unsubscribe link only works once the send is attached to a Subscription in RapidPace. Earlier days of the week, with their results, are in the Hub.</p>
  <div class="week" id="sends"></div>

  <h1 id="library" style="margin-top:34px">Template library</h1>
  <p class="lede small">Everything built so far, grouped by where it sits in the journey. Suomi and EUR are language and currency variations of the same template, not separate emails.</p>
  <div id="lib"></div>
</main>
</div>

<div class="scrim" id="scrim"></div>
<aside class="panel" id="panel" aria-hidden="true">
  <button class="close" id="close">&times; Close</button>
  <div id="panelbody"></div>
</aside>

<script>
const BASE = "{{BASE}}";
const BUILD = "{{BUILD}}";   // cache buster, bumped on every rebuild
// Templates are shown from preview/, whose copies carry image paths the Claude
// artifact can serve. The originals for pasting into RapidPace are in the repo root.
const PREV = BASE + "preview/";
const SENDS = {{SENDS}};
const LIB = {{LIB}};
const BRANDNAME = {cv:"CasinoVibes", ab:"Arcanebet"};
let fBrand = "cv", fState = "all";

function vlabel(f){
  if (/-fi\.html$|^cv-fi-/.test(f)) return "Suomi";
  if (/-eur\.html$/.test(f)) return "EUR";
  if (/-a\.html$/.test(f)) return "A";
  if (/-b\.html$/.test(f)) return "B";
  return "View";
}
function btn(f, pri){
  const l = vlabel(f);
  return '<a class="btn'+((pri && l==="View")?" pri":"")+'" href="'+PREV+f+'?b='+BUILD+'" target="_blank" rel="noopener">'+l+'</a>';
}

function renderSends(){
  const list = SENDS.filter(s => (fBrand==="all"||s.brand===fBrand) && (fState==="all"||s.scls===fState));
  document.getElementById("n-week").textContent = list.length;
  const days = [];
  SENDS.forEach(s => { if (!days.includes(s.date)) days.push(s.date); });
  const html = days.map(d => {
    const items = list.filter(s => s.date === d);
    return '<div class="col"><div class="colhead"><span>'+d+'</span><span class="cnt">'+items.length+'</span></div>' +
      (items.length ? items.map(s =>
        '<button class="ev '+s.scls+'" data-id="'+SENDS.indexOf(s)+'">' +
          '<span class="top"><span class="bchip '+s.brand+'">'+(s.brand==="cv"?"CV":"AB")+'</span>' +
          '<span class="sub">'+s.time+'</span>'+(s.vip?'<span class="vip">VIP</span>':'')+'</span>' +
          '<span class="nm">'+s.name+'</span>' +
          '<span class="pill '+s.scls+'">'+s.status+'</span>' +
        '</button>').join("")
        : '<p class="lede small" style="margin:0">Nothing matches that filter.</p>') +
    '</div>';
  }).join("");
  document.getElementById("sends").innerHTML = html;
}

function renderLib(){
  let n = 0;
  const html = LIB.map(g => {
    const rows = g.rows.filter(r => fBrand==="all" || r.brand===fBrand);
    if (!rows.length) return "";
    n += rows.length;
    return '<div class="grouplabel">'+g.group+' <span class="n">'+rows.length+'</span></div><div class="card">' +
      rows.map(r =>
        '<div class="librow"><span class="bchip '+r.brand+'">'+(r.brand==="cv"?"CV":"AB")+'</span>' +
        '<span class="s">'+r.title+'</span><span class="btns">'+r.files.map(f=>btn(f,true)).join("")+'</span></div>'
      ).join("") + '</div>';
  }).join("");
  document.getElementById("lib").innerHTML = html;
  document.getElementById("n-lib").textContent = n;
}


let previewSrc = "";
function setPreview(w){
  const box = document.getElementById("prevbox");
  const fr  = document.getElementById("prevframe");
  if (!box || !fr) return;
  const avail = box.clientWidth || 418;
  const scale = Math.min(1, avail / w);
  const h = w === 390 ? 760 : 700;
  fr.style.width  = w + "px";
  fr.style.height = h + "px";
  fr.style.transform = "scale(" + scale + ")";
  box.style.height = Math.round(h * scale) + "px";
  if (fr.getAttribute("src") !== previewSrc) fr.setAttribute("src", previewSrc);
}
function openPanel(i){
  const s = SENDS[i];
  document.getElementById("panelbody").innerHTML =
    '<h2>'+s.name+'</h2>' +
    '<div class="panelmeta"><span class="bchip '+s.brand+'">'+BRANDNAME[s.brand]+'</span>'+s.date+' &middot; '+s.time+' CET' +
      '<span class="pill '+s.scls+'">'+s.status+'</span></div>' +
    (s.hubdiff ? '<div class="flabel" style="color:var(--warn)">Ahead of the Hub</div>' + '<div class="fval" style="border-left:3px solid var(--warn);padding-left:10px">'+s.hubdiff+'</div>' : '') +
    '<div class="flabel">Who</div><div class="fval">'+s.who+'</div>' +
    '<div class="flabel">What</div><div class="fval">'+s.what+'</div>' +
    '<div class="flabel">Why</div><div class="fval">'+s.why+'</div>' +
    '<div class="flabel">When</div><div class="fval">'+s.when+'</div>' +
    '<div class="flabel">Bonus cost</div><div class="fval">'+s.cost+'</div>' +
    '<div class="flabel">Measure</div><div class="fval">'+s.measure+'</div>' +
    '<div class="flabel">Template</div>' +
    (s.tmpl ? '<div class="btns">'+s.tmpl.map((t,n)=>'<a class="btn'+(n===0?" pri":"")+'" href="'+PREV+t[1]+'?b='+BUILD+'" target="_blank" rel="noopener">'+t[0]+'</a>').join("")+'</div>'
            : '<div class="fval" style="color:var(--dim)">Not built yet.</div>') +
    (s.crm ? '<div class="flabel">In RapidPace <span style="font-weight:600;letter-spacing:0;text-transform:none;color:var(--dim)">&middot; needs a CRM login</span></div>' +
             '<div class="btns" style="margin-top:6px">' +
             s.crm.map(c => '<a class="btn" href="'+c[1]+'" target="_blank" rel="noopener">'+c[0]+'</a>').join("") +
             '</div>' : '') +
    (s.tmpl ?
      '<div class="prevhead"><span class="flabel" style="margin:0">Preview</span>' +
        '<span class="chipset prevtoggle" id="prevtoggle">' +
          '<button class="chip" data-w="600" aria-pressed="true">Desktop</button>' +
          '<button class="chip" data-w="390" aria-pressed="false">Mobile</button>' +
        '</span></div>' +
      '<div class="prevbox" id="prevbox"><iframe id="prevframe" title="Email preview" loading="lazy"></iframe></div>' +
      '<p class="prevnote">Scaled down to fit. Open the template above to see it full size.</p>' : '');
  if (s.tmpl) {
    previewSrc = PREV + s.tmpl[0][1] + "?b=" + BUILD;
    setPreview(600);
    document.getElementById("prevtoggle").addEventListener("click", e => {
      const b = e.target.closest(".chip"); if (!b) return;
      [...e.currentTarget.querySelectorAll(".chip")].forEach(c => c.setAttribute("aria-pressed", String(c === b)));
      setPreview(+b.dataset.w);
    });
  }
  document.getElementById("panel").classList.add("open");
  document.getElementById("panel").setAttribute("aria-hidden","false");
  document.getElementById("scrim").classList.add("on");
}
function closePanel(){
  document.getElementById("panel").classList.remove("open");
  document.getElementById("panel").setAttribute("aria-hidden","true");
  document.getElementById("scrim").classList.remove("on");
}

document.getElementById("sends").addEventListener("click", e => {
  const b = e.target.closest(".ev"); if (b) openPanel(+b.dataset.id);
});
document.getElementById("close").addEventListener("click", closePanel);
document.getElementById("scrim").addEventListener("click", closePanel);
document.addEventListener("keydown", e => { if (e.key === "Escape") closePanel(); });

function wire(id, key){
  document.getElementById(id).addEventListener("click", e => {
    const b = e.target.closest(".chip"); if (!b) return;
    [...e.currentTarget.querySelectorAll(".chip")].forEach(c => c.setAttribute("aria-pressed", String(c === b)));
    if (key === "brand") { fBrand = b.dataset.brand; document.documentElement.setAttribute("data-theme", fBrand); }
    else fState = b.dataset.state;
    renderSends(); renderLib(); closePanel();
  });
}
wire("brandchips","brand"); wire("statechips","state");
renderSends(); renderLib();
</script>
</body>
</html>
"""

SENDS = [
 dict(brand="cv", date="Tue 29 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 14&ndash;30 days &ndash; rotated offer",
      status="Did not go out &middot; checked 30 Dec 09:50 CET. The Hub has moved this into &quot;Missed &ndash; move the date or drop it&quot; and shows &quot;Sent? Not found in SendGrid&quot;. The whole 29 Dec round was ticked through in the Hub late yesterday afternoon, but Email results carries nothing at all on 29 Dec for either brand, and the SendGrid sync has run twice since (29 Dec 20:30 and 30 Dec 09:52), so this did not reach anyone. The work itself was done: CV Lapsed 14-30 A EN / A FI / B FI went into RapidPace yesterday between 09:55 and 09:56, and the English and Finnish drafts are in the repo with code NYEXTRA40. What is missing is the send itself. It needs a new date from Amir, and NYEXTRA40 still does not appear in the Hub&rsquo;s promo-code list", scls="blocked", cost="&asymp; &euro;300",
      who="non-VIP 2 Low, 3 Medium, 3 HOT, last deposit 14&ndash;30 days ago, marketing consent (Very Low left out) &middot; Segmentation &ndash; filter 2 Low, 3 Medium, 3 HOT (Q615), Exclusion list &ndash; remove these players (Q557)",
      what="40% bonus up to &euro;50 on a deposit of &euro;20 or more. 25x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player. Subject: 40% extra on your next deposit + 5 free spins",
      why="Best response of any lapsed group. NVIP free drops (Black Friday) to players 14&ndash;30 days since their last deposit: 67 of 307 deposited within 7 days (22%), &euro;5,133 deposits for &euro;9 converted. Deposit offers to the same group cost 34% of deposits",
      when="Tue 29 Dec, 16:30 CET &ndash; not sent, awaiting a new date",
      measure="By segment, free drop 1 Sep to 10 Dec: Medium 39 of 137 deposited (28%), Low 10 of 80 (13%), at about &euro;0 bonus cost",
      tmpl=[("English","cv-lapsed-14-30-29dec.html"),("Finnish","cv-lapsed-14-30-29dec-fi.html")]),

 dict(brand="cv", date="Tue 29 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 30&ndash;60 days &ndash; rotated offer",
      status="Did not go out &middot; checked 30 Dec 09:50 CET. In the Hub&rsquo;s Missed list with &quot;Sent? Not found in SendGrid&quot;, and Email results has no 29 Dec row for either brand after two SendGrid syncs. CV Lapsed 30-60 A EN, A FI, B EN and B FI all went into RapidPace yesterday between 09:57 and 10:00, and the English and Finnish drafts are in the repo with code NYEXTRA30, so only the send is missing. Needs a new date from Amir; NYEXTRA30 is still not in the Hub&rsquo;s promo-code list", scls="blocked", cost="&asymp; &euro;250",
      who="non-VIP, last deposit 30&ndash;60 days ago, marketing consent: A) 3 Medium + 3 HOT (freebie + deposit offer) &middot; B) 2 Low (freebie only) &middot; Segmentation Q615, exclusion list Q557",
      what="50% bonus up to &euro;30 on a deposit of &euro;20 or more. 15x wagering on the bonus within 5 days. Max bet &euro;5. One claim per player. Subject: 5 free spins + 50% on your next deposit",
      why="Free drops still work here: 55 of 529 NVIP players 30&ndash;60 days since their last deposit deposited within 7 days (10%), &euro;4,986 deposits for &euro;350 converted (7%). Deposit offers to this group cost 18%",
      when="Tue 29 Dec, 16:30 CET &ndash; not sent, awaiting a new date",
      measure="Medium deposit offers at 30&ndash;60 days, 1 Sep to 10 Dec: 49 depositors, &euro;4,987 deposits, 6% bonus cost",
      tmpl=[("English","cv-lapsed-30-60-29dec.html"),("Finnish","cv-lapsed-30-60-29dec-fi.html")]),

 dict(brand="cv", date="Tue 29 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 60&ndash;90 days &ndash; rotated offer",
      status="Did not go out &middot; checked 30 Dec 09:50 CET. In the Hub&rsquo;s Missed list with &quot;Sent? Not found in SendGrid&quot;, and nothing from 29 Dec appears in Email results. CV Lapsed 60-90 EN and FI went into RapidPace yesterday at 10:01 and 10:02, and the English and Finnish drafts are in the repo with code NYEXTRA50. Needs a new date from Amir; NYEXTRA50 is still not in the Hub&rsquo;s promo-code list", scls="blocked", cost="&asymp; &euro;135",
      who="non-VIP 3 Medium + 3 HOT, last deposit 60&ndash;90 days ago, marketing consent &middot; Segmentation Q615, exclusion list Q557",
      what="50% bonus up to &euro;50 on a deposit of &euro;20 or more. 20x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player. Subject: 5 free spins + 50% up to &euro;50",
      why="Free drops stop paying back here: 17 of 386 NVIP players deposited (4%) and conversions were 71% of deposits. NVIP deposit offers to this group: 26 depositors, &euro;2,555 deposits, &euro;198 converted (8%), inside the 10% cap",
      when="Tue 29 Dec, 16:30 CET &ndash; not sent, awaiting a new date",
      measure="Medium deposit offers at 60&ndash;90 days, 1 Sep to 10 Dec: 14 depositors, &euro;2,056 deposits, 3% bonus cost",
      tmpl=[("English","cv-lapsed-60-90-29dec.html"),("Finnish","cv-lapsed-60-90-29dec-fi.html")]),

 dict(brand="cv", date="Tue 29 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 90+ days &ndash; rotated offer",
      status="Did not go out &middot; checked 30 Dec 09:50 CET. In the Hub&rsquo;s Missed list with &quot;Sent? Not found in SendGrid&quot;, and Email results has no 29 Dec row. CV Lapsed 90+ EN and FI went into RapidPace yesterday at 10:03 and 10:04, and the English and Finnish drafts are in the repo with code NYBACK20. Needs a new date from Amir; NYBACK20 is still not in the Hub&rsquo;s promo-code list", scls="blocked", cost="&asymp; &euro;350",
      who="0 Dormant &ndash; Top 1% / 5% / 10% / 25% (non-VIP), last deposit 90+ days ago, marketing consent &ndash; a quarter of the list each week &middot; Segmentation Q615, exclusion list Q557",
      what="100% bonus up to &euro;20 on a deposit of &euro;1 or more. 15x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player. Subject: 2 Super Spins to welcome you back",
      why="Free drops lose money after 90 days (0.8&ndash;3% deposited; 180+ days converted &euro;1,029 for &euro;413 deposits). Deposit offers still bring players back: 116 NVIP depositors, &euro;11,296 deposits, &euro;2,720 converted (24%). COMEBACK150 was the best reactivation result. Smaller match to fit the 10% cap; only valuable dormant players get it",
      when="Tue 29 Dec, 16:30 CET &ndash; not sent, awaiting a new date",
      measure="About 2 to 3 depositors a week",
      tmpl=[("English","cv-lapsed-90plus-29dec.html"),("Finnish","cv-lapsed-90plus-29dec-fi.html")]),

 dict(brand="cv", date="Tue 29 Dec", time="18:00", group="THIS WEEK",
      name="World Juniors hockey bonus &ndash; CasinoVibes (FI + CA)",
      status="Did not go out, and the window is closing &middot; checked 30 Dec 09:50 CET. The Hub shows &quot;Sent? Not found in SendGrid&quot; with the note &quot;Marked as sent, but the SendGrid sync after it found no matching email&quot;. All seven steps were ticked in sixteen seconds at 16:55 yesterday, an hour before the 18:00 send time, and Email results still has nothing on 29 Dec. Amir approved it at 13:20 yesterday, the English, Finnish and Canadian drafts are in the repo, and CV Hockey Canada, Hockey Finland EN and Hockey Finland FI are all in RapidPace from 16:30 to 17:00 yesterday. This one is time-boxed: the World Junior Championship runs to 5 Jan and the code has to be used by 5 Jan 23:59, so the remaining fixtures are Thu 31 Dec, the quarter-finals on Sat 2 Jan, the semis on Mon 4 Jan and the final on Tue 5 Jan", scls="blocked", cost="&asymp; &euro;250",
      who="Finland: CasinoVibes players who placed a sports bet in the last 90 days (VIPs included) &middot; Canada: active Canadians (120 days) outside Ontario/Alberta (VIPs included). Marketing consent &middot; about 376 players &middot; Send list FI &ndash; Metabase CV 674, Send list CA &ndash; Metabase CV 676",
      what="Deposit &euro;30 or more (CA: CAD equivalent) &rarr; &euro;10 bonus (CA: CAD equivalent) playable only on the hockey games, 10x wagering on the bonus within 3 days, max bet &euro;5, deposit with the code by 5 Jan 23:59, one claim per player. Games: Slapshot Showdown and Hockey Fever Penny Roller. Subject: Hockey nights are on: &euro;10 on our hockey games",
      why="World Junior Championship (26 Dec &ndash; 5 Jan, Edmonton/Red Deer): Finland sports bettors and active Canadians. Casino bonus on hockey-themed games while sportsbook free bets are not available yet",
      when="Tue 29 Dec, 18:00 CET &ndash; not sent; the offer still runs to 5 Jan",
      measure="Claims, depositors and deposits until 5 Jan; reminder before the semis (4&ndash;5 Jan) to non-claimers if Finland / Canada are still in",
      tmpl=[("English","cv-hockey-29dec.html"),("Finnish","cv-hockey-29dec-fi.html"),("Canada","cv-hockey-29dec-ca.html")]),

 dict(brand="ab", date="Tue 29 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 14&ndash;30 days &ndash; rotated offer (CA / NZ / other)",
      status="Did not go out &middot; checked 30 Dec 09:50 CET. The Hub shows &quot;Sent? Not found in SendGrid&quot;, and Email results has no 29 Dec row for either brand. AB Lapsed 14-30 (29 Dec) went into RapidPace yesterday at 10:05 and the draft is in the repo, but the offer itself never got past step 1: free spins run only on Pragmatic Play games, because Hub88 spins land as cash with no wagering and are not visible in the backoffice, so a Pragmatic game still has to be named before Amir can approve. No code, no subject lines", scls="blocked", cost="&asymp; &euro;90",
      who="ArcaneBet non-VIP, last deposit 14&ndash;30 days ago, marketing consent &ndash; no lifetime-deposit floor (the players below it, sent separately on 23 Dec, are included) &middot; about 27 players &middot; Metabase AB 480 and AB 506 (live, by market slot)",
      what="40% bonus up to &euro;50 on a deposit of &euro;20 or more (or CAD/NZD). 25x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player",
      why="Reactivate recently lapsed non-VIP players with a small offer by days since last deposit; value floor keeps cost down (ArcaneBet over the 10% bonus cap)",
      when="Tue 29 Dec, 16:30 CET &ndash; not sent, awaiting the game and a new date",
      measure="Depositors and deposits within 7 days, by code (AB Metabase)",
      tmpl=[("English","ab-lapsed-14-30-29dec.html")]),

 dict(brand="ab", date="Tue 29 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 30&ndash;60 days &ndash; rotated offer (CA / NZ / other)",
      status="Did not go out &middot; checked 30 Dec 09:50 CET. Same picture as the 14&ndash;30 band: the Hub shows &quot;Sent? Not found in SendGrid&quot; and Email results has nothing on 29 Dec. AB Lapsed 30-60 (29 Dec) went into RapidPace yesterday at 10:06 and the draft is in the repo, but the offer is still at step 1 waiting for a Pragmatic Play game to be named. No code, no subject lines", scls="blocked", cost="&asymp; &euro;110",
      who="ArcaneBet non-VIP, last deposit 30&ndash;60 days ago, marketing consent &ndash; no lifetime-deposit floor (the players below it, sent separately on 23 Dec, are included) &middot; about 30 players &middot; Metabase AB 481 and AB 507 (live, by market slot)",
      what="50% bonus up to &euro;30 on a deposit of &euro;20 or more (or CAD/NZD). 15x wagering on the bonus within 5 days. Max bet &euro;5. One claim per player",
      why="Reactivate recently lapsed non-VIP players with a small offer by days since last deposit; value floor keeps cost down (ArcaneBet over the 10% bonus cap)",
      when="Tue 29 Dec, 16:30 CET &ndash; not sent, awaiting the game and a new date",
      measure="Depositors and deposits within 7 days, by code (AB Metabase)",
      tmpl=[("English","ab-lapsed-30-60-29dec.html")]),

 dict(brand="ab", date="Tue 29 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 60&ndash;90 days &ndash; rotated offer (CA / NZ / other)",
      status="Did not go out &middot; checked 30 Dec 09:50 CET. This is the one band the Hub marks plainly as &quot;Missed&quot; rather than &quot;Sent? Not found in SendGrid&quot;, so it was never even ticked through. AB Lapsed 60-90 (29 Dec) went into RapidPace yesterday at 10:07 and the draft is in the repo, but the offer is still at step 1 waiting for a Pragmatic Play game. No code, no subject lines", scls="blocked", cost="&asymp; &euro;85",
      who="ArcaneBet non-VIP, last deposit 60&ndash;90 days ago, marketing consent &ndash; no lifetime-deposit floor (the players below it, sent separately on 23 Dec, are included) &middot; about 25 players &middot; Metabase AB 482 and AB 508 (live, by market slot)",
      what="50% bonus up to &euro;50 on a deposit of &euro;20 or more (or CAD/NZD). 20x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player",
      why="Reactivate recently lapsed non-VIP players with a small offer by days since last deposit; value floor keeps cost down (ArcaneBet over the 10% bonus cap)",
      when="Tue 29 Dec, 16:30 CET &ndash; not sent, awaiting the game and a new date",
      measure="Depositors and deposits within 7 days, by code (AB Metabase)",
      tmpl=[("English","ab-lapsed-60-90-29dec.html")]),

 dict(brand="ab", date="Tue 29 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 90&ndash;365 days &ndash; rotated offer (CA / NZ / other)",
      status="Did not go out &middot; checked 30 Dec 09:50 CET. The Hub shows &quot;Sent? Not found in SendGrid&quot; and Email results has nothing on 29 Dec. AB Lapsed 90-365 (29 Dec) went into RapidPace yesterday at 10:08 and the draft is in the repo, but the offer is still at step 1 waiting for a Pragmatic Play game. This is the biggest ArcaneBet list of the four, so it is the one worth rescheduling first. No code, no subject lines", scls="blocked", cost="&asymp; &euro;270",
      who="ArcaneBet non-VIP, last deposit 90&ndash;365 days ago, marketing consent &ndash; no lifetime-deposit floor (the players below it, sent separately on 23 Dec, are included) &middot; about 172 players &middot; Metabase AB 483 and AB 509 (live, by market slot)",
      what="100% bonus up to &euro;20 on a deposit of &euro;1 or more (or CAD/NZD). 15x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player",
      why="Reactivate recently lapsed non-VIP players with a small offer by days since last deposit; value floor keeps cost down (ArcaneBet over the 10% bonus cap)",
      when="Tue 29 Dec, 16:30 CET &ndash; not sent, awaiting the game and a new date",
      measure="Depositors and deposits within 7 days, by code (AB Metabase)",
      tmpl=[("English","ab-lapsed-90-365-29dec.html")]),

 dict(brand="ab", date="Tue 29 Dec", time="18:00", group="THIS WEEK",
      name="World Juniors hockey bonus &ndash; ArcaneBet Canada",
      status="Did not go out, and it is marked sent on top of an unfinished brief &middot; checked 30 Dec 09:50 CET. Step 7 was ticked at 09:09 this morning, together with step 1, while steps 2 to 6 are all still open: no decision, no bonus code (step 3 still reads NEWABCODE(DEPOSITBONUSLOCKEDTOTHEHOCKEYGAMES)), no player list, no subject lines and no layout. Amir approved it at 13:20 yesterday and then changed the time, bonus code and Finnish subject at 13:39, which put it back to needing approval again. The Hub&rsquo;s own banner reads &quot;Marked as sent, but the SendGrid sync after it found no matching email&quot;, and Email results has nothing on 29 Dec. The match percentage is still unset. Canada&rsquo;s remaining fixtures are Thu 31 Dec v Czechia, the quarter-finals on Sat 2 Jan, the semis on Mon 4 Jan and the medal games on Tue 5 Jan", scls="blocked", cost="&asymp; &euro;150",
      who="Active Canadian ArcaneBet players (120 days) outside Ontario/Alberta, VIPs included, marketing consent &middot; about 179 players &middot; Send list &ndash; Metabase AB 512",
      what="Deposit the CAD equivalent of &euro;30 or more &rarr; bonus worth the CAD equivalent of &euro;10, playable only on the Games Global hockey games (Slapshot Showdown, Hockey Fever Penny Roller), 10x wagering on the bonus within 3 days, max bet &euro;5 equivalent, deposit with the code by 5 Jan, one claim per player. Subject: Hockey nights are on: a bonus for our hockey games",
      why="World Junior Championship on home ice in Alberta: active Canadians outside ON/AB. Casino bonus on Games Global hockey games",
      when="Tue 29 Dec, 18:00 CET &ndash; not sent; the offer still runs to 5 Jan",
      measure="Claims, depositors and deposits until 5 Jan; reminder before the semis to non-claimers if Canada is still in",
      tmpl=[]),

 dict(brand="cv", date="Wed 30 Dec", time="16:30", group="THIS WEEK",
      name="New Year email &ndash; deposit &euro;25 &rarr; 15 free spins (Medium + HOT)",
      status="Needs preparation &middot; backoffice setup, due today at 16:30 &middot; checked 30 Dec 09:50 CET. The templates landed this morning: CV New Year EN and FI went into RapidPace at 09:28 and 09:30, and the information-only B version as CV New Year Info EN and FI at 09:31 and 09:32, all four matching the brief. The English subject reads &quot;Your New Year at CasinoVibes&quot; as briefed, the offer block is 15 free spins at &euro;1 on Sugar Supreme Powernudge after a &euro;25 deposit with 10x wagering and max bet &euro;5, and every promotion in the &quot;What&rsquo;s on&quot; block (Game of the Week, Thursday Spin Drop, Saturday Reload, Monday Featured Spins, 7-Day Vibes Rewards) is live today. The one thing still outstanding is the bonus code: the template carries NEWYEAR15, the Hub is still on step 3 of 7 asking for a new December code copied from SUOMI109 (bonus 8939) valid to 31 Dec 23:59, and NEWYEAR15 does not exist in the Hub&rsquo;s promo-code list. The Hub&rsquo;s Promotions list still names Game of the Week 5 as The Blizzard Line Hold &amp; Hit 3x3 (Spinomenal) for 28 Dec to 3 Jan, but casinovibes.com confirms 3 Zeus Pots running 28 Dec to 3 Jan with &euro;25 for 1st at 1x wagering, so the template is right and the Hub reference row is the stale one", scls="prep", cost="&asymp; &euro;450",
      who="Non-VIP CasinoVibes players with marketing consent: A) 2 Low + 3 Medium + 3 HOT who deposited in the last 30 days (deposit offer) &middot; B) everyone else active in the last 120 days &ndash; logged in, bet or deposited, incl. Very Low (information only). VIP tiers get the separate VIP email (CasinoVibes-NY-VIP) &middot; Segmentation &ndash; filter 1 Very Low, 2 Low, 3 Medium, 3 HOT (Q615), Exclusion list (Q557)",
      what="15 free spins at &euro;1 on Sugar Supreme Powernudge (lobby-discounted Pragmatic game) after a &euro;25 deposit. 10x wagering on winnings. Max bet &euro;5. Subject: Your New Year at CasinoVibes",
      why="Dated reasons to play over New Year using promotions already live: Thursday Spin Drop on 31 Dec, Monday Featured Spins on 4 Jan and the 7-Day Vibes week",
      when="Wed 30 Dec, 16:30 CET",
      measure="Version A: claims, depositors, deposits and bonus cost as a share of deposits",
      tmpl=[("English","cv-newyear-30dec.html"),("Finnish","cv-newyear-30dec-fi.html"),("Info EN","cv-newyear-info-30dec.html"),("Info FI","cv-newyear-info-30dec-fi.html")]),

 dict(brand="cv", date="Wed 30 Dec", time="16:30", group="THIS WEEK",
      name="New Year VIP email &ndash; 50% up to &euro;500",
      status="Proposed, so Amir has not decided yet, and it is due today at 16:30 &middot; checked 30 Dec 09:50 CET. The template is now built: CV New Year VIP EN and FI went into RapidPace this morning at 09:34 and 09:35, subject &quot;Your New Year VIP bonus&quot; as briefed, 50% up to &euro;500 on a &euro;50 deposit with code VIPNEWYEAR500, 10x wagering within 5 days and max bet &euro;5, and the &quot;Also this week&quot; block (Game of the Week, CasinoVibes Championship, Holiday Prize Express, the VIP weekly offers) is all live. The Hub has not moved since 15:45 on 28 Dec: still step 1 of 7, Approve not available, and the offer carries the CRM rule note that recent VIP offers for Silver and above were too generous and the minimum deposit should be raised or the spin value lowered against the last VIP offer. Step 3 still asks for a new code with January validity to 3 Jan 23:59, and VIPNEWYEAR500 is not in the Hub&rsquo;s promo-code list. So the build is ready and the decision is not", scls="prep", cost="&asymp; &euro;500", vip=True,
      who="CasinoVibes VIP tiers Potential VIP to Platinum VIP (VIP labels), marketing consent; Dormant VIP and EX VIP excluded &middot; No Metabase list linked yet",
      what="50% bonus up to &euro;500 on a deposit of &euro;50 or more. 10x wagering on the bonus within 5 days. Max bet &euro;5. One claim per player. Subject: Your New Year VIP bonus",
      why="Best VIP deposit driver in the data: VIPBOOST500 (50% up to &euro;500, 10x) cost 3% of deposits and beat DECVIP500 on deposits and NGR",
      when="Wed 30 Dec, 16:30 CET",
      measure="VIP claims, depositors and deposits 30 Dec &ndash; 3 Jan",
      tmpl=[("English","cv-newyear-vip-30dec.html"),("Finnish","cv-newyear-vip-30dec-fi.html")]),

 dict(brand="ab", date="Wed 30 Dec", time="16:30", group="THIS WEEK",
      name="New Year deposit spins &ndash; ArcaneBet",
      status="Needs preparation &middot; backoffice setup, due today at 16:30 &middot; checked 30 Dec 09:50 CET. The templates landed this morning: AB New Year, AB New Year Canada and AB New Year NZ went into RapidPace between 09:36 and 09:44, so all three market versions exist. Subject reads &quot;15 free spins for New Year&quot; as briefed, the offer block is 15 free spins at &euro;1 on 5 Lions Megaways 2 after a &euro;25 deposit with 10x wagering and max bet &euro;5, and the local end times are carried correctly (31 Dec 23:59 CET, 17:59 Toronto, 1 Jan 11:59 Auckland). Amir approved the brief on 28 Dec at 15:30 and nothing has changed since. Outstanding: the bonus code. The template carries NEWYEAR15, the Hub is still on step 3 of 7 asking for a new December code valid to 31 Dec 23:59, and NEWYEAR15 is not in the Hub&rsquo;s promo-code list. Worth an eye before it goes: the &quot;Also this week&quot; block names Game of the Week 3 Zeus Pots, which the Hub&rsquo;s Promotions list disputes for ArcaneBet (it has The Blizzard Line Hold &amp; Hit 3x3 for 28 Dec to 3 Jan), and arcanebet.com could not be opened this morning because the Argentinian VPN was off", scls="prep", cost="&asymp; &euro;150",
      who="ArcaneBet non-VIP players who deposited in the last 30 days, marketing consent (all value segments). VIPs get the separate VIP email (ArcaneBet-NY-VIP); other players get the Weekly Plan &middot; No Metabase list linked yet",
      what="15 free spins at &euro;1 on 5 Lions Megaways 2 (lobby-discounted Pragmatic game) after a &euro;25 deposit (or CAD/NZD). 10x wagering on winnings. Max bet &euro;5. Subject: 15 free spins for New Year",
      why="Same offer as CasinoVibes: deposit spins before New Year",
      when="Wed 30 Dec, 16:30 CET",
      measure="Claims, depositors and deposits made when claiming, 29&ndash;30 Dec",
      tmpl=[("English","ab-newyear-30dec.html"),("Canada","ab-newyear-30dec-ca.html"),("New Zealand","ab-newyear-30dec-nz.html")]),

 dict(brand="ab", date="Wed 30 Dec", time="16:30", group="THIS WEEK",
      name="New Year VIP email &ndash; ArcaneBet, 50% up to &euro;500",
      status="Proposed, so Amir has not decided yet, and it is due today at 16:30 &middot; checked 30 Dec 09:50 CET. AB New Year VIP went into RapidPace this morning at 09:45, subject &quot;Your New Year VIP bonus&quot;, 50% up to &euro;500 on a &euro;50 deposit with code VIPNEWYEAR500, 10x wagering within 5 days, max bet &euro;5 or equivalent, and the local end times carried as 3 Jan 23:59 CET, 17:59 Toronto, 4 Jan 11:59 Auckland. The Hub has not moved since 15:45 on 28 Dec: step 1 of 7 is still open with the same CRM rule note on recent VIP offers being too generous for Silver and above, step 3 asks for a new ArcaneBet code valid to 3 Jan 23:59, and VIPNEWYEAR500 is not in the Hub&rsquo;s promo-code list. The build is ready and the decision is not", scls="prep", cost="&asymp; &euro;150", vip=True,
      who="ArcaneBet VIP tiers Potential VIP to Platinum VIP (VIP labels), marketing consent; Dormant VIP and EX VIP excluded &middot; No Metabase list linked yet",
      what="50% bonus up to &euro;500 on a deposit of &euro;50 or more (or CAD/NZD). 10x wagering on the bonus within 5 days. Max bet &euro;5. One claim per player. Subject: Your New Year VIP bonus",
      why="Same VIP offer as CasinoVibes (VIPBOOST500 format)",
      when="Wed 30 Dec, 16:30 CET",
      measure="VIP claims, depositors and deposits 30 Dec &ndash; 3 Jan",
      tmpl=[("English","ab-newyear-vip-30dec.html")]),

 dict(brand="cv", date="Thu 31 Dec", time="15:00", group="THIS WEEK",
      name="External G1 &middot; best offer, January codes (FI + EN)",
      status="Needs preparation &middot; proposed offer &middot; checked 30 Dec 09:50 CET. Unchanged overnight and still at step 1 of 7: &quot;Offer terms not set yet: minimum deposit, number of spins, spin value, validity, eligible games&quot;, with the CRM rule that free spins run only on Pragmatic Play games, so a Pragmatic game has to be named. Amir approved the slot on 15 Dec at 14:00. Step 3 lists the December codes of the winning offer and asks for new January ones, because the December codes end 31 Dec 23:59 CET, which is the same day as this send. Step 5 has no subject lines, no layout and no artwork. The 26 Dec round of the same three groups is sitting in the Hub&rsquo;s Missed list", scls="blocked", cost="&asymp; &euro;50",
      who="External database, group 1: SendGrid lists EXT Offer Test G1 FI (55) + G1 EN (531) (15.12) &middot; about 586 players &middot; Sign-ups and first deposits by btag &ndash; Metabase CV 629",
      what="Free spins, no deposit needed. 1x wagering on winnings. Max bet &euro;5. The best-performing offer from waves 1 to 3, with new January codes. One button only (personal link with btag 90254055), no other offers in the email",
      why="Acquisition from the pooled external lists. Three offers run side by side on the same day so we can see which converts; every contact gets one email every 5 days, and the offers rotate between groups",
      when="Thu 31 Dec, 15:00 CET",
      measure="Sign-ups and first depositors vs waves 1 to 3"),

 dict(brand="cv", date="Thu 31 Dec", time="15:00", group="THIS WEEK",
      name="External G2 &middot; best offer, January codes (FI + EN)",
      status="Needs preparation &middot; proposed offer &middot; checked 30 Dec 09:50 CET. Same state as G1: approved by Amir on 15 Dec but still at step 1 of 7 with the offer terms unset and no Pragmatic game named. New January codes still to be created, and the December ones expire 31 Dec 23:59 CET. No subject lines, layout or artwork. Unchanged overnight", scls="blocked", cost="&asymp; &euro;50",
      who="External database, group 2: SendGrid lists EXT Offer Test G2 FI (55) + G2 EN (530) (15.12) &middot; about 585 players &middot; Sign-ups and first deposits by btag &ndash; Metabase CV 629",
      what="Free spins, no deposit needed. 1x wagering on winnings. Max bet &euro;5. The best-performing offer from waves 1 to 3, with new January codes. One button only (personal link with btag 90254055), no other offers in the email",
      why="Acquisition from the pooled external lists. Three offers run side by side on the same day so we can see which converts; every contact gets one email every 5 days, and the offers rotate between groups",
      when="Thu 31 Dec, 15:00 CET",
      measure="Sign-ups and first depositors vs waves 1 to 3"),

 dict(brand="cv", date="Thu 31 Dec", time="15:00", group="THIS WEEK",
      name="External G3 &middot; best offer, January codes (FI + EN)",
      status="Needs preparation &middot; proposed offer &middot; checked 30 Dec 09:50 CET. Same state as G1 and G2: approved by Amir on 15 Dec but still at step 1 of 7 with the offer terms unset and no Pragmatic game named. New January codes still to be created, and the December ones expire 31 Dec 23:59 CET. No subject lines, layout or artwork. Unchanged overnight", scls="blocked", cost="&asymp; &euro;50",
      who="External database, group 3: SendGrid lists EXT Offer Test G3 FI (55) + G3 EN (530) (15.12) &middot; about 585 players &middot; Sign-ups and first deposits by btag &ndash; Metabase CV 629",
      what="Free spins, no deposit needed. 1x wagering on winnings. Max bet &euro;5. The best-performing offer from waves 1 to 3, with new January codes. One button only (personal link with btag 90254055), no other offers in the email",
      why="Acquisition from the pooled external lists. Three offers run side by side on the same day so we can see which converts; every contact gets one email every 5 days, and the offers rotate between groups",
      when="Thu 31 Dec, 15:00 CET",
      measure="Sign-ups and first depositors vs waves 1 to 3"),

 dict(brand="cv", date="Thu 31 Dec", time="18:00", group="THIS WEEK",
      name="New Games Newsletter &ndash; CasinoVibes",
      status="Proposed, so Amir has not decided yet &middot; checked 30 Dec 09:50 CET. Unchanged overnight, still at the offer and decision stage: the offer terms (minimum deposit, validity) are not set, the Pragmatic game is a team pick and there is no bonus code. Approve becomes available once the offer is complete. The generic CV New Games template in RapidPace was last updated 17 Dec and still carries that week&rsquo;s four games, so this week&rsquo;s releases have to go in before it can send. The 24 Dec round did go out: 8,084 delivered at 20.6% opens and 0.4% clicks on the NVIP list, and 236 delivered at 63.6% opens and 35.6% clicks on the HOT + Medium active list", scls="blocked", cost="&asymp; &euro;150",
      who="All players seen in the last 12 months, no VIP, marketing consent; active HOT + Medium get the free-spins version &middot; Metabase Q555, Medium version with &euro;10 from Q615, exclusion list Q557",
      what="10 free spins at &euro;1 on Pragmatic game &ndash; team picks, no deposit needed. 1x wagering on winnings. Max bet &euro;5. Subject: New games this week at CasinoVibes",
      why="Weekly information email with the new game releases. Medium players get a &euro;10 bonus: 32 of 76 Medium claims led to a deposit within 7 days (&euro;7,346 deposits for &euro;1,157 paid out). HOT players get none: their &euro;10 bonus paid out &euro;1,673 against &euro;2,360 deposits",
      when="Thu 31 Dec, 18:00 CET",
      measure="Clicks on the new-game tiles",
      tmpl=[("English","cv-new-games.html")]),

 dict(brand="cv", date="Thu 31 Dec", time="18:00", group="THIS WEEK",
      name="VIP New Games Newsletter &ndash; CasinoVibes",
      status="Needs preparation &middot; backoffice setup &middot; checked 30 Dec 09:50 CET. Unchanged overnight. Step 3 is the backoffice check that NEWSLETTERVIP is active, then the player list from Metabase CV 660 and the SendGrid draft. The template in RapidPace is still the 17 Dec one and it does not match the brief on two counts: the subject reads &quot;Your weekly VIP New Games Newsletter is here&quot; against the brief&rsquo;s &quot;New games this week + your VIP bonus&quot;, and the four games are still Big Bass Cluster Catch, Showdown: Max Duel, Mad Santa Triple Christmas and 3 Bonsai Trees, which are two weeks old for a 31 Dec send. The &euro;10 / &euro;20 bonus block does match the brief", scls="prep", cost="&asymp; &euro;310", vip=True,
      who="CasinoVibes VIP tiers Potential VIP to Platinum VIP (VIP labels), marketing consent; Dormant VIP and EX VIP excluded &middot; about 119 players &middot; Metabase CV 660 (live, VIP tier + Newsletter bonus columns)",
      what="This week's new games + a free bonus (NEWSLETTERVIP, 1x wagering): &euro;10 for Potential VIP, Bronze and Silver, &euro;20 for Gold and Platinum. Max bet &euro;5",
      why="CasinoVibes's best VIP email. VIPs who claimed it, 15 Oct to 9 Dec: 80 of 86 deposited, &euro;146,627 deposits, &euro;2,512 bonus cost. &euro;20 for Gold and Platinum: 15 of 21 claims led to a deposit within 7 days, &euro;51,576 deposits for &euro;200 paid out. Low-value claimers (Very Low, Low, Dormant, Winner) are left out",
      when="Thu 31 Dec, 18:00 CET",
      measure="About 10 depositors a week from VIP tiers",
      tmpl=[("English","cv-new-games-vip.html")]),

 dict(brand="ab", date="Thu 31 Dec", time="18:00", group="THIS WEEK",
      name="New Games Newsletter &ndash; ArcaneBet",
      status="Proposed, so Amir has not decided yet &middot; checked 30 Dec 09:50 CET. Unchanged overnight. No bonus for anyone, so the backoffice step is only a check that the promotions featured are live. In RapidPace there is an AB New Games (23 Dec) template from 22 Dec plus the generic AB New Games from 17 Dec; this week&rsquo;s games still have to go in", scls="prep", cost="&asymp; &euro;0",
      who="All ArcaneBet players active in the last 120 days (logged in, bet or deposited &ndash; bonus-only play counts), non-VIP and VIP, marketing consent &middot; about 1,930 players &middot; Metabase AB 504 (live, by market slot), Q429, exclusion list Q430",
      what="This week's new games. No bonus for anyone. Subject: New games this week at ArcaneBet",
      why="Weekly information email with the new game releases. No bonus for anyone: Medium claims rarely led to a deposit (7 of 31, &euro;563 deposits for &euro;167 paid out) and HOT is a single player",
      when="Thu 31 Dec, 18:00 CET",
      measure="Clicks on the new-game tiles",
      tmpl=[("English","ab-new-games.html")]),

 dict(brand="ab", date="Thu 31 Dec", time="18:00", group="THIS WEEK",
      name="VIP New Games Newsletter &ndash; ArcaneBet",
      status="Proposed, so Amir has not decided yet &middot; checked 30 Dec 09:50 CET. Unchanged overnight. Step 1 is ticked and the Hub is at the decision. The template is already built: AB New Games VIP (28 Dec) was created in RapidPace on 28 Dec at 09:19, subject &quot;New games this week + your VIP bonus&quot;, games Fortune Avengers, Throne of Gold, Gorilla Xmas Blast and Flight of Thunderbird, bonus block &euro;10 or &euro;20 with code NEWSLETTERVIP at 1x wagering, max bet &euro;5 or currency equivalent, all of which matches the brief. The Hub&rsquo;s own content note says it is as 16 Dec and features the previous week&rsquo;s releases, so the games and the (28 Dec) name want a look before it goes", scls="prep", cost="&asymp; &euro;140", vip=True,
      who="ArcaneBet VIP tiers Potential VIP to Platinum VIP (VIP labels), marketing consent; Dormant VIP and EX VIP excluded &middot; about 20 players &middot; Send list &ndash; Metabase AB 498 (live, VIP tier + Newsletter bonus + Market slot)",
      what="This week's new games + a free bonus (NEWSLETTERVIP, 1x wagering): &euro;10 for Potential VIP, Bronze and Silver, &euro;20 for Gold and Platinum (or CAD/NZD). Max bet &euro;5",
      why="ArcaneBet's best VIP email. VIPs who claimed it, 15 Oct to 9 Dec: 21 of 22 deposited, &euro;54,256 deposits, &euro;1,109 bonus cost. &euro;10 for Potential VIP to Silver, &euro;20 for Gold and Platinum. Bronze deposited at both amounts (45 of 56 claims at &euro;10, 17 of 22 at &euro;20). Low-value claimers (Very Low, Low, Dormant, Excluded) are left out",
      when="Thu 31 Dec, 18:00 CET",
      measure="About 3 depositors a week",
      tmpl=[("English","ab-new-games-vip.html")]),

 dict(brand="ab", date="Fri 1 Jan", time="16:30", group="THIS WEEK",
      name="Weekend email &ndash; ArcaneBet (no tournament confirmed)",
      status="Proposed, so Amir has not decided yet &middot; checked 30 Dec 09:50 CET. Unchanged overnight. There is no bonus, so the backoffice step is only a check that what the email features is live. The headline depends on whatever competition is live on 1 Jan; if none is, it falls back to the Game of the Week. Nothing sits under &quot;Not yet confirmed&quot; or &quot;Upcoming&quot; in the Hub&rsquo;s Promotions list, both of which are empty, so the headline still has to be settled on the day. Subject B also carries a {game} placeholder, and the Hub&rsquo;s Promotions list and the CasinoVibes site disagree on this week&rsquo;s Game of the Week: the Hub says The Blizzard Line Hold &amp; Hit 3x3 (Spinomenal), the live CasinoVibes page says 3 Zeus Pots. arcanebet.com could not be checked this morning because the Argentinian VPN was off", scls="prep", cost="&asymp; &euro;0",
      who="ArcaneBet non-VIP, active in the last 30 days: A) 2 Low + 3 Medium + 3 HOT &middot; B) 1 Very Low (recount on the day) &middot; about 402 players &middot; Segmentation Q470, exclusion list Q430",
      what="No additional bonus. Only what is live on 1 Jan: a weekend tournament, the Arena and Game of the Week, and any provider promotions still running. Subject A: Start the year on the leaderboard &middot; Subject B: {game} is this week's Game of the Week",
      why="A prize to play for that weekend, sent in each market's own evening. The first ArcaneBet weekend tournament (BGaming, 4 to 6 Dec) had no email and play did not move (12 players vs 11)",
      when="Fri 1 Jan, 16:30 CET",
      measure="Weekend depositors and repeat players vs earlier weekends (no holdout)",
      tmpl=[("English","ab-weekend.html")]),
]

GROUPS = [
 ("Welcome and no deposit", ["welcome-day0","no-deposit-day1","no-deposit-day3","no-deposit-day7"]),
 ("First deposit and early life", ["first-deposit-confirmed","first-deposit-help","first-week","second-deposit-nudge","conversion-boost","quiet-3-days"]),
 ("Weekly plan and boosts", ["weekly-plan-nvip","weekly-plan-vip","weekly-boost","vip-weekly-boost"]),
 ("Weekend, tournaments and promotions", ["weekend","cashback-reminder","play-together","adhoc-18dec","12days","pragmatic-sunday","loyalty-refer"]),
 ("Newsletters", ["new-games","new-games-vip"]),
 ("Lapsed and reactivation", ["lapsed-reactivation","lapsed-reminder","vip-reactivation","vip-reminder"]),
 ("Withdrawals", ["first-withdrawal","withdrawal-approved"]),
]

files = sorted(glob.glob('cv-*.html') + glob.glob('ab-*.html'))
def base_key(f):
    s = re.sub(r'^(cv|ab)-', '', f[:-5])
    s = re.sub(r'^fi-', '', s)
    s = re.sub(r'-(a|b)-fi$', '', s)
    s = re.sub(r'-(fi|eur|a|b)$', '', s)
    return s

used=set(); lib=[]
for gname, keys in GROUPS:
    rows=[]
    for k in keys:
        for brand in ('cv','ab'):
            v=[f for f in files if f.startswith(brand+'-') and base_key(f)==k]
            if not v: continue
            used.update(v)
            rows.append(dict(brand=brand, title=title(min(v,key=len)), files=sorted(v,key=len)))
    if rows: lib.append(dict(group=gname, rows=rows))
left=[f for f in files if f not in used]
if left: lib.append(dict(group="Other", rows=[dict(brand=('cv' if f.startswith('cv') else 'ab'), title=title(f), files=[f]) for f in left]))

shell = SHELL
import subprocess
BUILD = subprocess.check_output(['git','rev-parse','--short','HEAD']).decode().strip()

# ---------------------------------------------------------------- overrides
# Decisions taken after the Hub was last written. The sync rebuilds SENDS from
# the Hub, so without this it reverts them on every run. Each entry says who
# decided and when, and shows on the card as "Ahead of the Hub" so nobody reads
# the calendar as agreeing with a Hub that says something else.
#
# Clear an entry the moment the Hub catches up. This is a holding pen, not a
# second source of truth: if an entry is still here in a week, chase the Hub.
OVERRIDES = [
]

def apply_overrides(sends):
    hit = 0
    for o in OVERRIDES:
        brand, date, time = o["match"]
        for s in sends:
            if (s.get("brand"), s.get("date"), s.get("time")) == (brand, date, time):
                s.update(o["set"])
                for find, repl in o.get("sub", []):
                    for k, v in list(s.items()):
                        if isinstance(v, str) and find in v and repl not in v:
                            s[k] = v.replace(find, repl)
                s["hubdiff"] = ("The Hub still says: " + o["was"] + ". Changed by " + o["by"]
                                + ". The calendar follows the decision, the Hub has not been updated yet.")
                hit += 1
    missed = len(OVERRIDES) - hit
    if missed:
        print("  !! %d override(s) matched nothing: check the date or time still exists" % missed)
    return hit

_n = apply_overrides(SENDS)
print("overrides applied:", _n, "of", len(OVERRIDES))

out = shell.replace('{{BUILD}}', BUILD).replace('{{BASE}}', BASE).replace('{{SENDS}}', json.dumps(SENDS)).replace('{{LIB}}', json.dumps(lib))
open('calendar.html','w',encoding='utf-8').write(out)
open('index.html','w',encoding='utf-8').write(out)   # the calendar is the landing page
print('ok', len(SENDS), 'sends,', sum(len(g["rows"]) for g in lib), 'library rows,', len(files), 'templates')
