# Banner art — from the VBtech Figma file

Exported 4 December 2026 from the Figma promo-banner library, `-announce` frames only
(CasinoVibes page: 10, ArcaneBet page: 9).

| Path | What |
|---|---|
| `assets/banners-full/` | Full 2x frames (1080×578), untouched. **Each still carries "Lorem ipsum" and a placeholder button**, so do not send these as they are |
| `img/banners/` | Art-only crops (240×289 JPG), placeholder text removed. Emails load these by absolute URL |

| `img/banners-wide/` | Full-width email banners, 1200 x 244, built from the Figma `promo+casino` frames: brand panel on the left with the promo name and a button, Figma art on the right. Rebuilt on 9 December from the new export. The text is the promo name only, so no terms are stated in the image. See "Banner status" below |

Naming: `<brand>-<promo>` — `cv-` CasinoVibes, `ab-` Arcanebet. Same promo slugs on both brands
(vibe-of-the-week / game-of-the-week, maxxi-lab-tournament, holy-halloween, origami-banner-set,
gotw-doctor-dust, gotw-deadline-max-chaos, gotw-mental-2, penguin-king-jackpot-frenzy,
new-drops-and-wins; plus `cv-luckyvibes-rolex`).

## Where they are used

Every marketing email has a full-width hero banner directly under the logo, marked `HERO BANNER` in the
HTML. The two withdrawal service emails have none. To change a week, swap the image file name and the link.
The text is part of each image, so new copy means regenerating it. Which banner runs when is the open
question until the promo calendar arrives.

| Banner | CasinoVibes emails | Arcanebet emails |
|---|---|---|
| Drops & Wins | no-deposit day 3, day 7; first-deposit-confirmed; second-deposit-nudge; lapsed and VIP reactivation and reminders | no-deposit day 3; first-deposit-confirmed; second-deposit-nudge |
| Jackpot Frenzy | welcome day 0; no-deposit day 1; weekly plans (non-VIP, VIP) | welcome day 0; no-deposit day 1 |
| LuckyVibes Daily Draws | Finland welcome and no-deposit day 3; quiet-3-days | n/a |
| YGG-mas Dice | n/a | lapsed and VIP reactivation and reminders; quiet-3-days |
| Holiday Prize Express: Slots | n/a | no-deposit day 7 |

## Banner status (promotions pages checked 9 December 2026)

| Brand | Live on the site, banner built | Not on the site yet, banner built |
|---|---|---|
| CasinoVibes | Drops & Wins, Jackpot Frenzy, LuckyVibes | YGG-mas Dice, Holiday Prize Express (Live Casino, Slots), EUR 1M Winter Drops, GotW Raptor 2 DoubleMax, GotW Mad Ducks, Sugar MegaRush, Fruit Party, Weekend Races, Nolimit City Tournament, Wicked Wins Tournament |
| Arcanebet | Drops & Wins, Jackpot Frenzy, YGG-mas Dice, Holiday Prize Express (Live Casino, Slots) | GotW Raptor 2 DoubleMax, GotW Mad Ducks, Sugar MegaRush, Fruit Party, Weekend Races |

Live but with no banner art yet. CasinoVibes: Christmas Draw, Saturday Reload, Thursday Spin Drop, Monday
Featured Spins, 7-Day Vibes Rewards, Game of the Week (Le Gift Grabber), Championship, Weekend Cashback.
Arcanebet: Arena, Game of the Week (Money Train 5), Weekend Cashback Booster, Loyalty System.

Verified wording on Arcanebet (9 Dec): YGG-mas Dice, "win your share of EUR 100,000 in cash prizes"; Holiday
Prize Express Slots, "over EUR 5,000,000 in prizes"; Live Casino, "over EUR 2,000,000 in prizes". The same
promos are not on the CasinoVibes page yet, so their terms there are unconfirmed. Do not copy the Arcanebet
figures across.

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
