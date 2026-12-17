# RapidPace segment build list — VBtech

Source for the value segments: VBtech's **Player Value Segmentation v4** (CasinoVibes, Metabase
question 615, snapshot 24 November 2026). Lifecycle segments come from `journeys.html`.
Built by Marco in the RapidPace BO, once per brand with a `CV –` or `AB –` prefix.

**Arcanebet:** thresholds below are the CasinoVibes v4 values. Same bands on Arcanebet, and how
CAD and NZD deposits convert to EUR, is being confirmed with VBtech. Build AB with these values
and adjust once confirmed.

## Definitions used in every rule

- **Net deposits** = succeeded deposits − succeeded withdrawals, in EUR, fiat wallets only.
  Crypto counts as activity, never as money.
- **90-day net** / **30-day net** = net deposits over the last 90 / 30 days.
- **Active** = a day with a deposit or a wager.
- Tiers refresh daily. VIP status, VIP label and account manager change once a week at the
  Monday VIP review (onboard, offboard, review, keep).

## v4 gates — checked in this order, first match wins

| # | Gate | Result |
|---|---|---|
| 1 | Carries an exclusion label | Excluded |
| 2 | No successful deposit on record | −1 Non-purchaser |
| 3 | No deposit and no wager in 90 days | 0 Dormant, banded |
| 4 | 90-day net €1k+, or 30-day net €500+ (any player age) | VIP, levels 4–8 |
| 5 | First deposit less than 30 days ago | Early life (tier or VIP watch) |
| 6 | Everyone else | Non-VIP, levels 1–3 + HOT |

In RapidPace, each segment below carries the "not in a higher gate" conditions explicitly
(for example, Medium = not excluded, has deposited, active in 90 days, not VIP, not early life,
90-day net €50–500).

## Value segments (v4)

| Segment | Rule | Feeds | Priority |
|---|---|---|---|
| v4 Excluded – suppression | Label in: bonus abuse, bonus jail, Bonus Exclude*, fraud, multi-accounting, duplicate, under investigation, master exclude, self-excluded, gambling addiction, cooling off, test, streamer | Excluded from every promotional send | Top |
| v4 Non-purchaser | `deposit_count` = 0 | First-deposit campaigns | 3 |
| v4 Dormant – Top 1% | Dormant, lifetime net ≥ €2,829 | Lapsed 90+ valuable: 50% up to €50 (Hub plan, Tue) | 7 |
| v4 Dormant – Top 5% | Dormant, lifetime net €897–2,829 | Lapsed 90+ valuable | 7 |
| v4 Dormant – Top 10% | Dormant, lifetime net €434–897 | Lapsed 90+ valuable | 7 |
| v4 Dormant – Top 25% | Dormant, lifetime net €135–434 | Lapsed 90+ valuable if "valuable" includes it (to confirm) | 7 |
| v4 Dormant – Rest | Dormant, lifetime net > €0 and < €135 | Not in win-back by default | 7 |
| v4 Dormant – No net value | Dormant, lifetime net ≤ €0 | Not targeted | — |
| v4 Potential VIP – review | 30-day net ≥ €500, 90-day net < €1k | Monday VIP review list | 4 |
| v4 Bronze | 90-day net €1k–5k | VIP programme | 4 |
| v4 Silver | 90-day net €5k–10k | VIP programme | 4 |
| v4 Gold | 90-day net €10k–20k | VIP programme | 4 |
| v4 Platinum | 90-day net ≥ €20k | VIP programme | 4 |
| v4 VIP tiers (all) | Union of Potential VIP to Platinum | Tuesday VIP deposit, VIP Newsletter, Christmas VIP emails | 4 |
| v4 Early life – VIP watch | First deposit < 30 days ago, and run-rate ≥ €1k or first-deposit-day deposits ≥ €250 with net > 0 | VIP team list, AM introduction, no automated promo | 2 |
| v4 Early life – first week | First deposit in the last 7 days, consent, not VIP watch | "Your first week" email | 2 |
| v4 Medium + HOT – NVIP | 90-day net €50–500, active in the last 30 days, not VIP, not early life | Tuesday deposit boost, weekend email v1 | 4 |
| v4 Very Low + Low – NVIP | 90-day net ≤ €50, active in the last 30 days, not VIP, not early life | Weekend email v2 | 5 |

\* Bonus Exclude: v4 excludes it, which also removes some real depositors from the VIP view. Same rule
in CRM is an open question for VBtech.

**Percentiles.** HOT (top 10% of Medium, floor €361 on 24 Nov) and the dormant bands are percentile
rules. If RapidPace filters cannot rank, use the fixed floors above and refresh them from Metabase
question 615 on the first Monday of each month.

