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

## Figma exports, 9 December 2026

`assets/figma-exports/` holds the `promo+casino` frames exported from the Figma file on 9 December:
22 for CasinoVibes and 18 for Arcanebet, saved as full-size JPG (3738 x 760, the 2x export, quality 92).
Names are cleaned up (`+` became `-plus-`, euro sign became `eur`); a trailing `-1` or `-v2` is a second
version of the same frame in Figma. These are the source art for the full-width banners. Like the earlier
export they carry no text, only the artwork on the right and a blank panel on the left.

New in this export, not in the 4 December one: YGG-mas Dice, Pragmatic Play's Holiday Prize Express (Live
Casino and Slots), GotW Raptor 2 DoubleMax, Sugar MegaRush, Fruit Party, Weekend Races, Mad Ducks GotW,
and on CasinoVibes the EUR 1m Winter Drops (Evolution), the GTA 4 Nolimit City tournament and the Wicked
Wins tournament. Which of them are live, and when, is still to be checked against the live sites and the
promo calendar.
