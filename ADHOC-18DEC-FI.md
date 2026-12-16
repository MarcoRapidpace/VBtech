# Finnish variations — ad hoc send, Friday 18 Dec 2026

Two files in the repo, both live on GitHub Pages:

- `cv-adhoc-18dec-a-fi.html` → https://marcorapidpace.github.io/VBtech/cv-adhoc-18dec-a-fi.html
- `cv-adhoc-18dec-b-fi.html` → https://marcorapidpace.github.io/VBtech/cv-adhoc-18dec-b-fi.html

They are Finnish-language versions of **CV Adhoc 18 Dec A** (7481) and **CV Adhoc 18 Dec B** (7482),
with every link switched to the `/fi/` locale.

---

## Before you add version A

Finnish players are excluded from the CasinoVibes **welcome offer** in the live terms — that is why
the whole `cv-fi-*` track exists and carries no bonus. Finland-specific codes have been used before
(SUOMI109 on 6 Dec), so a weekend reload for Finland is plausible, but it is not confirmed.

**Ask backoffice whether the 50% / €100 weekend reload applies to Finland before A-FI goes out.**
If it does not, send only B-FI to Finnish players — B carries no offer, so it is safe either way.

---

## What to fill in, per variation

| Field | Version A (FI) | Version B (FI) |
|---|---|---|
| Variation name | `FI` | `FI` |
| Subject | Championship päättyy tiistaina – neljä päivää aikaa | Joulun arvonta: viikko jäljellä |
| Email Client Preview Text | Neljä päivää aikaa nousta tulostaululla, ja 50 %:n talletusbonus jopa 100 €. | 2 500 € ja 100 voittajaa joulupäivänä, ja uusi 7-Day Vibes -viikko alkaa tänään. |
| HTML Content | paste from `cv-adhoc-18dec-a-fi.html` | paste from `cv-adhoc-18dec-b-fi.html` |
| Text Content | see below | see below |

---

## Steps in RapidPace

1. Open **Templates** in the Vibes app, find **CV Adhoc 18 Dec A**.
2. Click the **Variation** button on that row and add a variation named `FI`.
3. In the variation, open the **Settings** tab and fill Subject and Email Client Preview Text
   from the table above.
4. Open the **HTML Content** tab, click the `</>` (code) icon in the left panel, select all the
   existing code and replace it with the full contents of `cv-adhoc-18dec-a-fi.html`.
5. Open the **Text Content** tab and replace it with the plain-text block below.
6. **Save Template**, then confirm **Yes**.
7. Repeat for **CV Adhoc 18 Dec B** with the B files.

Two things the editor does that bite:

- **It decodes HTML entities on save.** `&euro;` becomes `€`, `&amp;` becomes `&`, `&auml;`
  becomes `ä`. That is fine and expected — don't re-encode them afterwards.
- **Do not use `{{ }}` for the bonus code.** RapidPace reads `{{ANYTHING}}` as a merge variable
  and renders it as an empty string. Version A uses the literal `CODE-TBC` instead, in three
  places in the HTML and two in the text. Replace all five with the real code once backoffice
  issues it.

---

## Plain text — version A (FI)

Four days left / Championship. Paste into the Text Content tab.

```
Neljä päivää jäljellä

Championship päättyy tiistaina

Olet vielä siinä vaiheessa, jossa tulostaulu elää. Tässä jotain, jolla nousta.

50 % jopa 100 € · Talletusbonus

Talleta 20 € tai enemmän, niin lisäämme päälle 50 %, enintään 100 €. Käytä koodia CODE-TBC talletuksen yhteydessä. Bonuksen kierrätys on 10× ja aikaa on 5 päivää. Suurin sallittu panos bonuksen ollessa aktiivinen on 5 €. Yksi lunastus per pelaaja, perjantaista sunnuntaihin.

Lunasta 50 %:n bonus (https://www.casinovibes.com/fi/casino?deposit=true&bonus=CODE-TBC)

Mistä pelaat

2 500 €:n palkintopotti · CasinoVibes Championship

Päättyy tiistaina 22.12. Jokainen oikealla rahalla panostettu 1 € mukana olevissa peleissä tuo 1 pisteen, ja tulostaulun kärki jakaa 2 500 €. Ei liittymistä eikä tehtävälistaa: pelkkä oikealla rahalla pelaaminen riittää.

Katso tulostaulu (https://www.casinovibes.com/fi/promotions/casino/casinovibes-championship)

Myös tänä viikonloppuna

50 parasta

Viikon peli: Bill & Coin 2

Päättyy su 20.12. klo 23.59 CET

(https://www.casinovibes.com/fi/promotions/casino/game-of-the-week-bill-and-coin-2)

2 500 €

Joulun arvonta

100 voittajaa joulupäivänä

(https://www.casinovibes.com/fi/promotions/casino/christmas-draw)

Pidä pelaaminen hallinnassa. Aseta päivä-, viikko- tai kuukausikohtainen talletusraja, pidä taukoa tai sulje itsesi pois – kaikki onnistuu profiilisi Pelirajat-osiossa. 18+.

Ehdot. 50 %:n bonus koskee yhtä vähintään 20 €:n talletusta perjantain ja sunnuntain välillä, enintään 100 €:n bonukseen asti. Kierrätys on 10× bonuksen määrä ja se on tehtävä 5 päivän kuluessa, minkä jälkeen kierrättämättömät bonusvarat poistetaan. Suurin panos 5 € bonuksen ollessa aktiivinen. Yksi lunastus per pelaaja. Jokaisella kampanjalla on omat ehtonsa kampanjasivullaan. Yleiset käyttöehdot ja bonussäännöt ovat voimassa.

Saat tämän viestin, koska sinulla on tili CasinoVibesillä.

Peru tilaus ({{urm_unsubscribe_link}}) ·

Pelaa vastuullisesti (https://www.casinovibes.com/fi/responsible-gaming/introduction)

TH Gambling N.V. (146982), 6 Telamonstraat, Willemstad, Curaçao. Licensed by the Government of Curaçao, OGL/2024/1468/1024.

Rahapeliriippuvuus on todellinen riski. Aseta raja ennen kuin pelaat.
```

