import re, glob, json

BASE = ""   # relative: works on GitHub Pages and inside the Claude artifact (sandbox blocks cross-origin iframes)

def title(f):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<title>(.*?)</title>', s, re.S)
    return m.group(1).strip() if m else f

SENDS = [
 dict(brand="cv", date="Fri 18 Dec", time="16:30", group="THIS WEEK",
      name="Penguin King Weekend Tournament",
      status="In RapidPace &middot; 7481 EN + 7502 FI", scls="ready", cost="&asymp; &euro;0",
      who="Marketing consent and a deposit in the last 90 days, or a current VIP label &middot; 1,734 players on Bogdan's list of 18 Dec. Language FI 1,416 and EN 318",
      what="No bonus. Every &euro;1 wagered in the tournament games is one point, the top ten share &euro;1,000 in bonus money with 1&times; wagering",
      why="Drive weekend play without spending bonus budget. Same tournament runs on both brands",
      when="Fri 18 Dec, 16:30 CET. Tournament window Fri 12:00 to Sun 23:59 CET",
      measure="Weekend wagering and tournament entries against the Hacksaw weekend of 11 Dec",
      tmpl=[("English","cv-adhoc-18dec.html"),("Suomi","cv-adhoc-18dec-fi.html")],
      crm=[("English &middot; 7481","https://app.rapidpacecrm.com/kti6tdgacg/templates/email/7481"),
           ("Suomi &middot; 7502","https://app.rapidpacecrm.com/kti6tdgacg/templates/email/7502")]),
 dict(brand="ab", date="Fri 18 Dec", time="16:30", group="THIS WEEK",
      name="Penguin King Weekend Tournament",
      status="In RapidPace &middot; 7498", scls="ready", cost="&asymp; &euro;0",
      who="160 players on Bogdan's list of 18 Dec. Canada 57, New Zealand 24, rest of world 79",
      what="Same tournament and prize split as CasinoVibes, in Arcanebet's voice and tokens",
      why="Hub: Penguin King Weekend Tournament &ndash; ArcaneBet",
      when="Fri 18 Dec, 16:30 CET",
      measure="Weekend wagering against the Hacksaw weekend of 11 Dec",
      tmpl=[("English","ab-adhoc-18dec.html")],
      crm=[("Template 7498","https://app.rapidpacecrm.com/xzmbsrrysf/templates/email/7498")]),

 dict(brand="cv", date="Sat 19 Dec", time="11:00", group="THIS WEEK",
      name="12 Days of Christmas &ndash; Day 6 reminder (wager &euro;75)",
      status="Needs preparation &middot; player list from Metabase", scls="prep", cost="&asymp; &euro;0", vip=True,
      who="VIP, about 112, Metabase CV 654. Excludes EX VIP, EX VIP Closed-SE and Elite VIP",
      what="Wager &euro;75 and get a &euro;3 bonus. 1&times; wagering, &euro;5 max bet, valid 7 days. No bonus code",
      why="Day 6 of the 12 Days campaign. These VIPs have had days 1 to 5",
      when="Sat 19 Dec, 11:00 CET",
      measure="Mission completions against days 1 to 5",
      tmpl=[("English","cv-12days-day6.html")]),
 dict(brand="cv", date="Sat 19 Dec", time="16:30", group="THIS WEEK",
      name="Loyalty Club + Refer a Friend",
      status="Needs preparation &middot; backoffice setup", scls="prep", cost="&asymp; &euro;0",
      who="About 1,734, Metabase CV 657, split on Language into FI and EN. Same email for VIP and non-VIP",
      what="No offer. Coins now earn up to 5&times; faster, 3&times; wagering on coin bonuses, plus the referral programme",
      why="Amir's approved copy. Level numbers only, never level names",
      when="Sat 19 Dec, 16:30 CET",
      measure="Loyalty page visits and referral link shares",
      tmpl=[("English","cv-loyalty-refer.html"),("Suomi","cv-loyalty-refer-fi.html")]),

 dict(brand="cv", date="Sun 20 Dec", time="11:00", group="THIS WEEK",
      name="12 Days of Christmas &ndash; Day 7 reminder (2 deposits of &euro;30+)",
      status="Needs preparation &middot; player list from Metabase", scls="prep", cost="&asymp; &euro;0", vip=True,
      who="VIP, same list as Day 6",
      what="Two deposits of &euro;30 or more, then 20 free spins on Sweet Bonanza Xmas 2500",
      why="Day 7 of the 12 Days campaign",
      when="Sun 20 Dec, 11:00 CET",
      measure="Mission completions against days 1 to 6",
      tmpl=[("English","cv-12days-day7.html")]),
 dict(brand="cv", date="Sun 20 Dec", time="16:30", group="THIS WEEK",
      name="Pragmatic Sunday &ndash; Holiday Prize Express + deposit spins",
      status="Waiting on the Hub &middot; game and bonus code", scls="blocked", cost="&asymp; &euro;1,200",
      who="Non-VIP depositors of the last 14 days with no deposit since Fri 18 Dec 00:00 CET, marketing consent &middot; about 386 players, Metabase CV 655",
      what="60 free spins at &euro;0.20 on a Pragmatic game from Bogdan's lobby file, after a &euro;40 deposit. 1&times; wagering on winnings, max bet &euro;5",
      why="Sunday is the weakest deposit day. Pragmatic's Holiday Prize Express promotion with Sunday deposit spins",
      when="Sun 20 Dec, 16:30 CET",
      measure="Sunday depositors and claims against the last six Sundays. CasinoVibes Sunday average is about &euro;14.6k in deposits",
      tmpl=[("English","cv-pragmatic-sunday.html")]),
 dict(brand="ab", date="Sun 20 Dec", time="16:30", group="THIS WEEK",
      name="Pragmatic Sunday &ndash; Holiday Prize Express + deposit spins",
      status="Waiting on the Hub &middot; game and bonus code", scls="blocked", cost="&asymp; &euro;180",
      who="Non-VIP depositors of the last 14 days with no deposit since Fri 18 Dec 00:00 CET, marketing consent &middot; about 36 players, Metabase AB 484. Canada, New Zealand and rest of world",
      what="60 free spins at &euro;0.20 on a Pragmatic game from Bogdan's lobby file, after a &euro;40 deposit or the CAD / NZD equivalent. 1&times; wagering on winnings, max bet &euro;5",
      why="Same as CasinoVibes: Pragmatic's Holiday Prize Express with Sunday deposit spins",
      when="Sun 20 Dec, 16:30 CET",
      measure="Sunday depositors and claims against the last six Sundays",
      tmpl=[("English","ab-pragmatic-sunday.html")]),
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

shell = open('/tmp/claude-0/-home-claude-vbtech/416448b2-9d00-59a4-a5ec-0cb71e0646ce/scratchpad/cal2-shell.html', encoding='utf-8').read()
import subprocess
BUILD = subprocess.check_output(['git','rev-parse','--short','HEAD']).decode().strip()
out = shell.replace('{{BUILD}}', BUILD).replace('{{BASE}}', BASE).replace('{{SENDS}}', json.dumps(SENDS)).replace('{{LIB}}', json.dumps(lib))
open('calendar.html','w',encoding='utf-8').write(out)
open('index.html','w',encoding='utf-8').write(out)   # the calendar is the landing page
print('ok', len(SENDS), 'sends,', sum(len(g["rows"]) for g in lib), 'library rows,', len(files), 'templates')
