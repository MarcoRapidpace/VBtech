# RapidPace template ↔ GitHub file map

Reference for pasting HTML into RapidPace. Always quote the template number when handing
over a file, not just the GitHub filename.

Nothing here is in the CRM yet — the migration has not happened yet, so the
**External ID** column is empty by design. Fill it in as each template is created in the
platform, the same way the BetterWin map works.

Drafted 3 December 2026 against the live pre-migration sites.

---

## CasinoVibes — welcome-eligible markets

Welcome offer: **150% up to $150 + 50 free spins on Zeus vs Typhon**, code `GREATVIBES`,
$10 minimum, 35× in 30 days, max bet $5 per spin / $0.50 per line, no crypto.

**EUR wallets** get the same offer under code `GOODVIBES`: up to €150, €10 minimum, €5 / €0.50 max bet
(live page `welcome-bonus-eur`, checked 14 Dec 2026). Templates 1–5 have an `-eur.html` version each
(`cv-welcome-day0-eur.html` and so on): paste it as the EUR variation of the same RapidPace template,
split on wallet currency.

| # | RapidPace template | External ID | GitHub (EN) | Needs |
|---|---|---|---|---|
| 1 | Welcome — One Code / 150% (Day 0) | — | `cv-welcome-day0.html` | |
| 2 | Registered, No Deposit — Day 1 | — | `cv-no-deposit-day1.html` | |
| 3 | How to Deposit — Day 3 | — | `cv-no-deposit-day3.html` | |
| 4 | Last Reminder — Day 7 | — | `cv-no-deposit-day7.html` | |
| 5 | Bonus Mechanics — 1h after deposit #1 | — | `cv-first-deposit-confirmed.html` | |
| 6 | Promo Calendar Hand-off — Day 3 | — | `cv-second-deposit-nudge.html` | |
| 7 | First Withdrawal — review + timing | — | see #17, `cv-first-withdrawal.html` | manual-withdrawal SLA |
| 8 | Quiet 3 Days | — | see #18, `cv-quiet-3-days.html` | login event |
| 9 | Weekly Newsletter | — | `cv-new-games.html` (New Games Newsletter, weekly programmes below) | game-tile refresh process |

## CasinoVibes — Finland

**No welcome bonus.** Finnish players are excluded from the welcome offer in the live terms,
and Finland is the brand's main market. This track is built on the mechanics that do apply:
7-Day Vibes Rewards, 15% weekend cashback, Play Together, LuckyVibes.

| # | RapidPace template | External ID | GitHub (EN) | Needs |
|---|---|---|---|---|
| 1b | Welcome — No Code, No Bonus (Day 0) | — | `cv-fi-welcome-day0.html` | |
| 2b | What the 7-Day Rewards Give You — Day 1 | — | *not written* | reward schedule |
| 3b | Funding from a Finnish Bank — Day 3 | — | `cv-fi-no-deposit-day3.html` | |
| 4b | Your First Weekend, 15% Back — Day 7 | — | *not written* | cashback calculation |

> **Conditional.** If a Finland-specific welcome offer is added, this whole track collapses
> back into the main CasinoVibes flow and the copy is wasted. Confirm before writing 2b and 4b.

## Arcanebet

Welcome offer: **100% up to $200 + 50 free spins on Big Bass Bonanza – Keeping it Reel**,
code `WinBlitz`, $10 minimum, 35× in 30 days, **free spins must be played before the bonus
funds**, no crypto.

| # | RapidPace template | External ID | GitHub (EN) | Needs |
|---|---|---|---|---|
| 1 | Welcome — One Code / 100% (Day 0) | — | `ab-welcome-day0.html` | |
| 2 | Registered, No Deposit — Day 1 | — | `ab-no-deposit-day1.html` | |
| 3 | How to Deposit — Day 3 | — | `ab-no-deposit-day3.html` | |
| 4 | Last Reminder — Day 7 | — | `ab-no-deposit-day7.html` | |
| 5 | Bonus Mechanics — 1h after deposit #1 | — | `ab-first-deposit-confirmed.html` | |
| 6 | What's Running This Week — Day 3 | — | `ab-second-deposit-nudge.html` | weekly refresh from the promo calendar |

---

## Language versions

Everything written so far is English only. Two language decisions are open and both change
the file count:

- **Finnish** for CasinoVibes — the obvious one, given the market.
- **Quebec French** for Arcanebet — worth confirming early. If it is in scope it roughly
  doubles the Arcanebet template count.

Follow the BetterWin convention when they land: `-es.html` style suffixes
(`cv-welcome-day0-fi.html`, `ab-welcome-day0-fr.html`), with the second language pasted into
the Spanish-style variation inside the same RapidPace template where multi-variation is on.

## Brand assets

