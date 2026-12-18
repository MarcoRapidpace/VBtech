#!/usr/bin/env python3
"""Check a VBtech feed export against what the CRM needs.

Two modes, because we have never seen the shape RapidPace actually receives
and writing assertions against guessed field names only produces confident
nonsense.

    python3 tools-schemacheck.py describe <file> [...]
        Prints the observed schema: every event type, every field, how often it
        is filled, its types, cardinality and sample values. Run this first.

    python3 tools-schemacheck.py check <file> [...] [--map schema-map.json]
        Runs the checks below. Field names come from the map, which you fill in
        once describe has shown you the real ones. Without a map it falls back
        to the common spellings and says which it guessed.

Takes events as JSON (an array, or one object per file, or JSON Lines) and
profiles as CSV. Detects which by extension and content.

The requirements come from SEGMENTS.md, "Fields the event feed must carry",
and the Sportsbook settlement mapping agreed with Olek on 17 December.
"""
import csv, json, os, re, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone, timedelta

ISO4217 = re.compile(r'^[A-Z]{3}$')
LANGS   = {'bg','cs','el','en','es','fi','fr','it','it-IT','nb','no','pt','sv','de','da'}

# Fallbacks, used when no map is supplied. Replace with the real names via --map.
GUESS = {
  'event_type'     : ['event_type','type','name','event','request_type'],
  'profile_key'    : ['profile_id','user_id','user','customer_id','player_id','external_id'],
  'occurred_at'    : ['occurred_at','timestamp','created_at','event_time','time','date'],
  'amount'         : ['amount','value','sum'],
  'currency'       : ['currency','currency_code'],
  'amount_eur'     : ['amount_eur','eur_amount','base_amount','amount_base','eur_value'],
  'exchange_rate'  : ['exchange_rate','rate','fx_rate'],
  'status'         : ['status','state'],
  'wallet_type'    : ['wallet_type','wallet','account_type'],
  'settlement_type': ['settlement_type','settlement','bet','result'],
  'is_cashout'     : ['is_cashout','cashout'],
  'txn_id'         : ['transaction_uuid','transaction_id','txn_id','id','event_id'],
  'reverses'       : ['reference_transaction_uuid','reference_transaction_id','rollback_of','reverses'],
}
PROFILE_WANT = {
  'consent'   : ['marketing_consent','consent_email','email_consent','urm_marketing_consent',
                 'consent_sms','sms_consent','marketing_consent_email','marketing_consent_sms'],
  'rg_state'  : ['account_status','status','rg_status','self_excluded','exclusion','blocked',
                 'cooling_off','responsible_gambling'],
  'vip'       : ['vip','vip_tier','vip_label','label','labels','account_manager','am'],
  'bonus'     : ['bonus_balance'],
  'last_login': ['last_login','last_login_at','last_session','last_seen'],
  'language'  : ['urm_site_language','site_language','language'],
}
SETTLEMENT_OK = {'lost','won','cashout','refund','refunded'}
STATUS_OK     = {'succeeded','success','completed','approved','pending','failed','declined','rejected','cancelled'}

# ----------------------------------------------------------------- loading