**Run-rate** = net so far ÷ max(days since first deposit, 7) × 90. Either a calculated field in
RapidPace or a flag sent from Metabase; check what the segment builder supports when building.

## Lifecycle segments

| Segment | Rule | Feeds | Priority |
|---|---|---|---|
| New Registrations – Onboarding | `registered` in the last 24 hours | Flow 1 entry | 1 |
| RND – Day 1 / Day 3 / Day 7 | Registered 1 / 3 / 7 days ago, `deposit_count` = 0 | No-deposit emails | 1 |
| First deposit help – Finland (CV only) | `deposit_count` = 0, country FI, daily | Pay N Play help | 1 |
| First deposit help – Canada (AB only) | `deposit_count` = 0, country CA, daily | Interac help | 1 |
| Registered Finland, not deposited (CV only) | As above, country FI | Flow 1b | 1 |
| 1st Deposit made – Hour After | `deposit` with `is_first_deposit` | Bonus mechanics email | 2 |
| First Time Depositors, No 2nd Deposit | `deposit_count` = 1 for 3+ days | Second deposit nudge | 3 |
| Bonus window closing | First deposit 23 days ago, `bonus_balance` > 0 | Day 23 expiry nudge. Anchored on the deposit because the feed carries no bonus grant date; the grant is never earlier, so the email is never late | 3 |
| Deposited, No Play | Deposited, no bet in 48 hours | Support flag | — |
| VIP – active | VIP label, bet in the last 7 days | Weekly plan VIP | 4 |
| Active players | Bet in the last 7 days | Weekly plan standard | 5 |
| Lapsed 14–30 days | Last deposit or wager 14–30 days ago, 1+ deposit, not VIP | 10 free spins (Hub plan, Tue) | 6 |
| Lapsed 30–60 days – Medium + HOT | Last deposit or wager 30–60 days ago, v4 Medium or HOT, not VIP | 40% up to €50 (Hub plan, Tue) | 6 |
| Lapsed 60–90 days – Medium + HOT | Last deposit or wager 60–90 days ago, v4 Medium or HOT, not VIP | 30% up to €30 (Hub plan, Tue) | 6 |
| Inactive VIP | VIP label or net €1,500+, no session 30+ days (Ops December audience; v4 Bronze is €1,000, open) | VIP reactivation | 5 |
| Reactivation – not claimed | Got the offer, no deposit with the code | Wednesday reminder | 6 |
| Reactivated | Churned, returned in the last 7 days | Measurement | — |

## Fields the event feed must carry (for Olek)

| Needed for | Field |
|---|---|
| Net deposits, every value tier | `deposit` and `withdrawal` events with amount, currency, EUR value, status (succeeded only), wallet type fiat/crypto |
| Active / dormant | `wager` (or daily wager aggregate) with date; deposit date |
| Early life, first-day rule | first deposit timestamp; deposits summed on the first-deposit day |
| Day 23 bonus window | `bonus_balance` on the profile (already arriving). A bonus grant date would make it exact, but is not required |
| Excluded | back-office labels as attributes (list above) |
| VIP review, VIP – active | labels Bronze VIP, Silver VIP, Gold VIP, Platinum VIP; `AM – <name>` |
| Lapsed and dormant | last login / session date |
| All promo sends | per-channel marketing consent |

## Sportsbook settlement values (confirmed by Olek, 17 Dec)

VBtech's logs carry four `bet` values on settlements. They map to the RapidPace Sportsbook event like this:

| VBtech `bet` | Sent to RapidPace as | Notes |
|---|---|---|
| `lost` | Settlement, `settlement_type` Lost, amount 0 | 4,199 on CasinoVibes, 227 on Arcanebet in the logs |
| `won` | Settlement, `settlement_type` Won | 1,286 on CasinoVibes, 140 on Arcanebet. Half-won and half-lost are not distinguished by VBtech, so they arrive as `won`. The amount on the event is the real payout |
| `cashout` | Settlement with `is_cashout` true | Amount is what the player was paid out. 133 on CasinoVibes, 6 on Arcanebet |
| `refund` | Settlement, `settlement_type` Refunded | 18 on CasinoVibes, 4 on Arcanebet |

There is no `void` value. Segments and results use the amount on the event, not stake times odds, so half-won and cash-out payouts stay correct.

## Count

36 segment definitions as listed here (RND split into three days, the four VIP tiers built
separately as well as together). That is about 69 segments across CasinoVibes and Arcanebet, counting the
three single-brand ones once; the journeys page groups the VIP tiers and shows about 59. Check member counts against
Metabase question 615 (CV snapshot 24 Nov: VIP 311, Non-VIP 2,698, Early life 240, Dormant 5,257,
Non-purchasers 37,894, Excluded 1,347) before the first send.