Official logos are in place. Email headers load `img/casinovibes-logo.png` and
`img/arcanebet-logo.png` by absolute URL (`https://marcorapidpace.github.io/VBtech/img/...`) so
they still load once the HTML is pasted into the RapidPace builder. Originals are in
`assets/brand/`. Palettes, fonts and voice rules are in `BRAND-NOTES.md`.

CasinoVibes emails are **light** (the logo is navy and orange); Arcanebet emails are **dark
teal** (the logo is white and gold). This follows each stylebook.

## Things to confirm before these go into the CRM

1. Whether a CRM-triggered bonus can be granted by ID as well as by code. If it can, the Day 0
   and Day 1 emails can be written differently; either way works for launch.
2. Whether a Finland welcome offer is coming.
3. Per-channel marketing consent in the historical import — without it the imported base
   cannot be mailed at all.
4. Which transactional messages the platform already sends, so these never duplicate them.
5. ~~Loyalty Club tier thresholds~~: CasinoVibes thresholds now come from Player Value Segmentation v4 (see `SEGMENTS.md`). Arcanebet thresholds still to confirm.

Full detail and the event phasing are on `launch-plan.html`.

## Arcanebet chain: where the facts came from

Written 4 December 2026 from the live Arcanebet site: the FAQ (deposit methods, instant deposits,
fees covered, withdrawal speeds, ID documents), the Bonus Rules (35x, 30 days, 5 EUR / 0.50 EUR bet
cap, 20x winnings cap, one bonus at a time, spins before bonus funds), the promotions page and the
responsible-gaming tools. Check that the CTA links (`/deposit`) are replaced with the real cashier
deep link in the CRM. Payment methods vary by country, so the Day 3 table should be checked against
the markets VBtech actually sends to.

## CasinoVibes: checked against the live site, 4 December 2026

Welcome offer page, Bonus Rules, FAQ and footer read directly. Confirmed as written in the emails:
GREATVIBES, 150% up to $150, 50 spins on Zeus vs Typhon (bet value $0.20), $10 minimum, 35x within
30 days, $5 / $0.50 bet cap, new players only, Finland and crypto excluded.

Changed after the check:
- **Wagering** also covers the free-spin winnings, not just the bonus amount. Terms and the
  after-deposit email now say so.
- **Terms footer** now also states that free spins must be played before the bonus completes, the 20x
  cap on bonus winnings, and that only one bonus can be active at a time.
- **Day 3 (3 and 3b)** no longer name Zimpler. The public FAQ lists Card, Rapid Transfer, Skrill,
  Neteller, MuchBetter, MiFinity, Interac and crypto; Zimpler is not listed. Template 3 is rebuilt
  from that list with deposit and payout times. Template 3b says "pay by bank" and carries a comment
  to confirm the Finnish method with VBtech.
- **Footer** names the operator and licence (TH Gambling N.V., Government of Curaçao OGL/2024/1468/1024)
  and links to the real responsible-gaming page.

The site is offered in English, French, Finnish, Spanish and Norwegian. Arcanebet: English, French,
German and Spanish. Useful for the open language question.

---

## Added 7 December 2026: reactivation, VIP, weekly plan, withdrawal

Built after Marco was added to the CasinoVibes CRM VIP channel. Offer values come from Ops
(Bogdan, 7 Dec) and are **December campaign values**: change code, percentage, cap, minimum,
wagering and end date each cycle. Every file has a comment at the top listing the values used.

| # | RapidPace template | External ID | GitHub | Brand | Needs |
|---|---|---|---|---|---|
| 10 | Lapsed Reactivation: offer (DECFUN) | — | `cv-lapsed-reactivation.html`, `ab-lapsed-reactivation.html` | CV, AB | Finland eligibility |
| 11 | Lapsed Reactivation: Wednesday reminder | — | `cv-lapsed-reminder.html`, `ab-lapsed-reminder.html` | CV, AB | "not claimed" segment |
| 12 | VIP Reactivation: offer (VIPDECFUN) | — | `cv-vip-reactivation.html`, `ab-vip-reactivation.html` | CV, AB | VIP label, max bet |
| 13 | VIP Reactivation: Wednesday reminder | — | `cv-vip-reminder.html`, `ab-vip-reminder.html` | CV, AB | "not claimed" segment |
| 14 | Weekly Plan, standard | — | `cv-weekly-plan-nvip.html` | CV | Weekly refresh from Ops |
| 15 | Weekly Plan, VIP edition | — | `cv-weekly-plan-vip.html` | CV | **VIP offer block is empty**: fill in before sending |
| 16 | Withdrawal Approved (service) | — | `cv-withdrawal-approved.html`, `ab-withdrawal-approved.html` | CV, AB | Merge fields `*|AMOUNT|*`, `*|METHOD|*`: confirm names with MJ |