---

## Plain text — version B (FI)

Christmas draw / 7-Day Vibes. No offer in this one.

```
Viikko jäljellä

Viikko aikaa kerätä lipukkeita

Joulun arvonta sulkeutuu 24. joulukuuta. Jokainen Jingle Vibes -peleissä panostettu 10 € on yksi lipuke arvontaan, ja kolme lipuketta riittää mukaan.

2 500 € · 100 voittajaa · Joulun arvonta

Pelaa mitä tahansa Jingle Vibes -kategorian peliä oikealla rahalla, niin jokainen panostettu 10 € (tai vastaava) tuo yhden arvontalipukkeen. 25. joulukuuta arvomme 100 voittajaa: 1. 400 € · 2. 250 € · 3. 175 €, aina 50 LuckyVibes-lipukkeeseen asti. Liittymistä ei tarvita, ja jo keräämäsi lipukkeet ovat mukana.

Kerää arvontalipukkeesi (https://www.casinovibes.com/fi/promotions/casino/christmas-draw)

Ja uusi viikko alkoi tänään

Jopa 20 € · 7-Day Vibes Rewards

Panosta 20 € millä tahansa kolikkopelissä yhden päivän aikana, niin päivä kelpuutetaan. Kaksi kelpuutettua päivää tuo 2 €, neljä tuo 6 € ja täydet seitsemän tuo 20 €. Palkinto hyvitetään ensi perjantaina klo 18.00 CET mennessä, kierrätys on 1× eikä talletusta tarvita.

Katso miten viikko toimii (https://www.casinovibes.com/fi/promotions/casino/7-day-vibes-rewards)

Myös tänä viikonloppuna

50 parasta

Viikon peli: Bill & Coin 2

Päättyy su 20.12. klo 23.59 CET

(https://www.casinovibes.com/fi/promotions/casino/game-of-the-week-bill-and-coin-2)

15 % takaisin

Weekend Cashback

Liity ja talleta 50 € (tai vastaava) sunnuntaihin mennessä

(https://www.casinovibes.com/fi/promotions/casino/good-vibes-cashback)

Pidä pelaaminen hallinnassa. Aseta päivä-, viikko- tai kuukausikohtainen talletusraja, pidä taukoa tai sulje itsesi pois – kaikki onnistuu profiilisi Pelirajat-osiossa. 18+.

Ehdot. Jokaisella kampanjalla on omat ehtonsa kampanjasivullaan. Joulun arvonnan palkinnot maksetaan bonusrahana 1× kierrätyksellä, ja arvontaan tarvitaan vähintään kolme lipuketta. 7-Day Vibes Rewards edellyttää vähintään kahta kelpuutettua päivää. Yleiset käyttöehdot ja bonussäännöt ovat voimassa.

Saat tämän viestin, koska sinulla on tili CasinoVibesillä.

Peru tilaus ({{urm_unsubscribe_link}}) ·

Pelaa vastuullisesti (https://www.casinovibes.com/fi/responsible-gaming/introduction)

TH Gambling N.V. (146982), 6 Telamonstraat, Willemstad, Curaçao. Licensed by the Government of Curaçao, OGL/2024/1468/1024.

Rahapeliriippuvuus on todellinen riski. Aseta raja ennen kuin pelaat.
```

---

## Links used, all checked live on 16 Dec

| Page | Finnish URL |
|---|---|
| Joulun arvonta | `/fi/promotions/casino/christmas-draw` |
| Viikon peli | `/fi/promotions/casino/game-of-the-week-bill-and-coin-2` |
| Championship | `/fi/promotions/casino/casinovibes-championship` |
| 7-Day Vibes Rewards | `/fi/promotions/casino/7-day-vibes-rewards` |
| Weekend Cashback | `/fi/promotions/casino/good-vibes-cashback` — **no `-eur`**, unlike the English page |

The Finnish promotion pages state the **USD** amounts (500 USD cashback cap, 50 USD qualifying
deposit) because the `/fi/` locale maps to the USD promo set. The underlying terms are
"or currency equivalent", so the Finnish copy writes EUR figures with *(tai vastaava)*.
Worth raising with VBtech separately — a Finnish player with a EUR wallet reading a USD page
is a support ticket waiting to happen.