def load(path):
    """Returns (kind, rows). kind is 'events' or 'profiles'."""
    ext = os.path.splitext(path)[1].lower()
    if ext in ('.csv', '.tsv'):
        d = '\t' if ext == '.tsv' else ','
        with open(path, encoding='utf-8-sig', newline='') as fh:
            return 'profiles', list(csv.DictReader(fh, delimiter=d))
    raw = open(path, encoding='utf-8-sig').read().strip()
    if not raw:
        return 'events', []
    try:
        d = json.loads(raw)
    except json.JSONDecodeError:                       # JSON Lines
        rows = []
        for n, line in enumerate(raw.splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                print(f'  ! {os.path.basename(path)} line {n} is not valid JSON: {e}')
        return 'events', rows
    if isinstance(d, dict):
        for k in ('events', 'data', 'items', 'results'):
            if isinstance(d.get(k), list):
                return 'events', d[k]
        return 'events', [d]
    return 'events', d

def flatten(o, p=''):
    out = {}
    if isinstance(o, dict):
        for k, v in o.items():
            out.update(flatten(v, f'{p}{k}.'))
    elif isinstance(o, list):
        out[p[:-1]] = o
    else:
        out[p[:-1]] = o
    return out

def pick(flat, names):
    """First field whose last path segment matches one of names, case-insensitive."""
    low = {k.split('.')[-1].lower(): k for k in flat}
    for n in names:
        if n.lower() in low:
            return low[n.lower()]
    return None

# ----------------------------------------------------------------- describe

def describe(paths):
    buckets = defaultdict(list)
    for p in paths:
        kind, rows = load(p)
        if kind == 'profiles':
            buckets['PROFILES (csv)'].extend(rows)
            continue
        for r in rows:
            f = flatten(r) if isinstance(r, dict) else {'(scalar)': r}
            tk = pick(f, GUESS['event_type'])
            buckets[str(f.get(tk, 'UNKNOWN TYPE')) if tk else 'UNKNOWN TYPE'].append(f)

    for name in sorted(buckets):
        rows = buckets[name]
        print(f'\n=== {name}  ({len(rows)} rows) ' + '=' * max(0, 46 - len(name)))
        fields = sorted({k for r in rows for k in r})
        print(f'{"field":46} {"filled":>7} {"types":16} {"distinct":>8}  examples')
        for fld in fields:
            vals  = [r.get(fld) for r in rows]
            fill  = sum(1 for v in vals if v not in (None, '', [], {}))
            types = Counter(type(v).__name__ for v in vals if v is not None)
            uniq  = {str(v) for v in vals if v not in (None, '')}
            ex    = ', '.join(sorted(uniq)[:3])
            if len(ex) > 46:
                ex = ex[:43] + '...'
            print(f'{fld[:46]:46} {fill:>4}/{len(rows):<3} '
                  f'{",".join(types)[:16]:16} {len(uniq):>8}  {ex}')

# ----------------------------------------------------------------- check

class Report:
    def __init__(self):
        self.items = []
    def add(self, level, scope, msg):
        self.items.append((level, scope, msg))
    def out(self):
        order = {'FAIL': 0, 'WARN': 1, 'INFO': 2}
        self.items.sort(key=lambda i: (order[i[0]], i[1]))
        for lvl, scope, msg in self.items:
            print(f'{lvl:5} {scope:22} {msg}')
        c = Counter(i[0] for i in self.items)
        print(f'\n{c.get("FAIL",0)} failures, {c.get("WARN",0)} warnings, {c.get("INFO",0)} notes')
        return 1 if c.get('FAIL') else 0

def parse_ts(v):
    if isinstance(v, (int, float)):
        n = float(v)
        if n > 1e12:  n /= 1000.0           # milliseconds
        try:    return datetime.fromtimestamp(n, timezone.utc)
        except (OverflowError, OSError, ValueError): return None
    if not isinstance(v, str) or not v.strip():
        return None
    s = v.strip().replace('Z', '+00:00')
    try:    return datetime.fromisoformat(s)
    except ValueError: return None

def check_events(rows, fmap, rep):
    # the union of every key seen, not just the first row's: a field that is
    # absent from row one (a rollback reference, say) is still a real field
    allkeys = {}
    for r in rows:
        allkeys.update({k: None for k in flatten(r)})
    def name(key):
        if key in fmap: return fmap[key]
        g = pick(allkeys, GUESS[key])
        if g: rep.add('INFO', 'field guess', f'{key} -> "{g}" (set it in the map to be sure)')
        return g

    k_type, k_who, k_when = name('event_type'), name('profile_key'), name('occurred_at')
    k_amt, k_cur, k_eur   = name('amount'), name('currency'), name('amount_eur')
    k_st,  k_wal          = name('status'), name('wallet_type')
    k_set, k_cash         = name('settlement_type'), name('is_cashout')
    k_txn, k_rev          = name('txn_id'), name('reverses')

    for key, k in (('event type', k_type), ('profile key', k_who), ('timestamp', k_when)):
        if not k:
            rep.add('FAIL', 'structure', f'no {key} field found on any event')

    flats  = [flatten(r) for r in rows]
    bytype = defaultdict(list)
    for f in flats:
        bytype[str(f.get(k_type, '?'))].append(f)
    rep.add('INFO', 'volume', f'{len(flats)} events across {len(bytype)} types: '
                              + ', '.join(f'{t} {len(v)}' for t, v in sorted(bytype.items())))

    # identity, so an event can be joined to a profile
    if k_who:
        blank = sum(1 for f in flats if not str(f.get(k_who) or '').strip())
        if blank:
            rep.add('FAIL', 'identity', f'{blank} of {len(flats)} events have no {k_who}, '
                                        'these cannot be joined to a profile')

    # timestamps
    if k_when:
        bad = naive = future = 0
        now = datetime.now(timezone.utc)
        for f in flats:
            t = parse_ts(f.get(k_when))
            if t is None:
                bad += 1
            elif t.tzinfo is None:
                naive += 1
            elif t > now + timedelta(hours=1):
                future += 1
        if bad:    rep.add('FAIL', 'timestamps', f'{bad} unparseable {k_when} values')
        if naive:  rep.add('FAIL', 'timestamps', f'{naive} {k_when} values carry no timezone, '
                                                 'so day boundaries are ambiguous')
        if future: rep.add('WARN', 'timestamps', f'{future} {k_when} values are in the future')

    # money
    if k_amt:
        nonnum = sum(1 for f in flats
                     if f.get(k_amt) is not None and not isinstance(f[k_amt], (int, float))
                     and not str(f[k_amt]).replace('.', '', 1).replace('-', '', 1).isdigit())
        if nonnum:
            rep.add('FAIL', 'amounts', f'{nonnum} non-numeric {k_amt} values')
        ints = [f[k_amt] for f in flats if isinstance(f.get(k_amt), int) and f[k_amt]]
        if ints and all(abs(v) >= 1000 for v in ints):
            rep.add('WARN', 'amounts', f'{k_amt} looks like minor units (min abs {min(abs(v) for v in ints)}). '
                                       'Confirm the divisor: the Hub88 samples were hundred-thousandths')
    if k_cur:
        bad = {str(f[k_cur]) for f in flats if f.get(k_cur) and not ISO4217.match(str(f[k_cur]).upper())}
        if bad: rep.add('FAIL', 'currency', f'not ISO-4217: {sorted(bad)[:8]}')
    if k_cur and k_amt:
        if not k_eur:
            rep.add('FAIL', 'currency', 'no EUR value field. Non-EUR amounts cannot be banded '
                                        'into the value tiers without one')
        else:
            miss = sum(1 for f in flats
                       if str(f.get(k_cur, '')).upper() not in ('EUR', '')
                       and f.get(k_eur) in (None, ''))
            if miss: rep.add('FAIL', 'currency', f'{miss} non-EUR events have no {k_eur}')

    if k_st:
        seen = {str(f[k_st]).lower() for f in flats if f.get(k_st)}
        odd  = seen - STATUS_OK
        if odd: rep.add('WARN', 'status', f'unrecognised values {sorted(odd)[:8]}. '
                                          'Only succeeded deposits should count toward value tiers')
    if k_wal:
        seen = {str(f[k_wal]).lower() for f in flats if f.get(k_wal)}
        rep.add('INFO', 'wallet', f'wallet types seen: {sorted(seen)}. Expecting fiat and crypto to be distinguishable')
    else:
        rep.add('WARN', 'wallet', 'no wallet type field, so fiat and crypto deposits cannot be separated')

    # settlements, against the mapping agreed 17 Dec
    if k_set:
        seen = {str(f[k_set]).lower() for f in flats if f.get(k_set)}
        seen = {s for s in seen if not s.startswith('1') and ';' not in s}   # drop raw combo strings
        odd  = seen - SETTLEMENT_OK
        if odd:
            rep.add('FAIL', 'settlements', f'values outside the agreed mapping: {sorted(odd)[:8]}. '
                                           'Agreed on 17 Dec: lost, won, cashout, refund')
        if 'cashout' in seen and not k_cash:
            rep.add('WARN', 'settlements', 'cashout seen but no is_cashout flag')

    # rollbacks, the open question
    rb = [f for f in flats if 'rollback' in str(f.get(k_type, '')).lower()
                           or 'rollback' in str(f.get(k_set, '')).lower()]
    if rb:
        linked = sum(1 for f in rb if k_rev and f.get(k_rev))
        rep.add('INFO', 'rollbacks', f'{len(rb)} rollback events, {linked} carrying a reference to '
                                     'the transaction they reverse')
        if k_rev and k_txn:
            known = {str(f.get(k_txn)) for f in flats if f.get(k_txn)}
            orphan = sum(1 for f in rb if f.get(k_rev) and str(f[k_rev]) not in known)
            if orphan:
                rep.add('WARN', 'rollbacks', f'{orphan} rollbacks reverse a transaction not in this file')
        elif not k_rev:
            rep.add('FAIL', 'rollbacks', 'rollbacks present with no reference to what they reverse, '
                                         'so they cannot be applied')
    else:
        rep.add('WARN', 'rollbacks', 'no rollback events in this sample. Two of the five Hub88 samples '
                                     'were rollbacks, so confirm with Olek how they arrive')

    # duplicates
    if k_txn:
        ids = [str(f[k_txn]) for f in flats if f.get(k_txn)]
        dup = [i for i, n in Counter(ids).items() if n > 1]
        if dup: rep.add('WARN', 'duplicates', f'{len(dup)} repeated {k_txn} values, '
                                              'replay will double-count unless they are idempotent')
        if len(ids) < len(flats):
            rep.add('FAIL', 'duplicates', f'{len(flats)-len(ids)} events have no {k_txn}, '
                                          'so a redelivery cannot be de-duplicated')

def check_profiles(rows, rep):
    cols = list(rows[0].keys())
    rep.add('INFO', 'volume', f'{len(rows)} profiles, {len(cols)} columns')
    def filled(c): return sum(1 for r in rows if str(r.get(c) or '').strip())
    for want, names in PROFILE_WANT.items():
        hits = [c for c in cols if c.strip().lower() in [n.lower() for n in names]]
        if not hits:
            lvl = 'FAIL' if want in ('consent', 'rg_state') else 'WARN'
            rep.add(lvl, f'profile:{want}', 'no column found. Looked for ' + ', '.join(names[:5]))
            continue
        for c in hits:
            f = filled(c)
            vals = sorted({str(r[c]).strip() for r in rows if str(r.get(c) or '').strip()})[:6]
            lvl = 'FAIL' if (want in ('consent', 'rg_state') and f == 0) else 'INFO'
            rep.add(lvl, f'profile:{want}', f'{c}: filled {f}/{len(rows)} ({100*f//len(rows)}%), values {vals}')
    for c in cols:
        if c.strip().lower() in ('urm_site_language', 'site_language', 'language'):
            bad = {str(r[c]).strip() for r in rows
                   if str(r.get(c) or '').strip() and str(r[c]).strip() not in LANGS}
            if bad:
                rep.add('WARN', 'profile:language', f'{c} has values outside the known set: {sorted(bad)[:8]}')

def check(paths, mapfile):
    fmap = json.load(open(mapfile)) if mapfile and os.path.exists(mapfile) else {}
    if mapfile and not fmap:
        print(f'note: no map at {mapfile}, falling back to guessed field names\n')
    rep = Report()
    ev, pr = [], []
    for p in paths:
        kind, rows = load(p)
        (pr if kind == 'profiles' else ev).extend(rows)
    if ev: check_events(ev, fmap, rep)
    if pr: check_profiles(pr, rep)
    if not ev and not pr:
        print('nothing to check'); return 1
    return rep.out()

def main():
    if len(sys.argv) < 3:
        print(__doc__); return 2
    mode, args = sys.argv[1], sys.argv[2:]
    mapfile = None
    if '--map' in args:
        i = args.index('--map'); mapfile = args[i+1]; args = args[:i] + args[i+2:]
    if mode == 'describe':
        describe(args); return 0
    if mode == 'check':
        return check(args, mapfile)
    print(__doc__); return 2

if __name__ == '__main__':
    sys.exit(main())