Checked against the live CasinoVibes site on 7 December: Le Gift Grabber (7 to 13 Dec, top 50, 1x),
Monday Featured Spins, Thursday Spin Drop, Saturday Reload (SATRELOAD, 50% up to 50, 20x, 7 days),
7-Day Vibes Rewards (EUR 20 a day, up to EUR 20 on Fridays), Loyalty Club (1 point per EUR 45,
100 coins = EUR 1, VIP by invitation).

**Not verifiable on the public site:** the Hacksaw Weekend Tournament (EUR 1,000, Fri 11 to Sun 13 Dec)
is in the Ops plan but not on the promotions page. Arcanebet was re-checked on 7 December by screenshot
only (the extension blocks page text on that domain): welcome offer still 100% up to $200 + 50 spins,
Game of the Week is now Money Train 5, Weekend Cashback Booster (15% every Monday), Drops & Wins,
Jackpot Frenzy, Arena, YGG-mas Dice and Holiday Prize Express are live. The Arcanebet reactivation
copy uses the Ops values; its terms still need Ops to confirm.

**Assumptions to confirm:** Finnish players and reactivation offers; max bet on DECFUN and VIPDECFUN;
the 20x winnings cap (platform default, applied "unless the offer says otherwise"); send time of the weekly plan.

Journeys, triggers, exits and suppression rules for all of these are on `journeys.html`.

## Added 7 December 2026: lifecycle

| # | RapidPace template | External ID | GitHub | Brand | Needs |
|---|---|---|---|---|---|
| 17 | First Withdrawal Requested (+24h) | — | `cv-first-withdrawal.html`, `ab-first-withdrawal.html` | CV, AB | Withdrawal requested event; confirm the manual review SLA |
| 18 | Quiet for Three Days | — | `cv-quiet-3-days.html`, `ab-quiet-3-days.html` | CV, AB | Login event |

Both carry no offer by design. The quiet-days email is the cheap intervention that runs
before any reactivation bonus, and the first-withdrawal email exists to remove support
tickets raised during the overnight gap rather than to sell anything.

Facts used: ID documents (passport, ID card, driving licence or residence document, plus
proof of address dated within 3 months), CasinoVibes verification within two hours of upload
during support hours, payout speeds by method, 7-Day Vibes Rewards, Game of the Week,
Weekend Cashback 15%, Loyalty Club and Loyalty System, Arcanebet Arena. All checked on the
live sites.

Journeys, segments, sending rules and measurement are on `journeys.html`.


---

## Weekly programmes taken over from SendGrid (built 10 December 2026)

Built from the live SendGrid sends (see `SENDGRID-INVENTORY.md`), the CRM Hub plan and the live promotions pages.
Offer values are the week of 8–13 December and are swapped every cycle.

| Programme | When | CasinoVibes | Arcanebet | Before each send |
|---|---|---|---|---|
| Weekly deposit boost (high/mid, NVIP) | Tue | `cv-weekly-boost.html` | `ab-weekly-boost.html` | code, amounts, end date |
| VIP weekly deposit | Tue 11:00 | `cv-vip-weekly-boost.html` | `ab-vip-weekly-boost.html` | code, amounts, end date |
| New Games Newsletter | CV Thu / AB Wed 18:00 | `cv-new-games.html` | `ab-new-games.html` | four game tiles |
| VIP Newsletter + free bonus | CV Thu / AB Wed 18:00 | `cv-new-games-vip.html` | `ab-new-games-vip.html` | tiles, €10/€20 per player, wagering |
| This weekend (tournament) | Fri 16:30 (AB CA 17:00, NZ 21:00) | `cv-weekend.html` | `ab-weekend.html` | tournament only once live in the engine |
| Weekend cashback reminder | Fri | `cv-cashback-reminder.html` | `ab-cashback-reminder.html` | check page terms |
| Your first week | Wed | `cv-first-week.html` | `ab-first-week.html` | none |
| First-deposit help | daily trigger | `cv-first-deposit-help.html` (Pay N Play, FI) | `ab-first-deposit-help.html` (Interac, CA) | confirm cashier steps once |
| Play Together | Sat | `cv-play-together.html` | — | the three streams |
| Conversion boost (FIRSTDEC) | campaign | `cv-conversion-boost.html` | — | confirm code and full terms |

Still to come: Christmas VIP free spins (21 Dec), Christmas & New Year VIP offer (22 Dec), Christmas Draw last-day
reminder (23 Dec). They reuse the VIP and reminder layouts once the VIP Manager sets the offers.

SendGrid platform templates that stay there: Email Verification, Bonus Added (`{{username}}`, `{{bonusName}}`,
`{{bonusAmount}}`, `{{bonusCurrencyCode}}`). Finland NDP Mail 1 and 2 move into the Finland track.
