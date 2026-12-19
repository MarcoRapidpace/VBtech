# VBtech CRM — CasinoVibes & Arcanebet

Onboarding flows, email template library and launch plan for the VBtech (Viabella Limited)
CRM migration to RapidPace.

**Draft, pre-migration.** Built against the live pre-migration sites in December 2026. Offers,
codes and terms are taken from the current promotion pages and need rechecking once the
migrated platform and the brand designs land.

## Working rule: the Hub comes first

**Nothing changes in the RapidPace CRM until the CRM Hub says so, unless Marco says
otherwise.** (Marco, 18 Dec 2026.)

The Hub is the source of truth for what a send is. A decision taken in Slack, however clear
and whoever took it, is not a brief until it reaches the Hub. So an offer, a game, a bonus
code, an audience or a time changing in Slack is a reason to update the Hub, not a reason to
open the CRM.

This repo and the artifact are the drafting surface and may run ahead of the Hub: that is what
they are for. The CRM is the live system and may not.

Two things follow:

- When Marco does say otherwise, write down what he authorised, so the next run can tell a
  deliberate override from drift.
- The twice-daily sync rebuilds the calendar from the Hub, so anything the Hub does not know
  about is reverted at the next run.

### Calendar overrides

An earlier version of this file said to fix that only by updating the Hub and never to
special-case the sync. Marco overruled that on 19 December, after the sync reverted the same
Sunday offer three times: the calendar has to show what Amir actually decided, and waiting on
a Hub edit meant Amir and Bogdan reading a stale offer and a cost a third of the real one.

So `tools-mkcalendar.py` carries an `OVERRIDES` list, applied after SENDS is built. It is a
holding pen, not a second source of truth, and it is deliberately awkward in three ways:

- every entry records who decided and when,
- the card shows an **Ahead of the Hub** block saying what the Hub still says, so nobody reads
  the calendar as agreeing with a Hub that does not,
- substitutions are scoped to one send, so a genuine 20 free spins elsewhere is untouched.

**Clear an entry the moment the Hub catches up.** If one is still there a week later, the
answer is not a better override, it is to chase the Hub. The CRM rule above is unchanged:
overrides live in the calendar, never in RapidPace.

## Pages

| Page | What it is |
|---|---|
| [`index.html`](index.html) | CasinoVibes — player journey map and template library |
| [`arcanebet.html`](arcanebet.html) | Arcanebet — player journey map and template library |
| [`tools-schemacheck.py`](tools-schemacheck.py) | Checks a VBtech feed export against what the CRM needs. `describe` prints the observed shape, `check` runs the assertions |
| [`INTEGRATION.md`](INTEGRATION.md) | Olek's data feed: the numbered priority list, what is live in production, what the backfill covers, open questions, and the affiliate thread MJ owns |
| [`launch-plan.html`](launch-plan.html) | Launch plan: sequencing, integration requirements, event phasing, open decisions, measurement |
| [`journeys.html`](journeys.html) | Journeys and flows, per brand: journey maps, weekly calendar, template library, player segments, sending rules, measurement, open questions |
| [`TEMPLATE-MAP.md`](TEMPLATE-MAP.md) | Template number ↔ file map, for pasting into RapidPace |
| [`BANNERS.md`](BANNERS.md) | Banner art exported from Figma, naming, and which templates carry a banner slot |
| [`BRAND-NOTES.md`](BRAND-NOTES.md) | Palettes, fonts and voice rules from the stylebooks, what does not match the live sites, what is missing, and what the Figma file contains |

## Two mechanics the flows are built around

**1. The welcome bonus is claimed with a code.** On both brands the bonus attaches when the
player enters a code on the deposit page *before* paying — `GREATVIBES` on CasinoVibes,
`WinBlitz` on Arcanebet. It cannot be added afterwards, so the code carries through every
email until the player has deposited. It also means the launch flows do not depend on the
Credit Bonus webhook that is still open on the platform side.

**2. CasinoVibes runs two registration tracks.** The welcome offer terms exclude Finnish
players, so Finland has its own sequence built on the 7-Day Vibes Rewards, the 15% weekend
cashback, Play Together and LuckyVibes.

## Email templates

Standalone, paste-ready email HTML — table-based, 600px, inline styles, dark-themed per brand,
same idiom as the BetterWin and Casino007 repos. They render on their own (GitHub Pages
included) and can be pasted straight into the RapidPace template builder.

**CasinoVibes, welcome-eligible markets**

- `cv-welcome-day0.html` — One code stands between you and 150%
- `cv-no-deposit-day1.html` — Your code has not been used yet
- `cv-no-deposit-day3.html` — Depositing takes about forty seconds
- `cv-no-deposit-day7.html` — We will stop mentioning the bonus after this
- `cv-first-deposit-confirmed.html` — Three quick things to keep your bonus
- `cv-second-deposit-nudge.html` — Six promo days a week, no code needed

**CasinoVibes, Finland**

- `cv-fi-welcome-day0.html` — No code, no bonus to chase
- `cv-fi-no-deposit-day3.html` — Funding from a Finnish bank

**Arcanebet**

- `ab-welcome-day0.html` — One code. 100% up to $200.
- `ab-no-deposit-day1.html` — WinBlitz is still waiting
- `ab-no-deposit-day3.html` — Deposits are instant. We cover the fees.
- `ab-no-deposit-day7.html` — Last email about the welcome bonus
- `ab-first-deposit-confirmed.html` — Spins first, this is the one that trips people up
- `ab-second-deposit-nudge.html` — What is running this week

Templates marked *planned* in the journey maps are mapped but not yet written, mostly because
they are blocked on something — a reward schedule, a payment-method list, or promotion
inventory. `TEMPLATE-MAP.md` says which.

## Still open

- Can a CRM-triggered bonus bypass the code requirement?
- Is a Finland welcome offer coming, or is the market genuinely bonus-free?
- Finnish for CasinoVibes, and is Quebec French in scope for Arcanebet?
- Per-channel marketing consent in the historical import.
- Arcanebet's own weekly promo rhythm (it has the Monday cashback and the provider promos, but no fixed weekday offers like CasinoVibes).

---

Prepared by RapidPace · December 2026
