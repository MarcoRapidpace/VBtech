# Banner art — from the VBtech Figma file

Exported 4 December 2026 from the Figma promo-banner library, `-announce` frames only
(CasinoVibes page: 10, ArcaneBet page: 9).

| Path | What |
|---|---|
| `assets/banners-full/` | Full 2x frames (1080×578), untouched. **Each still carries "Lorem ipsum" and a placeholder button**, so do not send these as they are |
| `img/banners/` | Art-only crops (240×289 JPG), placeholder text removed. Emails load these by absolute URL |

| `img/banners-wide/` | Full-width 1200×600 banners built here as a stand-in: brand panel, Figma art on the right, real text and a button as a flat image. Placeholder copy (promo name + "Details on the promotions page") until the calendar and the designers' own versions arrive |

Naming: `<brand>-<promo>` — `cv-` CasinoVibes, `ab-` Arcanebet. Same promo slugs on both brands
(vibe-of-the-week / game-of-the-week, maxxi-lab-tournament, holy-halloween, origami-banner-set,
gotw-doctor-dust, gotw-deadline-max-chaos, gotw-mental-2, penguin-king-jackpot-frenzy,
new-drops-and-wins; plus `cv-luckyvibes-rolex`).

## Where they are used

A banner slot (art left, live text and button right, stacks on mobile) is in:

- `cv-second-deposit-nudge.html` — Game of the Week
- `cv-fi-welcome-day0.html` — LuckyVibes
- `ab-first-deposit-confirmed.html` — Game of the Week

The slot is marked `BANNER SLOT` in the HTML. To change a week, swap the image file name, the
title, the line of copy and the link. The copy is deliberately generic until the promo calendar
arrives; which banner runs when is the open question.

Not exported: the `-list` and `-promo+casino` sizes.
