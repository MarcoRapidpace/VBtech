import re, html, glob, os

BASE = "https://marcorapidpace.github.io/VBtech/"

def title(f):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<title>(.*?)</title>', s, re.S)
    return m.group(1).strip() if m else f

# ---- dated sends -------------------------------------------------------
# (time, brand, name, audience, offer, status class, status label, [(label, file)])
DAYS = [
 ("Friday 18 December", "Live today", [
   ("16:30", "cv", "Penguin King Weekend Tournament",
    "1,734 players from Bogdan's list of 18 Dec. Language FI 1,416 and EN 318, so Finnish is 82% of this send",
    "No bonus. Tournament runs Fri 12:00 to Sun 23:59 CET, every &euro;1 wagered is a point, top 10 share &euro;1,000",
    "live", "In RapidPace &middot; 7481",
    [("English", "cv-adhoc-18dec.html"), ("Suomi", "cv-adhoc-18dec-fi.html")]),
   ("16:30", "ab", "Penguin King Weekend Tournament",
    "160 players from Bogdan's list of 18 Dec. Canada 57, New Zealand 24, rest of world 79",
    "Same tournament and prize split as CasinoVibes, Arcanebet voice and tokens",
    "live", "In RapidPace &middot; 7498",
    [("English", "ab-adhoc-18dec.html")]),
 ]),
 ("Saturday 19 December", "Drafted, not yet in RapidPace", [
   ("11:00", "cv", "12 Days of Christmas, Day 6",
    "VIP, about 112, Metabase CV 654. Excludes EX VIP, EX VIP Closed-SE and Elite VIP",
    "Wager &euro;75, get a &euro;3 bonus. 1&times; wagering, &euro;5 max bet, 7 days. No bonus code",
    "draft", "Approved by Amir 16 Dec",
    [("English", "cv-12days-day6.html")]),
   ("16:30", "cv", "Loyalty Club and Refer a Friend",
    "About 1,734, Metabase CV 657, split on Language into FI and EN. Same email for VIP and non-VIP",
    "No offer. Coins earn up to 5&times; faster, plus the referral programme",
    "draft", "Approved by Amir 16 Dec",
    [("English", "cv-loyalty-refer.html"), ("Suomi", "cv-loyalty-refer-fi.html")]),
 ]),
 ("Sunday 20 December", "Drafted, waiting on the Hub", [
   ("11:00", "cv", "12 Days of Christmas, Day 7",
    "VIP, same list as Day 6",
    "Two deposits of &euro;30 or more, get 20 free spins on Sweet Bonanza Xmas 2500",
    "draft", "Approved by Amir 16 Dec",
    [("English", "cv-12days-day7.html")]),
   ("16:30", "cv", "Pragmatic Sunday",
    "Non-VIP, about 386, Metabase CV 655, budget about &euro;400",
    "Deposit &euro;40, take 20 free spins at &euro;0.20 on a Pragmatic game",
    "blocked", "Game and bonus code still to come from the Hub",
    [("English", "cv-pragmatic-sunday.html")]),
   ("16:30", "ab", "Pragmatic Sunday",
    "Canada, New Zealand and rest of world, about 36, Metabase AB 484, budget about &euro;60",
    "Same offer as CasinoVibes",
    "blocked", "Game and bonus code still to come from the Hub",
    [("English", "ab-pragmatic-sunday.html")]),
 ]),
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
def stem(f): return re.sub(r'^(cv|ab)-', '', f[:-5])
def base_key(f):
    s = stem(f)
    s = re.sub(r'^fi-', '', s)
    s = re.sub(r'-(fi|eur|a|b)$', '', s)
    s = re.sub(r'-(a|b)-fi$', '', s)
    return s

used = set()
rows_by_group = []
for gname, keys in GROUPS:
    rows = []
    for k in keys:
        for brand in ('cv','ab'):
            variants = [f for f in files if f.startswith(brand+'-') and base_key(f) == k]
            if not variants: continue
            for f in variants: used.add(f)
            main = min(variants, key=len)
            rows.append((brand, title(main), variants))
    if rows: rows_by_group.append((gname, rows))
leftover = [f for f in files if f not in used]
if leftover:
    rows_by_group.append(("Other", [( 'cv' if f.startswith('cv') else 'ab', title(f), [f]) for f in leftover]))

def vbtn(f):
    lbl = 'Suomi' if f.endswith('-fi.html') or '-fi-' in f or f.startswith('cv-fi-') else ('EUR' if f.endswith('-eur.html') else ('A' if f.endswith('-a.html') else ('B' if f.endswith('-b.html') else 'View')))
    return '<a class="btn%s" href="%s%s" target="_blank" rel="noopener">%s</a>' % ('' if lbl=='View' else ' alt', BASE, f, lbl)

out = []
for dayname, daynote, sends in DAYS:
    out.append('<div class="daygroup"><div class="dayhead"><h3>%s</h3><span>%s</span></div>' % (dayname, daynote))
    for time, brand, name, aud, offer, scls, slab, tmpls in sends:
        btns = ''.join(vbtn(f) for _, f in tmpls)
        out.append(
          '<div class="send %s">'
          '<div class="sendtop"><span class="time">%s</span>'
          '<span class="brand %s">%s</span>'
          '<span class="name">%s</span>'
          '<span class="status %s">%s</span></div>'
          '<div class="meta"><b>Audience</b> %s</div>'
          '<div class="meta"><b>Offer</b> %s</div>'
          '<div class="btns">%s</div></div>'
          % (scls, time, brand, 'CasinoVibes' if brand=='cv' else 'Arcanebet', name, scls, slab, aud, offer, btns))
    out.append('</div>')
sends_html = '\n'.join(out)

lib = []
for gname, rows in rows_by_group:
    lib.append('<div class="section-title">%s</div><div class="lib">' % gname)
    for brand, t, variants in rows:
        lib.append('<div class="libitem"><span class="brand %s">%s</span><span class="subj">%s</span><span class="btns">%s</span></div>'
                   % (brand, 'CV' if brand=='cv' else 'AB', t, ''.join(vbtn(f) for f in variants)))
    lib.append('</div>')
lib_html = '\n'.join(lib)

PAGE = open('/tmp/claude-0/-home-claude-vbtech/416448b2-9d00-59a4-a5ec-0cb71e0646ce/scratchpad/cal-shell.html', encoding='utf-8').read()
open('calendar.html','w',encoding='utf-8').write(PAGE.replace('{{SENDS}}', sends_html).replace('{{LIB}}', lib_html))
print('calendar.html written,', len(files), 'templates,', sum(len(r) for _,r in rows_by_group), 'library rows')
