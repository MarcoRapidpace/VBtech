# SendGrid programmes RapidPace takes over

Read from the SendGrid account (marco@vbtech.ai) on 10 December 2026: Marketing → Single Sends
(sends from 28 Nov to 11 Dec) and Email API → Dynamic Templates. Nothing in SendGrid was edited or saved.
Offer values below are the December cycle and change every week.

## Recurring programmes

| Programme | Brand | Day, time | Audience (Hub) | Example send | Offer in that send |
|---|---|---|---|---|---|
| Weekly Plan, NVIP | CV | Mon | Active non-VIP with consent (3,690 on 7 Dec) | 07.12 Weekly Plan NVIP CV | none, lists 7 promos + Refer a Friend |
| Weekly Plan, VIP | CV | Mon | VIP (189) | 07.12 Weekly Plan VIP CV | VIP Manager block |
| Weekly deposit boost, high/mid | CV, AB | Tue | High/mid value NVIP | 08.12 High-Mid Value Weekly DECBOOST200 | 100% up to €200 + 50 FS Big Bass Bonanza (€0.20), min €20, 10x in 5 days, ends Fri 23:59 CET |
| VIP weekly deposit | CV, AB | Tue | VIP tiers, Potential VIP to Platinum | 08.12 VIP Weekly VIPDEC500 | 50% up to €500, min €50, 10x in 5 days, ends Fri 23:59 CET |
| New Games Newsletter, NVIP | CV Thu, AB Wed | 18:00 | All players seen in last 12 months, no VIP | 10.12 / 09.12 New Games Newsletter NVIP | none, 4 new games |
| VIP Newsletter + free bonus | CV Thu, AB Wed | 18:00 | VIP, list and bonus from VIP Manager | 10.12 New Games Newsletter VIP CV | "free bonus on us", value from VIP Manager |
| This weekend (tournament) | CV, AB | Fri 16:30 CET (AB: Canada 17:00 Toronto, NZ 21:00 Auckland) | non-VIP active 30 days, two versions: Medium + HOT / Very Low + Low | 11.12 Hacksaw Weekend Tournament NVIP | Hacksaw: €1,000 bonus money, top 10, €300/€200/€150, 1 point per €1, Fri 12:00 to Sun 23:59 CET, 10 games |
| Weekend cashback reminder | CV, AB | Fri | — | 04.12 Weekend Cashback (Booster) Reminder | 15% up to €500, 1x, opt in; min deposit CV €50, AB €40; credited Monday |
| Reactivation + reminder | CV, AB | Mon + Wed | Lapsed / VIP lapsed | 07.12 Reactivation DECFUN | 100% up to €200, min €20, 35x in 5 days, ends Thu |
| Play Together newsletter | CV | Sat | — | 05.12 Play Together Newsletter CV | streams schedule, join from €5 |
| Your first week (new depositors) | CV Wed 16:30, AB Wed market slots | weekly | v4 Early life, first deposit last 7 days, consent | not sent yet (from 16 Dec) | — |
| First-deposit help | CV Finland (Pay N Play), AB Canada (Interac) | daily trigger | — | not sent yet (from 15 Dec) | — |
| Conversion boost (registered, no deposit) | CV | Tue 1 Dec | — | 01.12 Weekly Conversion Boost FIRSTDEC CV | 100% deposit insurance up to €50 + 50 FS Big Bass Bonanza, min €10 |

## One-offs and service sends seen

Independence Day SUOMI109 (CV, 6 Dec), Crypto Wednesday CRYPTODEC100 (CV), Skrill/Neteller unavailable notice
(CV, EN + FI), External acquisition sends (Sweden CRYPTOSTART, 5 Super Spins no deposit, Deposit 10 get 20),
Monday Featured Spins eligible / Monday Gift VIP credited (CV), Vibe of the Week winners (CV).

## Facts used in the RapidPace templates

- Deposit deep link: CV `https://www.casinovibes.com/en/casino?deposit=true&bonus=CODE`,
  AB `https://www.arcanebet.com/en/casino?deposit=true&bonus=CODE`.
