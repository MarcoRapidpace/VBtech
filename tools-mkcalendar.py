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
 dict(brand="cv", date="Mon 21 Dec", time="&mdash;", group="THIS WEEK",
      name="Weekly Plan &ndash; what's on this week at CasinoVibes",
      status="Did not reach anyone on 21 Dec &middot; the four CasinoVibes Weekly Plan campaigns of 21 Dec stand at 0 recipients in RapidPace, so no list ever attached. The replacements went out on Tue 22 Dec: RapidPace at 12:00 CET showed Weekly Plan EN 1,850 sent and 935 delivered, FI 1,635 sent and 497 delivered, VIP EN 46 sent and 41 delivered, VIP FI 121 sent and 104 delivered. Delivery on the two non-VIP sends is well below the 92 to 93% of recent CasinoVibes sends and still needs a second look: the Hub&rsquo;s email results stop at 21 Dec, so it has no figures for the 22 Dec replacements. The Hub still shows the 21 Dec entry as Awaiting sync and its own SendGrid refresh failed at 09:38 on 22 Dec. The brief says to include the Fri 25 &ndash; Sun 27 Dec weekend tournament only once it is set up in the competition engine, and the Hub still lists Weekend Tournament 4 under &quot;Not yet confirmed&quot;", scls="blocked", cost="&asymp; &euro;0",
      who="All active CasinoVibes players with marketing consent, VIPs included. No Metabase list linked yet",
      what="Subject: Christmas week at CasinoVibes. This week's live promotions. No extra bonus. Two sends: EN and FI",
      why="A Monday overview of everything live that week (Monday Featured Spins, Game of the Week, Thursday Spin Drop, the weekend tournament, Saturday Reload, 7-Day Vibes, Refer a Friend). No bonus of its own. First sent 7 Dec: 3,690 delivered, 34.9% opens, 7.8% clicks &ndash; the best clicks of any non-VIP CasinoVibes email in the Hub",
      when="Mon 21 Dec, time not set. Approved by Amir 21 Dec 15:07; details changed on Amir's request 21 Dec 16:25",
      measure="Clicks and claims on the week's promotions; depositors during the week",
      tmpl=[("English","cv-weekly-plan-nvip.html"),("Finnish","cv-weekly-plan-nvip-fi.html")]),
 dict(brand="cv", date="Mon 21 Dec", time="14:00", group="THIS WEEK",
      name="Play Together Christmas Calendar &ndash; email 1 (Mon + Tue)",
      status="Awaiting sync &middot; the planned send time has passed; the Hub confirms it at the next SendGrid sync", scls="ready", cost="&asymp; &euro;0",
      who="All players who play (active, marketing consent) + streamers &middot; about 2,800 players &middot; Metabase CV 638 (live)",
      what="Play Together Christmas Calendar (streamer advent calendar, 21&ndash;27 Dec): daily surprise per day plus add-ons and Slot Bounties. No bonus from us. Copy as agreed by Amir in chat (21 Dec)",
      why="Streamer advent calendar 21&ndash;27 Dec with a daily surprise and &euro;2,300+ in add-ons. Mike asked for a weekly Play Together email, also to players who have never played Play Together. 14 Dec Play Together email: 2,792 sent, 37% opens, 1.2% clicks",
      when="Mon 21 Dec, 14:00 CET. Approved by Amir 21 Dec 13:05",
      measure="Play Together buy-ins and players vs last week; clicks to the event pages",
      tmpl=[("English","cv-play-together.html"),("Finnish","cv-play-together-fi.html")]),
 dict(brand="ab", date="Mon 21 Dec", time="16:30", group="THIS WEEK",
      name="Weekly Plan &ndash; Christmas week at ArcaneBet",
      status="Did not reach anyone on 21 Dec &middot; Bogdan ticked sent at 16:17:41 and reopened it three seconds later, and the Hub has the offer and the decision both still open. The RapidPace template was last touched on 22 Dec at 09:01 and was resent on 22 Dec with the dates 22 to 27 December: 398 sent, 366 delivered, 57 opened, 4 clicked at 12:00 CET. The brief says to include the Fri 25 &ndash; Sun 27 Dec weekend tournament only once it is set up in the competition engine", scls="blocked", cost="&asymp; &euro;0",
      who="All active ArcaneBet players with marketing consent, VIPs included",
      what="Subject: Christmas week at arcanebet. This week's live promotions. No extra bonus",
      why="A Monday overview of everything live that week: Holiday Prize Express (Slots and Live Casino), Game of the Week (Christmas Big Bass Bonanza, 21&ndash;27 Dec), ArcaneBet Arena (17&ndash;31 Dec), Pragmatic Drops &amp; Wins and Jackpot Frenzy. Promotions page and competition engine checked 21 Dec 15:07 CET",
      when="Mon 21 Dec, 16:30 CET",
      measure="Clicks and claims on the week's promotions; depositors during the week",
      tmpl=[("English","ab-weekly-plan.html")]),
 dict(brand="cv", date="Tue 22 Dec", time="11:00", group="THIS WEEK",
      name="12 Days of Christmas &ndash; Day 9 reminder (225 spins)",
      status="Built, send time passed &middot; CV 12 Days Day 9 EN and FI were built in RapidPace at 09:08 CET. The Hub still has this at step 4 of 7, player list from Metabase, with no SendGrid draft and no test email ticked, and its last activity is 16 Dec. RapidPace at 12:00 CET showed it sent to 107 players, 26 EN and 81 FI, with no open or click figures yet. The Hub&rsquo;s email results still stop at 21 Dec after the 20:30 sync on 22 Dec and the 09:36 refresh on 23 Dec, so it has no figures for this send", scls="ready", cost="&asymp; &euro;0", vip=True,
      who="CasinoVibes VIPs eligible for 12 Days of Christmas (Potential VIP, Bronze, Silver, Gold, Platinum VIP, Recently Lapsed VIP, Dormant VIP; EX VIP excluded), marketing consent &middot; about 107 players &middot; Metabase CV 654 (live)",
      what="Day 9 (22.12) of 12 Days of Christmas: 225 spins &rarr; &euro;3 bonus. Press Join on today's page before playing; real money only on Jingle Vibes games. Reward credited within 24 h, 1&times; wagering, max bet &euro;5, 7 days",
      why="Players must press Join on each day's page before playing, so a daily reminder of that day's mission drives participation. No extra bonus",
      when="Tue 22 Dec, 11:00 CET. Approved by Amir 16 Dec 14:20",
      measure="Daily joiners and completions per mission",
      tmpl=[("English","cv-12days-day9.html"),("Finnish","cv-12days-day9-fi.html")]),
 dict(brand="cv", date="Tue 22 Dec", time="11:00", group="THIS WEEK",
      name="Christmas &amp; New Year VIP offer",
      status="Ahead of the Hub &middot; built in RapidPace at 08:43 and last updated 09:21 (EN and FI) with subject &quot;Your Christmas and New Year VIP offer: 50% up to &euro;500&quot;, bonus code VIPHOLIDAY500, deposit &euro;50 or more until 3 January, 50% up to &euro;500, 10x wagering within 7 days of activation. RapidPace at 12:00 CET showed it sent to 80 VIPs, 15 EN and 65 FI. The Hub still reads no bonus code, no subject line, no layout and no artwork, and leaves the offer at the proposed step", scls="ready", cost="&asymp; &euro;400", vip=True,
      who="CasinoVibes VIP tiers Bronze VIP to Platinum VIP (VIP labels), all markets, marketing consent; Potential, Dormant and EX VIP excluded &middot; about 81 players &middot; Metabase CV 661 (live)",
      what="50% bonus up to &euro;500 on a deposit of &euro;50 or more. 10x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player. No free spins, valid 22 Dec &ndash; 3 Jan",
      why="One VIP email for 22 Dec &ndash; 3 Jan instead of two weekly VIP sends plus a Christmas send, which would mean three emails in a week. The weekly VIP boost brought 22 depositors each time it ran, and Black Friday's richer offer did no better",
      when="Tue 22 Dec, 11:00 CET",
      measure="About 17 depositors from VIP tiers (VIPBOOST500 VIP tiers: 17 depositors, &euro;9,666 deposits, &euro;458 converted, GGR &euro;6,085)",
      tmpl=[("English","cv-vip-christmas-new-year-offer.html")]),
 dict(brand="cv", date="Tue 22 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 14&ndash;30 days &ndash; 10 free spins",
      status="Ahead of the Hub &middot; built in RapidPace (EN and FI, last updated 11:51) as 2 Super Spins on The Dog House Megaways plus 100% up to &euro;20, code XMASBACK20, subject &quot;2 Super Spins are waiting for you&quot;. The Hub entry still reads 10 free spins with no code. The send time has passed. The Hub has still not picked the send up: its email results and promo codes stop at 21 Dec after the 20:30 sync on 22 Dec and the 09:36 refresh on 23 Dec", scls="ready", cost="&asymp; &euro;300",
      who="non-VIP 2 Low, 3 Medium, 3 HOT, last deposit 14&ndash;30 days ago, marketing consent (Very Low left out) &middot; about 70 players &middot; Segmentation Q615, exclusion list Q557",
      what="Subject: We saved 10 free spins for you. 100% bonus up to &euro;20 on a deposit of &euro;1 or more. 15x wagering on the bonus. Max bet &euro;5. One claim per player. Offer terms not set yet: validity",
      why="Best response of any lapsed group. NVIP free drops (Black Friday) to players 14&ndash;30 days since their last deposit: 67 of 307 deposited within 7 days (22%), &euro;5,133 deposits for &euro;9 converted. Deposit offers to the same group cost 34% of deposits",
      when="Tue 22 Dec, 16:30 CET",
      measure="By segment, free drop 1 Sep &ndash; 10 Dec: Medium 39 of 137 deposited (28%), Low 10 of 80 (13%), at about &euro;0 bonus cost",
      tmpl=[("English","cv-lapsed-14-30.html")]),
 dict(brand="cv", date="Tue 22 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 30&ndash;60 days &ndash; 40% up to &euro;50 (Medium + HOT)",
      status="Ahead of the Hub &middot; built in RapidPace as two versions (EN and FI, last updated 11:52 to 11:54). A: 5 free spins on Sugar Supreme Powernudge plus 50% up to &euro;50, code XMASEXTRA50. B: the same 5 free spins with a Thursday Spin Drop reminder and no code. The Hub entry still reads 40% up to &euro;50 with no spins. The send time has passed. The Hub has still not picked the send up: its email results and promo codes stop at 21 Dec after the 20:30 sync on 22 Dec and the 09:36 refresh on 23 Dec", scls="ready", cost="&asymp; &euro;250",
      who="non-VIP, last deposit 30&ndash;60 days ago, marketing consent: A) 3 Medium + 3 HOT (deposit offer) &middot; B) 2 Low (Spin Drop reminder, no bonus) &middot; about 75 players &middot; Segmentation Q615, exclusion list Q557",
      what="Subject: 40% extra on your next deposit. 40% bonus up to &euro;50 on a deposit of &euro;20 or more. 25x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player",
      why="Free drops still work here: 55 of 529 NVIP players 30&ndash;60 days since their last deposit deposited within 7 days (10%), &euro;4,986 deposits for &euro;350 converted (7%). Deposit offers to this group cost 18%",
      when="Tue 22 Dec, 16:30 CET",
      measure="Medium deposit offers at 30&ndash;60 days, 1 Sep &ndash; 10 Dec: 49 depositors, &euro;4,987 deposits, 6% bonus cost",
      tmpl=[("English","cv-lapsed-30-60.html")]),
 dict(brand="cv", date="Tue 22 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 60&ndash;90 days &ndash; 30% up to &euro;30 (Medium + HOT)",
      status="Ahead of the Hub &middot; built in RapidPace (EN and FI, last updated 11:55) as 5 free spins on Sugar Supreme Powernudge plus 50% up to &euro;30, code XMASEXTRA30. The Hub entry still reads 30% up to &euro;30 with no spins. The send time has passed. The Hub has still not picked the send up: its email results and promo codes stop at 21 Dec after the 20:30 sync on 22 Dec and the 09:36 refresh on 23 Dec", scls="ready", cost="&asymp; &euro;135",
      who="non-VIP 3 Medium + 3 HOT, last deposit 60&ndash;90 days ago, marketing consent &middot; about 33 players &middot; Segmentation Q615, exclusion list Q557",
      what="Subject: 30% extra on your next deposit. 30% bonus up to &euro;30 on a deposit of &euro;20 or more. 10x wagering on the bonus within 5 days. Max bet &euro;5. One claim per player",
      why="Free drops stop paying back here: 17 of 386 NVIP players deposited (4%) and conversions were 71% of deposits. NVIP deposit offers to this group: 26 depositors, &euro;2,555 deposits, &euro;198 converted (8%), inside the 10% cap",
      when="Tue 22 Dec, 16:30 CET",
      measure="Medium deposit offers at 60&ndash;90 days, 1 Sep &ndash; 10 Dec: 14 depositors, &euro;2,056 deposits, 3% bonus cost",
      tmpl=[("English","cv-lapsed-60-90.html")]),
 dict(brand="cv", date="Tue 22 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 90+ days, valuable &ndash; 50% up to &euro;50 deposit offer",
      status="Ahead of the Hub &middot; built in RapidPace (EN and FI, last updated 11:55 to 11:56) as 5 free spins on Sugar Supreme Powernudge plus 50% up to &euro;50, code XMASBACK50. The deposit half matches the Hub; the spins are not in the Hub entry. The send time has passed. The Hub has still not picked the send up: its email results and promo codes stop at 21 Dec after the 20:30 sync on 22 Dec and the 09:36 refresh on 23 Dec", scls="ready", cost="&asymp; &euro;350",
      who="0 Dormant - Top 1% / 5% / 10% / 25% (non-VIP), last deposit 90+ days ago, marketing consent &middot; a quarter of the list each week &middot; about 175 players &middot; Segmentation Q615, exclusion list Q557",
      what="Subject: Welcome back: 50% up to &euro;50. 50% bonus up to &euro;50 on a deposit of &euro;20 or more. 20x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player",
      why="Free drops lose money after 90 days (0.8&ndash;3% deposited; 180+ days converted &euro;1,029 for &euro;413 deposits). Deposit offers still bring players back: 116 NVIP depositors, &euro;11,296 deposits, &euro;2,720 converted (24%). COMEBACK150 was the best reactivation result. Smaller match to fit the 10% cap; only valuable dormant players get it. Dormant Rest, No net value and Very Low get no bonus (Weekly Plan at most once a month)",
      when="Tue 22 Dec, 16:30 CET",
      measure="About 2&ndash;3 depositors a week",
      tmpl=[("English","cv-lapsed-90plus.html")]),
 dict(brand="ab", date="Tue 22 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 14&ndash;30 days &ndash; 2 Super Spins + 100% up to &euro;20 (CA / NZ / other)",
      status="Ahead of the Hub &middot; built in RapidPace at 10:25 and last updated 12:38, after this morning&rsquo;s check found no template. 2 Super Spins on 5 Lions Megaways 2 (Pragmatic Play) plus 100% up to &euro;20, code XMASBACK20, valid until 25 December, subject &quot;Welcome back: 2 Super Spins and 100% up to &euro;20&quot;. That settles the Pragmatic game and the AB code the Hub is still waiting on; the Hub has the entry at step 1 with no subject, layout or artwork", scls="ready", cost="&asymp; &euro;60",
      who="ArcaneBet non-VIP, last deposit 14&ndash;30 days ago, &euro;50+ lifetime deposits, marketing consent &middot; about 4 players &middot; Metabase AB 480 (live, by market slot)",
      what="100% bonus up to &euro;20 on a deposit of &euro;1 or more (or CAD/NZD). 15x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player",
      why="Reactivate recently lapsed non-VIP players with a small offer by days since last deposit; value floor keeps cost down (ArcaneBet over the 10% bonus cap)",
      when="Tue 22 Dec, 16:30 CET. Approved by Amir 21 Dec 15:05",
      measure="Depositors and deposits within 7 days, by code (AB Metabase)",
      tmpl=[("English","ab-lapsed-14-30.html")]),
 dict(brand="ab", date="Tue 22 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 30&ndash;60 days &ndash; 5 FS + 50% up to &euro;50 (CA / NZ / other)",
      status="Ahead of the Hub &middot; built in RapidPace at 10:24 and last updated 12:39, after this morning&rsquo;s check found no template. 5 free spins on 5 Lions Megaways 2 (Pragmatic Play) plus 50% up to &euro;50, code XMASEXTRA50, valid until 25 December, subject &quot;Welcome back: 5 free spins and 50% up to &euro;50&quot;. That settles the Pragmatic game and the AB code the Hub is still waiting on", scls="ready", cost="&asymp; &euro;80",
      who="ArcaneBet non-VIP, last deposit 30&ndash;60 days ago, &euro;50+ lifetime deposits, marketing consent &middot; about 19 players &middot; Metabase AB 481 (live, by market slot)",
      what="50% bonus up to &euro;50 on a deposit of &euro;20 or more (or CAD/NZD). 20x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player",
      why="Reactivate recently lapsed non-VIP players with a small offer by days since last deposit; value floor keeps cost down (ArcaneBet over the 10% bonus cap)",
      when="Tue 22 Dec, 16:30 CET. Approved by Amir 21 Dec 15:05",
      measure="Depositors and deposits within 7 days, by code (AB Metabase)",
      tmpl=[("English","ab-lapsed-30-60.html")]),
 dict(brand="ab", date="Tue 22 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 60&ndash;90 days &ndash; 5 FS + 50% up to &euro;30 (CA / NZ / other)",
      status="Ahead of the Hub &middot; built in RapidPace at 10:24 and last updated 12:40, after this morning&rsquo;s check found no template. 5 free spins on 5 Lions Megaways 2 (Pragmatic Play) plus 50% up to &euro;30, code XMASEXTRA30, valid until 25 December, subject &quot;Welcome back: 5 free spins and 50% up to &euro;30&quot;. That settles the Pragmatic game and the AB code the Hub is still waiting on", scls="ready", cost="&asymp; &euro;60",
      who="ArcaneBet non-VIP, last deposit 60&ndash;90 days ago, &euro;50+ lifetime deposits, marketing consent &middot; about 25 players &middot; Metabase AB 482 (live, by market slot)",
      what="50% bonus up to &euro;30 on a deposit of &euro;20 or more (or CAD/NZD). 15x wagering on the bonus within 5 days. Max bet &euro;5. One claim per player",
      why="Reactivate recently lapsed non-VIP players with a small offer by days since last deposit; value floor keeps cost down (ArcaneBet over the 10% bonus cap)",
      when="Tue 22 Dec, 16:30 CET. Approved by Amir 21 Dec 15:05",
      measure="Depositors and deposits within 7 days, by code (AB Metabase)",
      tmpl=[("English","ab-lapsed-60-90.html")]),
 dict(brand="ab", date="Tue 22 Dec", time="16:30", group="THIS WEEK",
      name="Lapsed 90&ndash;365 days &ndash; 5 FS + 40% up to &euro;50 (CA / NZ / other)",
      status="Ahead of the Hub &middot; built in RapidPace (last updated 12:40) as 5 free spins on 5 Lions Megaways 2 (Pragmatic Play) plus 40% up to &euro;50, code XMASEXTRA40, matching the brief. The Hub still has the offer at the proposed step with no code. The send time has passed. The Hub has still not picked the send up: its email results and promo codes stop at 21 Dec after the 20:30 sync on 22 Dec and the 09:36 refresh on 23 Dec", scls="ready", cost="&asymp; &euro;120",
      who="ArcaneBet non-VIP, last deposit 90&ndash;365 days ago, &euro;200+ lifetime deposits, marketing consent &middot; about 66 players &middot; Metabase AB 483 (live, by market slot)",
      what="40% bonus up to &euro;50 on a deposit of &euro;20 or more (or CAD/NZD). 25x wagering on the bonus within 7 days. Max bet &euro;5. One claim per player",
      why="Reactivate recently lapsed non-VIP players with a small offer by days since last deposit; value floor keeps cost down (ArcaneBet over the 10% bonus cap)",
      when="Tue 22 Dec, 16:30 CET. Approved by Amir 21 Dec 15:05",
      measure="Depositors and deposits within 7 days, by code (AB Metabase)",
      tmpl=[("English","ab-lapsed-90-365.html")]),
 dict(brand="cv", date="Wed 23 Dec", time="11:00", group="THIS WEEK",
      name="12 Days of Christmas &ndash; Day 10 reminder (deposit &euro;50+)",
      status="Built this afternoon &middot; CV 12 Days Day 10 EN and FI went into RapidPace at 14:28 and 14:29, subject &quot;Day 10: today&rsquo;s Christmas mission is live&quot;, deposit &euro;50 or more and get 20 Super Spins on 5 Frozen Charms Megaways at &euro;1 a spin. That matches the Hub brief, and 5 Frozen Charms Megaways is live on the site as this week&rsquo;s Game of the Week. Marco ticked the backoffice, player list, SendGrid draft and test-email steps at 08:46 on 23 Dec and the Hub now reads Ready", scls="ready", cost="&asymp; &euro;0", vip=True,
      who="CasinoVibes VIPs eligible for 12 Days of Christmas (Potential VIP, Bronze, Silver, Gold, Platinum VIP, Recently Lapsed VIP, Dormant VIP; EX VIP excluded), marketing consent &middot; about 107 players &middot; Metabase CV 654 (live)",
      what="Day 10 (23.12) of 12 Days of Christmas: deposit &euro;50+ &rarr; 20 Super Spins on 5 Frozen Charms Megaways. Press Join on today's page before playing; real money only on Jingle Vibes games. Reward credited within 24 h, 1&times; wagering, max bet &euro;5, 7 days",
      why="Players must press Join on each day's page before playing, so a daily reminder of that day's mission drives participation. No extra bonus",
      when="Wed 23 Dec, 11:00 CET",
      measure="Daily joiners and completions per mission",
      tmpl=[("English","cv-12days-day10.html"),("Finnish","cv-12days-day10-fi.html")]),

 dict(brand="cv", date="Wed 23 Dec", time="12:00", group="THIS WEEK",
      name="Play Together Christmas Calendar &ndash; email 2 (Wed + Thu)",
      status="Built this afternoon &middot; CV Play Together Xmas email 2 EN and FI went into RapidPace at 14:30 and 14:31, subject &quot;Today&rsquo;s door: high-bet free spin raffle&quot;, with the Wednesday and Thursday stream schedule and the Slot Bounties line. No bonus from us. Marco ticked the remaining steps at 08:47 on 23 Dec and the Hub now reads Ready", scls="ready", cost="&asymp; &euro;0",
      who="All players who play (active, marketing consent) + streamers &middot; Metabase CV 638 (live)",
      what="Play Together Christmas Calendar (streamer advent calendar, 21&ndash;27 Dec): daily surprise per day plus add-ons and Slot Bounties. No bonus from us. Copy as agreed by Amir in chat (21 Dec)",
      why="Streamer advent calendar 21&ndash;27 Dec with a daily surprise and &euro;2,300+ in add-ons. Mike asked for a weekly Play Together email, also to players who have never played Play Together. 14 Dec Play Together email: 2,792 sent, 37% opens, 1.2% clicks",
      when="Wed 23 Dec, 12:00 CET",
      measure="Play Together buy-ins and players vs last week; clicks to the event pages",
      tmpl=[("English","cv-play-together-2.html"),("Finnish","cv-play-together-2-fi.html")]),
 dict(brand="cv", date="Wed 23 Dec", time="16:30", group="THIS WEEK",
      name="Christmas Draw last day + Pragmatic Weekend Tournament &ndash; all players, VIPs included",
      status="Built but missing the code and the game &middot; all three versions are in RapidPace, EN and FI, built between 14:33 and 14:38, subject &quot;Last day for Christmas raffle tickets is tomorrow&quot;, &euro;2,500 shared by 100 winners drawn on Christmas Day, tickets until Thu 24 Dec 23:59 CET. Version A is named &quot;NEEDS CODE&quot; in RapidPace and its free-spins block still reads CODE-TBC and GAME-TBC. The tournament block is already left out, which is what the brief asks for while Weekend Tournament 4 sits under &quot;Not yet confirmed&quot; for both brands and is absent from both promotions pages, checked 23 Dec 09:55 CET. Amir approved the entry at 00:22 on 23 Dec, so the code and the game are the only things left before 16:30", scls="blocked", cost="&asymp; &euro;300",
      who="All active CasinoVibes players with marketing consent, VIPs included. A) non-VIP 3 Medium + 3 HOT, active last 30 days (raffle + tournament + Christmas spins offer) &middot; B) non-VIP 1 Very Low + 2 Low, active last 30 days (raffle + tournament, no bonus) &middot; C) VIP labels Potential VIP to Platinum VIP, Recently Lapsed VIP and Dormant VIP, marketing consent; EX VIP excluded (raffle + tournament, no bonus) &middot; about 1,061 players &middot; Segmentation Q615, exclusion list Q557",
      what="Subject: Last day for Christmas raffle tickets is tomorrow. 15 free spins at &euro;1 on Pragmatic tournament game (Gates of Olympus 2500 or The Dog House Megaways 1000 &ndash; to pick) after a &euro;25 deposit. 10x wagering on winnings. Max bet &euro;5",
      why="A real deadline (raffle tickets until 24 Dec, drawn 25 Dec) and a no-bonus reason for top-value dormant players to come back",
      when="Wed 23 Dec, 16:30 CET",
      measure="Version A: claims, depositors, deposits and bonus cost as a share of deposits",
      tmpl=[("Version A","cv-christmas-draw-last-day-a.html"),("A Finnish","cv-christmas-draw-last-day-a-fi.html"),("Version B","cv-christmas-draw-last-day-b.html"),("B Finnish","cv-christmas-draw-last-day-b-fi.html"),("Version C","cv-christmas-draw-last-day-c.html"),("C Finnish","cv-christmas-draw-last-day-c-fi.html")]),

 dict(brand="ab", date="Wed 23 Dec", time="18:00", group="THIS WEEK",
      name="New Games Newsletter &ndash; ArcaneBet",
      status="Built this afternoon &middot; AB New Games went into RapidPace at 14:39, subject &quot;New games this week at ArcaneBet&quot;, four new slots (3 Zeus Pots, Wildfire Rush Island Power, Man vs Ape, Lead for Lunch), no bonus for anyone. Amir approved the entry at 00:23 on 23 Dec and the Hub is at the backoffice step, which is a no-op for a send with no bonus", scls="ready", cost="&asymp; &euro;0",
      who="All players seen in the last 12 months, no VIP, marketing consent &middot; Metabase Q429, exclusion list Q430",
      what="Subject: New games this week at ArcaneBet. This week's new games. No bonus for anyone",
      why="Weekly information email with the new game releases. No bonus for anyone: Medium claims rarely led to a deposit (7 of 31, &euro;563 deposits for &euro;167 paid out) and HOT is a single player",
      when="Wed 23 Dec, 18:00 CET",
      measure="Clicks on the new-game tiles",
      tmpl=[("English","ab-new-games-23dec.html")]),
 dict(brand="cv", date="Wed 23 Dec", time="23:00", group="THIS WEEK",
      name="Christmas spins &ndash; CasinoVibes Canada (draft)",
      status="Built but missing the code &middot; CV Canada Xmas spins went into RapidPace at 08:57 on 23 Dec and was last updated at 09:01, subject &quot;5 free spins for you&quot;. The deposit block still reads CODE-TBC: the one-use deposit code has not been created. The Hub entry itself is new, proposed at 01:06 and approved by Amir at 01:08 on 23 Dec, and still records no subject line, no layout and no artwork", scls="blocked", cost="&asymp; &euro;400",
      who="CasinoVibes-registered Canadian players, logged in or registered in the last 120 days, marketing consent; VIPs left out &middot; about 181 players &middot; Metabase CV 672 (live)",
      what="Subject: 5 free spins for you. 5 free spins at &euro;0.4 on Sugar Supreme Powernudge (Pragmatic, lobby-discounted) already in the account, no deposit needed. Deposit C$50 or more in one transaction with the code for 10 extra spins at C$2 each. 10x wagering on winnings. Max bet &euro;5. Offer ends Friday 25 December at 17:00 Eastern Time",
      why="Canada is a new CasinoVibes market: few active players (27 Canadian depositors in the last 120 days, &euro;46k deposits)",
      when="Wed 23 Dec, 23:00 CET",
      measure="Deposit-code claims, depositors and deposits within 48 hours; converted bonus cost for the freebie and the deposit spins separately",
      tmpl=[("English","cv-canada-xmas-spins.html")]),

 dict(brand="ab", date="Wed 23 Dec", time="23:00", group="THIS WEEK",
      name="Christmas spins &ndash; ArcaneBet Canada (draft)",
      status="Built but missing the code &middot; AB Canada Xmas spins went into RapidPace at 09:02 on 23 Dec and was last updated at 09:03, subject &quot;5 free spins for you&quot;. CODE-TBC appears four times in the template: the one-use deposit code has not been created. The Hub entry is new, proposed at 00:54, changed on Amir&rsquo;s request at 00:57 and approved at 01:08 on 23 Dec, and still records no subject line, no layout and no artwork", scls="blocked", cost="&asymp; &euro;350",
      who="ArcaneBet Canada non-VIP past depositors, active in the last 120 days, marketing consent; the 22 Dec lapsed-email players left out &middot; about 98 players &middot; Metabase AB 505 (live)",
      what="Subject: 5 free spins for you. 5 free spins at &euro;0.4 on 5 Lions Megaways 2 (Pragmatic, lobby-discounted) already in the account, no deposit needed. Deposit C$50 or more in one transaction with the code for 10 extra spins at C$2 each. 10x wagering on winnings. Max bet &euro;5. Offer ends Friday 25 December at 17:00 Eastern Time",
      why="Deposit offer for Canadian non-VIP players who have deposited before (Mike wants more deposit offers). Typical Canadian non-VIP deposit about &euro;31 (CAD 50). ArcaneBet free drops alone have not led to deposits (9 Nov: 1,110 claims, no deposits), so the freebie is budgeted as cost and the deposit spins are measured separately",
      when="Wed 23 Dec, 23:00 CET",
      measure="Deposit-code claims, depositors and deposits within 48 hours; converted bonus cost for the freebie and the deposit spins separately",
      tmpl=[("English","ab-canada-xmas-spins.html")]),
 dict(brand="cv", date="Thu 24 Dec", time="11:00", group="THIS WEEK",
      name="12 Days of Christmas &ndash; Day 11 reminder (wager &euro;100)",
      status="Built this afternoon &middot; CV 12 Days Day 11 EN and FI went into RapidPace at 14:53 and 14:54. The Hub still has the entry at step 4, player list from Metabase", scls="ready", cost="&asymp; &euro;0", vip=True,
      who="CasinoVibes VIPs eligible for 12 Days of Christmas (Potential VIP, Bronze, Silver, Gold, Platinum VIP, Recently Lapsed VIP, Dormant VIP; EX VIP excluded), marketing consent &middot; about 107 players &middot; Metabase CV 654 (live)",
      what="Day 11 (24.12) of 12 Days of Christmas: wager &euro;100 &rarr; &euro;4 bonus. Press Join on today's page before playing; real money only on Jingle Vibes games. Reward credited within 24 h, 1&times; wagering, max bet &euro;5, 7 days",
      why="Players must press Join on each day's page before playing, so a daily reminder of that day's mission drives participation. No extra bonus",
      when="Thu 24 Dec, 11:00 CET",
      measure="Daily joiners and completions per mission",
      tmpl=[("English","cv-12days-day11.html"),("Finnish","cv-12days-day11-fi.html")]),

 dict(brand="cv", date="Thu 24 Dec", time="18:00", group="THIS WEEK",
      name="New Games Newsletter &ndash; CasinoVibes",
      status="Proposed &middot; no template in RapidPace yet and the Pragmatic free-spins game for the Medium version is still to pick", scls="prep", cost="&asymp; &euro;150",
      who="All players seen in the last 12 months, no VIP, marketing consent; active HOT + Medium get the free-spins version &middot; Metabase Q555, Medium version with &euro;10 from Q615, exclusion list Q557",
      what="Subject: New games this week at CasinoVibes. 10 free spins at &euro;1 on Pragmatic game &ndash; team picks, no deposit needed. 1x wagering on winnings. Max bet &euro;5",
      why="Weekly information email with the new game releases. Medium players get a &euro;10 bonus: 32 of 76 Medium claims led to a deposit within 7 days (&euro;7,346 deposits for &euro;1,157 paid out). HOT players get none: their &euro;10 bonus paid out &euro;1,673 against &euro;2,360 deposits",
      when="Thu 24 Dec, 18:00 CET",
      measure="Clicks on the new-game tiles",
      tmpl=[("English","cv-new-games.html")]),
 dict(brand="cv", date="Fri 25 Dec", time="11:00", group="THIS WEEK",
      name="12 Days of Christmas &ndash; Day 12 reminder (wager &euro;30)",
      status="Built this afternoon &middot; CV 12 Days Day 12 EN and FI went into RapidPace at 14:55 and 14:56. The Hub still has the entry at step 4, player list from Metabase", scls="ready", cost="&asymp; &euro;0", vip=True,
      who="CasinoVibes VIPs eligible for 12 Days of Christmas (Potential VIP, Bronze, Silver, Gold, Platinum VIP, Recently Lapsed VIP, Dormant VIP; EX VIP excluded), marketing consent &middot; about 107 players &middot; Metabase CV 654 (live)",
      what="Day 12 (25.12) of 12 Days of Christmas: wager &euro;30 &rarr; &euro;3 bonus. Press Join on today's page before playing; real money only on Jingle Vibes games. Reward credited within 24 h, 1&times; wagering, max bet &euro;5, 7 days",
      why="Players must press Join on each day's page before playing, so a daily reminder of that day's mission drives participation. No extra bonus",
      when="Fri 25 Dec, 11:00 CET",
      measure="Daily joiners and completions per mission",
      tmpl=[("English","cv-12days-day12.html"),("Finnish","cv-12days-day12-fi.html")]),

 dict(brand="cv", date="Fri 25 Dec", time="12:00", group="THIS WEEK",
      name="Play Together Christmas Calendar &ndash; email 3 (Fri &ndash; Sun)",
      status="Built this afternoon &middot; CV Play Together Xmas email 3 EN and FI went into RapidPace at 14:57 and 14:58. The Hub still reads Needs preparation &middot; backoffice setup", scls="ready", cost="&asymp; &euro;0",
      who="All players who play (active, marketing consent) + streamers &middot; Metabase CV 638 (live)",
      what="Play Together Christmas Calendar (streamer advent calendar, 21&ndash;27 Dec): daily surprise per day plus add-ons and Slot Bounties. No bonus from us. Copy as agreed by Amir in chat (21 Dec)",
      why="Streamer advent calendar 21&ndash;27 Dec with a daily surprise and &euro;2,300+ in add-ons. Mike asked for a weekly Play Together email, also to players who have never played Play Together. 14 Dec Play Together email: 2,792 sent, 37% opens, 1.2% clicks",
      when="Fri 25 Dec, 12:00 CET",
      measure="Play Together buy-ins and players vs last week; clicks to the event pages",
      tmpl=[("English","cv-play-together-3.html"),("Finnish","cv-play-together-3-fi.html")]),
 dict(brand="ab", date="Fri 25 Dec", time="16:30", group="THIS WEEK",
      name="Pragmatic Play Weekend Tournament &ndash; all players, VIPs included",
      status="Waiting on the game and the tournament &middot; the Pragmatic tournament game is still to pick, no template is in RapidPace, and Weekend Tournament 4 is still &quot;Not yet confirmed&quot; in the Hub. Rechecked 23 Dec 09:55 CET: it is on neither the ArcaneBet nor the CasinoVibes promotions page", scls="blocked", cost="&asymp; &euro;100",
      who="All active ArcaneBet players with marketing consent, VIPs included. A) non-VIP 2 Low + 3 Medium + 3 HOT, active last 30 days (tournament + holiday spins offer) &middot; B) non-VIP 1 Very Low, active last 30 days (no bonus) &middot; C) VIP labels Potential VIP to Platinum VIP and Dormant VIP, marketing consent; EX VIP excluded (version B content, no bonus) &middot; about 402 players &middot; Segmentation Q470, exclusion list Q430",
      what="Subject A: Holiday spins + a &euro;1,000 Pragmatic tournament &middot; Subject B: Holiday prizes all weekend at ArcaneBet. 15 free spins at &euro;1 on Pragmatic tournament game (Gates of Olympus 2500 or The Dog House Megaways 1000 &ndash; to pick) after a &euro;25 deposit (or CAD/NZD). 10x wagering on winnings. Max bet &euro;5",
      why="A prize to play for that weekend, sent in each market's own evening. The first ArcaneBet weekend tournament (BGaming, 4&ndash;6 Dec) had no email and play did not move (12 players vs 11)",
      when="Fri 25 Dec, 16:30 CET. Tournament window 25&ndash;27 Dec",
      measure="Weekend depositors vs earlier weekends (no holdout)"),
 dict(brand="cv", date="Sat 26 Dec", time="15:00", group="THIS WEEK",
      name="External G1 &middot; First deposit 100% up to &euro;20 + 2 Super Spins (FI + EN)",
      status="Needs preparation &middot; proposed offer", scls="prep", cost="&asymp; &euro;50",
      who="External database, group 1: SendGrid lists EXT Offer Test G1 FI (55) + G1 EN (531) (15.12) &middot; about 586 players",
      what="100% bonus up to &euro;20 on a deposit of &euro;1 or more. 15x wagering on the bonus. Max bet &euro;5. One claim per player",
      why="Acquisition from the pooled external lists. Three offers run side by side on the same day so we can see which converts; every contact gets one email every 5 days, and the offers rotate between groups",
      when="Sat 26 Dec, 15:00 CET",
      measure="Per group: sign-ups (btag 90254055 + sign-up code or email match to the group list) and first depositors (VIBEPLUS2 claim or deposit by email match), compared across the three offers sent the same day"),
 dict(brand="cv", date="Sat 26 Dec", time="15:00", group="THIS WEEK",
      name="External G2 &middot; Offer A &ndash; 5 free spins (The Dog House Megaways) (FI + EN)",
      status="Needs preparation &middot; proposed offer", scls="prep", cost="&asymp; &euro;50",
      who="External database, group 2: SendGrid lists EXT Offer Test G2 FI (55) + G2 EN (530) (15.12) &middot; about 585 players",
      what="Free spins on The Dog House Megaways (Pragmatic), no deposit needed. 1x wagering on winnings. Max bet &euro;5",
      why="Acquisition from the pooled external lists. Three offers run side by side on the same day so we can see which converts; every contact gets one email every 5 days, and the offers rotate between groups",
      when="Sat 26 Dec, 15:00 CET",
      measure="Per group: sign-ups (btag 90254055 + sign-up code or email match to the group list) and first depositors (VIBEPLUS2 claim or deposit by email match), compared across the three offers sent the same day"),
 dict(brand="cv", date="Sat 26 Dec", time="15:00", group="THIS WEEK",
      name="External G3 &middot; Offer C &ndash; 20 Christmas free spins (Christmas Big Bass Bonanza) (FI + EN)",
      status="Needs preparation &middot; proposed offer", scls="prep", cost="&asymp; &euro;50",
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
