# VBtech CRM — CasinoVibes & Arcanebet

Onboarding flows, email template library and launch plan for the VBtech (Viabella Limited)
CRM migration to RapidPace.

**Draft, pre-migration.** Built against the live pre-migration sites in December 2026. Offers,
codes and terms are taken from the current promotion pages and need rechecking once the
migrated platform and the brand designs land.

## Pages

| Page | What it is |
|---|---|
| [`index.html`](index.html) | CasinoVibes — player journey map and template library |
| [`arcanebet.html`](arcanebet.html) | Arcanebet — player journey map and template library |
| [`launch-plan.html`](launch-plan.html) | Launch plan: sequencing, integration requirements, event phasing, open decisions, measurement |
| [`journeys.html`](journeys.html) | Journeys and launch plan, per brand: journey maps, weekly calendar, template library, player segments, sending rules, measurement, open questions |
| [`TEMPLATE-MAP.md`](TEMPLATE-MAP.md) | Template number ↔ file map, for pasting into RapidPace |
| [`BANNERS.md`](BANNERS.md) | Banner art exported from Figma, naming, and which templates carry a banner slot |
| [`BRAND-NOTES.md`](BRAND-NOTES.md) | Palettes, fonts and voice rules from the stylebooks, what does not match the live sites, what is missing, and what the Figma file contains |

## The two findings that shaped the flows

**1. The welcome offer is gated behind a code.** On both brands the bonus only attaches if the
player enters a code on the deposit page *before* paying — `GREATVIBES` on CasinoVibes,
`WinBlitz` on Arcanebet. Deposit without it and nothing is credited, and it cannot be added
afterwards. This is likely the largest leak between registration and a funded, bonused
account, and it needs **no bonus-crediting integration to fix** — just a well-built Day 0
email. Which also means the launch flows do not depend on the Credit Bonus webhook that is
still open on the platform side.

**2. CasinoVibes' main market has no welcome bonus.** The live terms exclude Finnish players
from the welcome offer, while Finland and Northern Europe are the brand's stated target
market. So there are two registration tracks, not one. The Finland track is built on the
7-Day Vibes Rewards, the 15% weekend cashback, Play Together and LuckyVibes instead.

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