- Senders: CV `support@promo.casinovibes.com` (VIP `vip@support.casinovibes.com`), AB `info@info.arcanebet.com`.
- From name on the CasinoVibes sends reads `CasinoVibes`, capitalised. Arcanebet should follow with `Arcanebet`.
- **Four address slots, and three of them differ by brand.** Settled with Marco on 18 Dec after checking two
  live SendGrid sends (CV VIP `56ec567f`, AB non-promo `d0e9441b`):
  | slot | CasinoVibes | Arcanebet |
  |---|---|---|
  | From, on the sender ID | `support@promo.casinovibes.com` (VIP `vip@support.casinovibes.com`) | `info@info.arcanebet.com` |
  | "add to your contacts" line in the footer | same as From | same as From |
  | "Send an email" link in the body | `support@casinovibes.com` | `contact@arcanebet.com` |
  | Reply-to | `cs@vbtech.ai` | `cs@vbtech.ai` |
  The `promo.` and `info.` subdomains exist so bulk mail does not burn the main domain. **They are sending
  identities, not inboxes**: never put one behind a mailto. The two in the third row are what both live site
  footers publish as support, so a player writing to one reaches a person and sees the brand that mailed them.
  Reply-to is the only slot a single VBtech address belongs in, because the player never sees it. It is set per
  campaign in RapidPace at Step 1, in Reply to Email and Reply to Name, so it has to be filled in on every send
  rather than inherited.
- The SendGrid footers carry a whitelist line, "Add <From address> to your contacts so our offers reach your
  inbox". None of our 68 templates has one. Worth adding on a new sending domain, waiting on Amir.
- Merge fields in SendGrid: `{{ insert username 'default=there' }}`, `{{first_name}}`. Platform templates:
  `{{username}}`, `{{bonusName}}`, `{{bonusAmount}}`, `{{bonusCurrencyCode}}`.
- Loyalty Club update (in the Dec boosts): coins up to 5x faster, 3x wagering on coin bonuses (was 5x).
- Max bet with bonus funds €5 (50 SEK / 50 NOK / 7 CAD / 8 NZD / 5 USD).
- Subject A/B on DECBOOST200 CV: "🎁 Your weekly boost: 100% up to €200 + 50 free spins" beat
  "Double your deposit + 50 free spins, just 10x wagering" on opens; B had the better click-to-open.

## Dynamic templates (platform)

Email Verification (CV), Bonus Added (CV), NDP Mail 1 Finland (15% rakeback, FI), NDP Mail 2 Finland
(€2,500 Championship, FI), NDP Mail 3 Finland (empty), older NDP and Inactive mailers by market (2024–25),
KYC 0–5, Loyalty 1.

## Promotions in the CRM Hub (pasted 10 December 2026)

Live: Arcanebet Arena (every 14 days), Arcanebet VIP Tournament (every 21 days), CasinoVibes Championship (every 14 days),
Game of the Week (Money Train 5 AB, Le Gift Grabber CV, 7–13 Dec), Christmas Draw – Jingle Vibes (CV, 2–24 Dec),
Saturday Reload (CV, SATRELOAD / SATRELOADVIP), Christmas lobby category (both, December), Holiday Prize Express Slots and
Live Casino (both, 25 Nov – 13 Jan), Pragmatic Drops & Wins (both), Arcanebet Jackpot Frenzy, VIP Newsletter free bonus
(10/20 EUR, AB also CAD/NZD), Weekend Cashback (new wager-based, both), 7-Day Vibes Rewards (CV, 7DAYVIBES0412),
LuckyVibes (CV), Monday Featured Spins (CV), Thursday Spin Drop (CV, BigBass1000).

Upcoming Game of the Week: 14–20 Dec Book of Merry Respins (AB), Bill & Coin 2 (CV); 21–27 Dec Christmas Big Bass Bonanza
(AB), 5 Frozen Charms Megaways (CV); 28 Dec – 3 Jan The Blizzard Line Hold & Hit 3x3 (both).

Not yet confirmed (not in the competition engine; emails feature them only once live): Weekend Tournament 2 Hacksaw
(11–13 Dec), 3 Penguin King (18–20 Dec), 4 Pragmatic Play (25–27 Dec), both brands.

Check against the live site: the Hub lists Monday Featured Spins with code AngelvsSinner, but the live page on 10 Dec says
Sugar Supreme Powernudge with code SugarSupremeSpins (€25 deposit, 25 spins at €0.20, 1x in 24h). Templates follow the site.
