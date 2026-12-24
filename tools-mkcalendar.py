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
  <p class="lede">21 to 26 December. Every send with its brief as it stands in the CRM Hub, and a button that opens the template exactly as a player will receive it.</p>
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
 dict(brand="cv", date="Wed 23 Dec", time="16:30", group="THIS WEEK",
      name="Christmas Draw last day + Pragmatic Weekend Tournament &ndash; all players, VIPs included",
      status="Missed, and the tournament is now in the copy &middot; the Hub moved this to Missed: 16:30 on 23 Dec passed with no send and its email results carry nothing for it. All six versions are now in RapidPace (A, B and C, EN and FI, last updated 23 Dec between 13:11 and 13:19) and the code and game that were missing are filled in: deposit &euro;25 with code GO2500 for 15 free spins at &euro;1 on Gates of Olympus 2500, 10x wagering on winnings, max bet &euro;5, spins valid 7 days, by Sunday 27 December. But A and B now carry a Pragmatic Play Weekend Tournament block, Friday 25 to Sunday 27 Dec, &euro;1,000 for the top 10, with a &quot;Check here on Friday&quot; button, and the brief says to include that only once the tournament is set up. Weekend Tournament 4 is still under &quot;Not yet confirmed&quot; in the Hub for both brands and is on neither promotions page, checked 24 Dec 08:50 CET. Raffle tickets run until Thu 24 Dec 23:59 CET and the draw is on 25 Dec, so the email can still go today once the tournament block comes out or the tournament goes live", scls="blocked", cost="&asymp; &euro;300",
      who="All active CasinoVibes players with marketing consent, VIPs included. A) non-VIP 3 Medium + 3 HOT, active last 30 days (raffle + tournament + Christmas spins offer) &middot; B) non-VIP 1 Very Low + 2 Low, active last 30 days (raffle + tournament, no bonus) &middot; C) VIP labels Potential VIP to Platinum VIP, Recently Lapsed VIP and Dormant VIP, marketing consent; EX VIP excluded (raffle + tournament, no bonus) &middot; about 1,061 players &middot; Segmentation Q615, exclusion list Q557",
      what="Subject: Last day for Christmas raffle tickets is tomorrow. 15 free spins at &euro;1 on Pragmatic tournament game (Gates of Olympus 2500 or The Dog House Megaways 1000 &ndash; to pick) after a &euro;25 deposit. 10x wagering on winnings. Max bet &euro;5",
      why="A real deadline (raffle tickets until 24 Dec, drawn 25 Dec) and a no-bonus reason for top-value dormant players to come back",
      when="Wed 23 Dec, 16:30 CET",
      measure="Version A: claims, depositors, deposits and bonus cost as a share of deposits",
      tmpl=[("Version A","cv-christmas-draw-last-day-a.html"),("A Finnish","cv-christmas-draw-last-day-a-fi.html"),("Version B","cv-christmas-draw-last-day-b.html"),("B Finnish","cv-christmas-draw-last-day-b-fi.html"),("Version C","cv-christmas-draw-last-day-c.html"),("C Finnish","cv-christmas-draw-last-day-c-fi.html")]),

 dict(brand="ab", date="Wed 23 Dec", time="18:00", group="THIS WEEK",
      name="New Games Newsletter &ndash; ArcaneBet",
      status="Did not go out &middot; the Hub has it under Missed as &quot;Sent? Not found in SendGrid&quot;, and its email results carry no ArcaneBet New Games Newsletter since 16 Dec. The SendGrid sync ran at 21:08 on 23 Dec, after the 18:00 slot, so a send would have shown. The template is ready in RapidPace, subject &quot;New games this week at ArcaneBet&quot;, four new slots, no bonus for anyone, and Amir approved the entry at 00:23 on 23 Dec. checked 24 Dec 08:50 CET: it needs a new date or dropping", scls="ready", cost="&asymp; &euro;0",
      who="All players seen in the last 12 months, no VIP, marketing consent &middot; Metabase Q429, exclusion list Q430",
      what="Subject: New games this week at ArcaneBet. This week's new games. No bonus for anyone",
      why="Weekly information email with the new game releases. No bonus for anyone: Medium claims rarely led to a deposit (7 of 31, &euro;563 deposits for &euro;167 paid out) and HOT is a single player",
      when="Wed 23 Dec, 18:00 CET",
      measure="Clicks on the new-game tiles",
      tmpl=[("English","ab-new-games-23dec.html")]),
 dict(brand="cv", date="Wed 23 Dec", time="23:00", group="THIS WEEK",
      name="Christmas spins &ndash; CasinoVibes Canada (draft)",
      status="Built and the code is in &middot; CV Canada Xmas spins was last updated at 14:06 on 23 Dec and now carries the real code MAPLE10 in place of CODE-TBC: 5 free spins at C$0.40 on Sugar Supreme Powernudge already in the account, deposit C$50 or more in one transaction with the code for 10 extra spins at C$2, offer ends Friday 25 December at 17:00 Eastern. Subject &quot;5 free spins for you&quot; matches the brief. The 23:00 slot has passed and the Hub still reads Awaiting sync: its SendGrid results stop at 21:08 on 23 Dec, so the 23:00 send is not covered either way and the 09:30 CET sync will settle it. The Hub&rsquo;s own steps still read no bonus code, no subject line and no artwork. MAPLE10 is the same code on both brands, which is worth confirming is set up separately in each backoffice. checked 24 Dec 08:50 CET", scls="ready", cost="&asymp; &euro;400",
      who="CasinoVibes-registered Canadian players, logged in or registered in the last 120 days, marketing consent; VIPs left out &middot; about 181 players &middot; Metabase CV 672 (live)",
      what="Subject: 5 free spins for you. 5 free spins at &euro;0.4 on Sugar Supreme Powernudge (Pragmatic, lobby-discounted) already in the account, no deposit needed. Deposit C$50 or more in one transaction with the code for 10 extra spins at C$2 each. 10x wagering on winnings. Max bet &euro;5. Offer ends Friday 25 December at 17:00 Eastern Time",
      why="Canada is a new CasinoVibes market: few active players (27 Canadian depositors in the last 120 days, &euro;46k deposits)",
      when="Wed 23 Dec, 23:00 CET",
      measure="Deposit-code claims, depositors and deposits within 48 hours; converted bonus cost for the freebie and the deposit spins separately",
      tmpl=[("English","cv-canada-xmas-spins.html")]),

 dict(brand="ab", date="Wed 23 Dec", time="23:00", group="THIS WEEK",
      name="Christmas spins &ndash; ArcaneBet Canada (draft)",
      status="Built and the code is in &middot; AB Canada Xmas spins was last updated at 14:08 on 23 Dec and now carries the real code MAPLE10 in place of CODE-TBC: 5 free spins at C$0.40 on 5 Lions Megaways 2 already in the account, deposit C$50 or more in one transaction with the code for 10 extra spins at C$2, offer ends Friday 25 December at 17:00 Eastern. Subject &quot;5 free spins for you&quot; matches the brief. The 23:00 slot has passed and the Hub still reads Awaiting sync: its SendGrid results stop at 21:08 on 23 Dec, so the 09:30 CET sync will settle whether it went. MAPLE10 is the same code on both brands, which is worth confirming is set up separately in each backoffice. checked 24 Dec 08:50 CET", scls="ready", cost="&asymp; &euro;350",
      who="ArcaneBet Canada non-VIP past depositors, active in the last 120 days, marketing consent; the 22 Dec lapsed-email players left out &middot; about 98 players &middot; Metabase AB 505 (live)",
      what="Subject: 5 free spins for you. 5 free spins at &euro;0.4 on 5 Lions Megaways 2 (Pragmatic, lobby-discounted) already in the account, no deposit needed. Deposit C$50 or more in one transaction with the code for 10 extra spins at C$2 each. 10x wagering on winnings. Max bet &euro;5. Offer ends Friday 25 December at 17:00 Eastern Time",
      why="Deposit offer for Canadian non-VIP players who have deposited before (Mike wants more deposit offers). Typical Canadian non-VIP deposit about &euro;31 (CAD 50). ArcaneBet free drops alone have not led to deposits (9 Nov: 1,110 claims, no deposits), so the freebie is budgeted as cost and the deposit spins are measured separately",
      when="Wed 23 Dec, 23:00 CET",
      measure="Deposit-code claims, depositors and deposits within 48 hours; converted bonus cost for the freebie and the deposit spins separately",
      tmpl=[("English","ab-canada-xmas-spins.html")]),
 dict(brand="cv", date="Thu 24 Dec", time="11:00", group="THIS WEEK",
      name="12 Days of Christmas &ndash; Day 11 reminder (wager &euro;100)",
      status="Ready, the player list is the only step left &middot; CV 12 Days Day 11 EN and FI are in RapidPace, checked 24 Dec 08:50 CET: subject &quot;Day 11: today's Christmas mission is live&quot;, headline &quot;Wager &euro;100, get a &euro;4 bonus&quot;, credited within 24 hours, 1x wagering, max bet &euro;5, valid 7 days. That matches the brief exactly. Amir approved on 16 Dec at 14:20 and the backoffice step is ticked. The Hub is at step 4 of 7, the player list from Metabase CV 654, and the send is at 11:00 today", scls="ready", cost="&asymp; &euro;0", vip=True,
      who="CasinoVibes VIPs eligible for 12 Days of Christmas (Potential VIP, Bronze, Silver, Gold, Platinum VIP, Recently Lapsed VIP, Dormant VIP; EX VIP excluded), marketing consent &middot; about 107 players &middot; Metabase CV 654 (live)",
      what="Day 11 (24.12) of 12 Days of Christmas: wager &euro;100 &rarr; &euro;4 bonus. Press Join on today's page before playing; real money only on Jingle Vibes games. Reward credited within 24 h, 1&times; wagering, max bet &euro;5, 7 days",
      why="Players must press Join on each day's page before playing, so a daily reminder of that day's mission drives participation. No extra bonus",
      when="Thu 24 Dec, 11:00 CET",
      measure="Daily joiners and completions per mission",
      tmpl=[("English","cv-12days-day11.html"),("Finnish","cv-12days-day11-fi.html")]),

 dict(brand="cv", date="Thu 24 Dec", time="18:00", group="THIS WEEK",
      name="New Games Newsletter &ndash; CasinoVibes",
      status="Proposed, and nothing has moved &middot; the Hub still has this at step 1 with &quot;offer terms not set yet: minimum deposit, validity&quot;, no decision from Amir, no bonus code, no subject line, no layout and no artwork, and Approve reads &quot;available once the offer is complete&quot;. Its last activity was 14 Dec. The only New Games template on CasinoVibes is the generic CV New Games, last updated 17 Dec: subject &quot;Your weekly New Games Newsletter is here&quot; against the brief&rsquo;s &quot;New games this week at CasinoVibes&quot;, and last week&rsquo;s four games (Big Bass Cluster Catch, Showdown: Max Duel, Mad Santa Triple Christmas, 3 Bonsai Trees). checked 24 Dec 08:50 CET. Due at 18:00 today", scls="prep", cost="&asymp; &euro;150",
      who="All players seen in the last 12 months, no VIP, marketing consent; active HOT + Medium get the free-spins version &middot; Metabase Q555, Medium version with &euro;10 from Q615, exclusion list Q557",
      what="Subject: New games this week at CasinoVibes. 10 free spins at &euro;1 on Pragmatic game &ndash; team picks, no deposit needed. 1x wagering on winnings. Max bet &euro;5",
      why="Weekly information email with the new game releases. Medium players get a &euro;10 bonus: 32 of 76 Medium claims led to a deposit within 7 days (&euro;7,346 deposits for &euro;1,157 paid out). HOT players get none: their &euro;10 bonus paid out &euro;1,673 against &euro;2,360 deposits",
      when="Thu 24 Dec, 18:00 CET",
      measure="Clicks on the new-game tiles",
      tmpl=[("English","cv-new-games.html")]),
 dict(brand="cv", date="Fri 25 Dec", time="11:00", group="THIS WEEK",
      name="12 Days of Christmas &ndash; Day 12 reminder (wager &euro;30)",
      status="Ready, the player list is the only step left &middot; CV 12 Days Day 12 EN and FI are in RapidPace, checked 24 Dec 08:50 CET: subject &quot;Day 12: today's Christmas mission is live&quot;, headline &quot;Wager &euro;30, get a &euro;3 bonus&quot;, credited within 24 hours, 1x wagering, max bet &euro;5, valid 7 days, which matches the brief. Amir approved on 16 Dec at 14:20. The Hub is at step 4 of 7, the player list from Metabase CV 654", scls="ready", cost="&asymp; &euro;0", vip=True,
      who="CasinoVibes VIPs eligible for 12 Days of Christmas (Potential VIP, Bronze, Silver, Gold, Platinum VIP, Recently Lapsed VIP, Dormant VIP; EX VIP excluded), marketing consent &middot; about 107 players &middot; Metabase CV 654 (live)",
      what="Day 12 (25.12) of 12 Days of Christmas: wager &euro;30 &rarr; &euro;3 bonus. Press Join on today's page before playing; real money only on Jingle Vibes games. Reward credited within 24 h, 1&times; wagering, max bet &euro;5, 7 days",
      why="Players must press Join on each day's page before playing, so a daily reminder of that day's mission drives participation. No extra bonus",
      when="Fri 25 Dec, 11:00 CET",
      measure="Daily joiners and completions per mission",
      tmpl=[("English","cv-12days-day12.html"),("Finnish","cv-12days-day12-fi.html")]),

 dict(brand="cv", date="Fri 25 Dec", time="12:00", group="THIS WEEK",
      name="Play Together Christmas Calendar &ndash; email 3 (Fri &ndash; Sun)",
      status="Ready &middot; CV Play Together Xmas email 3 EN and FI are in RapidPace, checked 24 Dec 08:50 CET: subject &quot;Free spins for everyone who joins&quot;, Fri 25 free spins for every participant on Ramses Book Deluxe (48 hours), Sat 26 Quest Day, Sun 27 free spin raffles on Bonanza Trillion, all matching the brief. Amir approved on 21 Dec at 13:05. The Hub still reads Needs preparation &middot; backoffice setup, which is a no-op for a send with no bonus", scls="ready", cost="&asymp; &euro;0",
      who="All players who play (active, marketing consent) + streamers &middot; Metabase CV 638 (live)",
      what="Play Together Christmas Calendar (streamer advent calendar, 21&ndash;27 Dec): daily surprise per day plus add-ons and Slot Bounties. No bonus from us. Copy as agreed by Amir in chat (21 Dec)",
      why="Streamer advent calendar 21&ndash;27 Dec with a daily surprise and &euro;2,300+ in add-ons. Mike asked for a weekly Play Together email, also to players who have never played Play Together. 14 Dec Play Together email: 2,792 sent, 37% opens, 1.2% clicks",
      when="Fri 25 Dec, 12:00 CET",
      measure="Play Together buy-ins and players vs last week; clicks to the event pages",
      tmpl=[("English","cv-play-together-3.html"),("Finnish","cv-play-together-3-fi.html")]),
 dict(brand="ab", date="Fri 25 Dec", time="16:30", group="THIS WEEK",
      name="Pragmatic Play Weekend Tournament &ndash; all players, VIPs included",
      status="Waiting on the tournament, the game and a decision &middot; rechecked 24 Dec 08:50 CET: Weekend Tournament 4 is still under &quot;Not yet confirmed&quot; in the Hub for both brands and is on neither the ArcaneBet nor the CasinoVibes promotions page. The Hub is at step 2 of 7, the management decision, with no bonus code, no subject lines and no layout, and the brief&rsquo;s tournament button still reads &quot;slug to confirm when it goes live&quot;. There is no template in RapidPace: the only Pragmatic template on ArcaneBet is AB Pragmatic Sunday from 20 Dec. An email must not feature a promotion that is not live, so this cannot go as briefed until the tournament is set up", scls="blocked", cost="&asymp; &euro;100",
      who="All active ArcaneBet players with marketing consent, VIPs included. A) non-VIP 2 Low + 3 Medium + 3 HOT, active last 30 days (tournament + holiday spins offer) &middot; B) non-VIP 1 Very Low, active last 30 days (no bonus) &middot; C) VIP labels Potential VIP to Platinum VIP and Dormant VIP, marketing consent; EX VIP excluded (version B content, no bonus) &middot; about 402 players &middot; Segmentation Q470, exclusion list Q430",
      what="Subject A: Holiday spins + a &euro;1,000 Pragmatic tournament &middot; Subject B: Holiday prizes all weekend at ArcaneBet. 15 free spins at &euro;1 on Pragmatic tournament game (Gates of Olympus 2500 or The Dog House Megaways 1000 &ndash; to pick) after a &euro;25 deposit (or CAD/NZD). 10x wagering on winnings. Max bet &euro;5",
      why="A prize to play for that weekend, sent in each market's own evening. The first ArcaneBet weekend tournament (BGaming, 4&ndash;6 Dec) had no email and play did not move (12 players vs 11)",
      when="Fri 25 Dec, 16:30 CET. Tournament window 25&ndash;27 Dec",
      measure="Weekend depositors vs earlier weekends (no holdout)"),
 dict(brand="cv", date="Sat 26 Dec", time="15:00", group="THIS WEEK",
      name="External G1 &middot; First deposit 100% up to &euro;20 + 2 Super Spins (FI + EN)",
      status="Needs preparation &middot; proposed offer, no decision yet. All five External CasinoVibes campaigns (CRYPTOSTART, DOGVIBES, LISAA200, START100, VIBEPLUS) sit under &quot;On hold&quot; in the Hub, checked 24 Dec 08:50 CET. The 21 Dec round went out at 16:17 to about 1,730 contacts across the three groups and returned 2 code claims and 1 first depositor in total, at 13 to 14% opens on the English lists", scls="prep", cost="&asymp; &euro;50",
      who="External database, group 1: SendGrid lists EXT Offer Test G1 FI (55) + G1 EN (531) (15.12) &middot; about 586 players",
      what="100% bonus up to &euro;20 on a deposit of &euro;1 or more. 15x wagering on the bonus. Max bet &euro;5. One claim per player",
      why="Acquisition from the pooled external lists. Three offers run side by side on the same day so we can see which converts; every contact gets one email every 5 days, and the offers rotate between groups",
      when="Sat 26 Dec, 15:00 CET",
      measure="Per group: sign-ups (btag 90254055 + sign-up code or email match to the group list) and first depositors (VIBEPLUS2 claim or deposit by email match), compared across the three offers sent the same day"),
 dict(brand="cv", date="Sat 26 Dec", time="15:00", group="THIS WEEK",
      name="External G2 &middot; Offer A &ndash; 5 free spins (The Dog House Megaways) (FI + EN)",
      status="Needs preparation &middot; proposed offer, no decision yet. All five External CasinoVibes campaigns (CRYPTOSTART, DOGVIBES, LISAA200, START100, VIBEPLUS) sit under &quot;On hold&quot; in the Hub, checked 24 Dec 08:50 CET. The 21 Dec round went out at 16:17 to about 1,730 contacts across the three groups and returned 2 code claims and 1 first depositor in total, at 13 to 14% opens on the English lists", scls="prep", cost="&asymp; &euro;50",
      who="External database, group 2: SendGrid lists EXT Offer Test G2 FI (55) + G2 EN (530) (15.12) &middot; about 585 players",
      what="Free spins on The Dog House Megaways (Pragmatic), no deposit needed. 1x wagering on winnings. Max bet &euro;5",
      why="Acquisition from the pooled external lists. Three offers run side by side on the same day so we can see which converts; every contact gets one email every 5 days, and the offers rotate between groups",
      when="Sat 26 Dec, 15:00 CET",
      measure="Per group: sign-ups (btag 90254055 + sign-up code or email match to the group list) and first depositors (VIBEPLUS2 claim or deposit by email match), compared across the three offers sent the same day"),
 dict(brand="cv", date="Sat 26 Dec", time="15:00", group="THIS WEEK",
      name="External G3 &middot; Offer C &ndash; 20 Christmas free spins (Christmas Big Bass Bonanza) (FI + EN)",
      status="Needs preparation &middot; proposed offer, no decision yet. All five External CasinoVibes campaigns (CRYPTOSTART, DOGVIBES, LISAA200, START100, VIBEPLUS) sit under &quot;On hold&quot; in the Hub, checked 24 Dec 08:50 CET. The 21 Dec round went out at 16:17 to about 1,730 contacts across the three groups and returned 2 code claims and 1 first depositor in total, at 13 to 14% opens on the English lists", scls="prep", cost="&asymp; &euro;50",
      who="External database, group 3: SendGrid lists EXT Offer Test G3 FI (55) + G3 EN (530) (15.12) &middot; about 585 players",
      what="Free spins on Christmas Big Bass Bonanza (Pragmatic), no deposit needed. 1x wagering on winnings. Max bet &euro;5",
      why="Acquisition from the pooled external lists. Three offers run side by side on the same day so we can see which converts; every contact gets one email every 5 days, and the offers rotate between groups",
      when="Sat 26 Dec, 15:00 CET",
      measure="Per group: sign-ups (btag 90254055 + sign-up code or email match to the group list) and first depositors (VIBEPLUS2 claim or deposit by email match), compared across the three offers sent the same day"),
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
