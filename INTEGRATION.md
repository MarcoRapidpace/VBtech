# Olek's integration: status and open questions

Where the VBtech to RapidPace data feed stands. The field list the feed has to
satisfy lives in [`SEGMENTS.md`](SEGMENTS.md) under "Fields the event feed must
carry", and the Sportsbook settlement mapping is in the section below it. This
file is the running state of the work, not a second copy of the spec.

Last updated 18 December 2026.

## The numbered list

Marco's priorities to Olek, which he now refers to by number:

| # | What | Kind | Status |
|---|---|---|---|
| 1 | Marketing consent per channel (email, SMS) | profile attribute | top priority |
| 2 | Exclusion and responsible-gambling labels (self-excluded, cooling off, RG flags) | profile attribute | top priority |
| 3 | Historical import for existing players | backfill | top priority |
| 4 | Deposit and Withdrawal events (amount, currency, exchange_rate, status) | event | top priority, switches on the triggered journeys |
| 5 | Casino Bet / Win and Sportsbook events | event | less urgent |
| 6 | Login or session events | event | less urgent, but unlocks quiet-days and lapsed |
| 7 | VIP tier and account manager labels | profile attribute | nice to have, can be rebuilt from Amir's and Mike's docs |

Note that 1, 2 and 3 are not events. Olek's "top prio events (1,2,3,4)" reads as
though they are, which is worth keeping straight: only 4 is an event in that group.

**Journey coverage.** 1 to 4 switches on two of the six journeys, registration to
first deposit and first deposit onward. Item 6 is what unlocks quiet days and
lapsed, so stopping at 4 leaves four of six dark. Recommendation given on 18 Dec:
take 1 to 6, behind the feature flags Olek has already built.

## Where it stands in production (checked 18 Dec)

Profiles arrive. Web tracking since 6 Dec on CasinoVibes and 14 Dec on Arcanebet,
new registrations with attributes since 14 Dec, `bonus_balance` on every profile.

Events do not. The only one visible is `PROFILE_UPDATE` from the website script.
Players showing `deposit_count` 1 have no Deposit event and no transaction history.
Anyone who registered before 14 Dec has web data only, so the addressable audience
is about 70 players until the historical import lands.

UAT carries all event types and is on the same codebase as production.

## Backfill: what Olek does and does not collect

Collected: `AdminDeposit`, `AdminWithdrawal`, `Bonus`, `Credit`, `Debit`,
`KYCVerification`, `Login` (last 3 months only).

Not collected: `Bet`, `Win`, `Sportsbook`, `EmailConfirmation`, `PasswordReset`,
`SignUp`, `UpdateBlocks`, `UpdateConsents`.

Deposits, withdrawals and three months of logins cover the value tiers and the
lapsed and dormant segments, so the gap is survivable. Anything keyed on wagering
is blind until new events flow; our active and dormant definition can lean on
deposit date instead.

## Open questions put to Olek on 18 December

1. **Consent and exclusion attributes.** Needed on the profile CSV for existing
   players: current marketing consent per channel, and current account status /
   RG state, with the attribute names and their possible values so the exclusion
   filter can be built directly on them.

   That `UpdateConsents` and `UpdateBlocks` are not backfilled does **not** matter.
   A segment filter reads current state off an attribute; the event history would
   only serve an audit trail, which lives on VBtech's side anyway. An earlier note
   here made more of this than it deserved.

   The part that does matter is freshness. If the attribute refreshes on a sync
   rather than on the event, a player who self-excludes in the morning can still
   sit in a mailable segment that afternoon. Tolerable while sends are built and
   fired by hand; not once journeys run themselves. Ask which it is.
2. **Rollbacks.** The five Hub88 payloads Olek sent in Slack are all one round.
   The raw files are not kept here: they carry a live player id, a session token
   and a wallet balance, and this repo is served publicly. Ask Olek for them again
   if they are needed. What they show, with transaction ids shortened:

   | when | event | txn | amount | reverses |
   |---|---|---|---|---|
   | 6 Dec 19:27 | `bet`, combo at coefficient 26.35 | `4db66c48` | 1400000 (&euro;14.00 stake) | |
   | 7 Dec 02:27 | `win` carrying `bet: lost` | `ea861b37` | 0 | the bet |
   | 7 Dec 10:30:03.651 | `rollback` | `96c26961` | none | the Lost settlement |
   | 7 Dec 10:30:03.770 | `win` carrying `bet: won` | `30b7e21d` | 36890000 (&euro;368.90) | the bet |
   | 7 Dec 10:39 | `rollback` | `23a73769` | none | the Won settlement |

   Settled Lost, corrected to Won a tenth of a second after the Lost was pulled
   back, then that Won reversed nine minutes later. A settlement dispute.

   Under the 17 Dec mapping RapidPace receives the two settlements and neither
   rollback, so the player lands on our side with a &euro;368.90 win they were never
   paid, on a round that is currently unsettled. Two of the five samples Olek chose
   to send are rollbacks, so this is not a rare shape.

   **Amount scale.** 1400000 is &euro;14.00 and 36890000 is &euro;368.90, and
   14 &times; 26.35 = 368.90 confirms it: Hub88 amounts are in hundred-thousandths
   of the currency unit. Worth confirming the mapping divides by 100,000, since the
   alternative readings are &euro;1,400 and &euro;368,900.
3. **Which language field is authoritative.** Re-measured on 18 Dec and the
   field is in better shape than first reported. On the 1,690-row production
   export: `urm_site_language` is filled on 1,689 rows, `site_language` on 877,
   `language` on 119. Where **both** are filled they agree on 829 and differ on
   48, about 5%, and the differences run both ways almost evenly (fi to en 24,
   en to fi 21), which reads like players who changed site language rather than a
   broken field. The fi/en mix on the rows where `site_language` is blank matches
   the mix where it is filled, so `urm_site_language` is not quietly defaulting
   people to English. It looks like the right field to drive variations.

   An earlier note here said the two fields disagreed on 860 rows. That was wrong:
   it counted a blank `site_language` as a disagreement. Corrected above.

   What is left is thin. Against Bogdan's segmentation only 102 of 1,734 players
   match the export at all, and of those 23 are FI in Metabase and `en` in the
   feed. 102 players, skewed toward the recent web-tracked ones, is too small a
   sample to call it. **Re-measure after the historical import**, when the overlap
   is thousands rather than a hundred, and only raise it with Olek if it survives.
   The 18 Dec send was not affected either way: the FI and EN split came from
   Bogdan's Language column, not from the feed.

## Affiliates

**MJ owns this.** Recorded here only so it is not solely in Slack.

Olek is sending two files, samples shared 18 Dec at 10:50:

- `affiliates.csv`, the affiliates themselves
- `affiliated_customers.csv`, profile ids against `b_tag`

He originally offered just b_tags and profile id to b_tag. Mike has since given him
extended affiliate records, so he can also send phones, emails and more; MJ asked
for every field he has, in CSV. On tracking links, Olek's reading is that a
customer's full `b_tag` is effectively the visit link. That had not been confirmed
as of 18 Dec, and the field list is still open on our side.

Fields are not recorded here because the sample CSVs have not been read.
