# Banner art — from the VBtech Figma file

Exported 4 December 2026 from the Figma promo-banner library, `-announce` frames only
(CasinoVibes page: 10, ArcaneBet page: 9).

| Path | What |
|---|---|
| `assets/banners-full/` | Full 2x frames (1080×578), untouched. **Each still carries "Lorem ipsum" and a placeholder button**, so do not send these as they are |
| `img/banners/` | Art-only crops (240×289 JPG), placeholder text removed. Emails load these by absolute URL |

| `img/banners-wide/` | Full-width 1200×600 banners built here as a stand-in: brand panel, Figma art on the right, real text and a button as a flat image. Five carry copy checked against the live promotions pages on 4 Dec 2026: CasinoVibes Drops & Wins, Jackpot Frenzy and LuckyVibes; Arcanebet Drops & Wins and Jackpot Frenzy. All the others are placeholders (promo name + "Details on the promotions page"); several of those Figma promos (Halloween, Maxxi Lab, Doctor Dust etc.) are no longer on either live site, and this week's Game of the Week (Snoop Dogg Dollars on CasinoVibes, Chonky Kong on Arcanebet) has no banner |

Naming: `<brand>-<promo>` — `cv-` CasinoVibes, `ab-` Arcanebet. Same promo slugs on both brands
(vibe-of-the-week / game-of-the-week, maxxi-lab-tournament, holy-halloween, origami-banner-set,
gotw-doctor-dust, gotw-deadline-max-chaos, gotw-mental-2, penguin-king-jackpot-frenzy,
new-drops-and-wins; plus `cv-luckyvibes-rolex`).

## Where they are used

A full-width banner slot is in:

- `cv-second-deposit-nudge.html` — Drops & Wins
- `cv-fi-welcome-day0.html` — LuckyVibes Daily Draws
- `ab-first-deposit-confirmed.html` — Drops & Wins

The slot is marked `BANNER SLOT` in the HTML. To change a week, swap the image file name and the
link. The text is part of each image, so new copy means regenerating it. Which banner runs when is
the open question until the promo calendar arrives.

Not exported: the `-list` and `-promo+casino` sizes.
