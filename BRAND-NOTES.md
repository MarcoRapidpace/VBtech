# Brand notes — CasinoVibes & Arcanebet

What the emails and hubs are built on, taken from the brand pack (CasinoVibes Stylebook v0.2,
Arcanebet Stylebook v0.1) and the Figma file, 3 December 2026.

The stylebook PDFs themselves are **not** in this repo: they are draft client documents (28 MB)
and the repo is public. The logos are stored in `assets/brand/`.

## What is stored where

| Path | What |
|---|---|
| `assets/brand/` | Originals, untouched, from the brand pack: horizontal and stacked logos for both brands, plus the CasinoVibes SVG |
| `img/` | Email-sized logos, trimmed of padding. The email templates load these by absolute URL, so they keep working once the HTML is pasted into the CRM |

`casinovibes-logo-1200x630.svg` is a social-share image (1200×630), not a clean logo file. If a
proper vector logo exists, ask for it.

## CasinoVibes

Positioning: welcoming, playful, lifestyle-led. "Hanging out with friends, not high-stakes
intensity." Tagline: *Great games in great company.*

| | |
|---|---|
| Palette | Blue `#242540` · Arsenic `#38404C` · Light Gray `#7A889D` · **Orange `#FF4F00`** · Azure White `#DDE0F4` · Ghost White `#F5F7FB` · White |
| Type | Baloo 2 Bold for headings and buttons · Poppins Regular for body and captions |
| Email theme | **Light.** The logo is navy and orange, so it only works on a light surface |

Voice rules that affect copy:

- **Avoid industry jargon and monetary terms like "wagering requirements" and "RTP".** Terms
  footers still use the formal wording, because they have to. Headlines and body copy use plain
  words ("play it through 35 times").
- Warm, wink-and-smile humour; never pressure. Emphasise the player's freedom to choose.
- Emojis and chat bubbles are part of the visual language.
- Brand orange should not be overused.

## Arcanebet

Positioning: bold, competitive, reward-driven; casino and sportsbook in one account.
Tagline (proposed, to confirm): *Play bold. Get rewarded. Win or lose.*

| | |
|---|---|
| Palette | Night `#03242A` · Abyss `#042B32` · Deep Teal `#07424C` · Lagoon `#095965` · **Gold `#FFB960`** (CTAs, rewards) · Aqua `#1CE2DB` (icons, active, glow) · Mist `#8FB0B7` (secondary text) · White (headings) |
| Type | Rubik Bold/ExtraBold for headings, buttons, labels · Rubik Regular for body |
| Email theme | **Dark teal.** Logo is white "arcane" + gold "bet", never recoloured |

Voice rules that affect copy:

- Short sentences, strong verbs ("Level up", "Get rewards").
- Say exactly what the player gets and when: "15% cashback every Monday".
- **Never hide the catch.** Explain terms like wagering in plain words when they matter.
- Gold is reserved for the reward or the winning position.

## What the stylebooks say that does not match what I built from the live sites

Worth settling before anything goes into the CRM.

1. **Welcome offers.** The stylebooks show sample offers that differ from the live terms:
   CasinoVibes "100% up to $200 + 50 free spins, code CASINO" against live 150% up to $150,
   code GREATVIBES; Arcanebet "100% up to C$300 + 100 free spins, code ARCANE" against live
   100% up to $200 + 50 spins, code WinBlitz. They are probably illustrative, but confirm which
   is current. The emails use the live site.
2. **Arcanebet cashback is paid on Monday.** The stylebook says "15% cashback every Monday" (a
   weekend booster paid the next Monday). The live terms say weekend cashback. Confirm the
   payout day before any email states it.
3. **Arcanebet is a v0.1 draft.** Its own footer says the colour values were sampled from the
   live product and are to be confirmed against the design source files, and the font should be
   confirmed with the dev team. Treat the teal palette as provisional.
4. **Both brands sit "in the EZY Gaming portfolio".** Both live sites (read 10 December) show the same footer: TH Gambling N.V. (146982), 6 Telamonstraat, Willemstad, Curaçao, licence OGL/2024/1468/1024 from the Government of Curaçao; the EZY Gaming name does not appear. Support is support@casinovibes.com and contact@arcanebet.com. Check whether that name belongs in email
   footers or legal text, and what the licensed entity and address lines should say.

## What is missing from the pack

- **The Arcanebet mascot.** The stylebook says it hosts every promotion and is a fixed 3D asset
  that is never redrawn. The emails are text-led at the moment, so they do not show him. If he
  should appear in the welcome emails, the asset has to come from the brand team.
- **Email hero art.** Both stylebooks describe imagery (CasinoVibes: realistic people with orange
  touches; Arcanebet: the mascot with floating chips and trophies). None is in the pack, so the
  templates carry none.
- **Anything in Finnish, or Quebec French.**

## Figma file (VBtech)

The file is a **promo banner library**, not email designs. It has one page per brand, and every
frame is a banner for one promotion, in up to three sizes named `-list`, `-promo+casino` and
`-announce`. Opened without signing in, it is view-only, so nothing could be exported.

Promotions laid out for CasinoVibes, and the same set mostly appears on Arcanebet:

- Yggdrasil dice
- Pragmatic Play Holiday Prize Express (slots and live casino)
- €1m Winter Drops (Evolution network promo)
- Games of the Week: Raptor 2 DoubleMax, Deadline: Max Chaos, Mental 2
- Sugar MegaRush
- GTA 4 Nolimit City tournament
- Fruit Party
- Weekend Races
- Wicked Wins tournament
- New Drops and Wins
- Penguin King Jackpot Frenzy
- Origami banner set
- **LuckyVibes (Rolex)**: the CasinoVibes draw

Two things follow. These are a ready-made seed for the promo calendar (which dates they run is
still the open ask), and they correct an assumption in the Arcanebet note: Arcanebet is not
bare, since the provider tournaments run on both brands. What it lacks is its own weekly rhythm.

To use the banners in emails, someone needs to share the file with edit or dev access, or
export the frames.

## Language variations: which version is the base

The variation in RapidPace keys off the **profile** attribute `urm_site_language`, not off any column in
an uploaded send list. The stored values are lowercase ISO codes, and the account currently holds ten of
them: `bg`, `cs`, `el`, `en`, `es`, `fi`, `fr`, `it`, `it-IT`, `nb`. Bogdan's export has a separate
`Language` column in capitals (`FI` / `EN`); that column is his query's own formatting and has nothing to
do with the matching, so the two are independent and the capitals are not a mismatch.

The base template is the fallback. Every recipient whose `urm_site_language` is not an exact match for a
variation gets the base. On 18 December the CasinoVibes list ran 1,416 FI against 318 EN, which is a strong
argument for writing the Finnish version first. It is **not** an argument for making Finnish the base: the
318 are spread across Sweden, Norway, New Zealand, Canada, Cyprus, Ireland and Mexico, and with ten
language codes in the account, anyone who is `nb` or `sv` or carries no value at all would fall through to
Finnish.

So: **author Finnish first, keep English as the base.** The build order changes, the fallback does not.
Making Finnish the base is only safe if every non-Finnish recipient is guaranteed to carry `en` explicitly,
which is not true today.
