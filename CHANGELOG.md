# Changelog

## 2027-01-02: SC Beyond AUM notes, overseas-dining location, prepaid names (data)
- `sc-beyond`: the five relationship earn rows now state the T&C AUM band in the rate `note`. Priority Banking is S$200,000 – S$1,500,000. Priority Private is Above S$1,500,000 on the T&C table; the T&C header and product page say at least S$1.5 million. At exactly S$1.5 million those disagree; the T&C table is used.
- The 8 mpd overseas-dining row keeps `counts_for` as dining in foreign currency under MCCs 5811 to 5814. The note now says the restaurant must be outside Singapore and that the match cannot check location.
- The prepaid exclusion row keeps the same exclusion and issuer typo. Its quote now also includes the prepaid-account descriptors from the cited exclusions page, and those names are recorded in `statement_names`.
- No rate, cap, fee, MCC or income figure changed.

## 2027-01-01: DBS Woman's World spend-based waiver re-sourced (data)
- `dbs-womans-world`: `spend_based_waiver` remains `ceased` from 1 Aug 2026. The product page no longer carries its quote, so it is now quoted from DBS's Credit Card Annual Fee page.

## 2027-01-01: manual-source re-verify (data)
- Re-checked the Maybank, American Express, HSBC application-form and Maybank XL T&C sources (the ones scripts cannot fetch) by hand.
  80 facts across 8 card files had their exact quote confirmed on the source and last_verified moved to 2027-01-01.
  No values, quotes or source URLs changed.
- No fact currently cites an av.sc.com PDF.
- Issue #5: the Citi Rewards product page still links the information sheet printed November 2023 (with effect from 1 January 2024), and the FX quote is unchanged. The MCC 6300 exclusion row added in November is still on the exclusion list. No data change.


## 2026-12-31: which purchases three more cards' rates pay for (data)
- Citi PremierMiles, Citi Cash Back and Maybank XL Rewards earn rows now have `counts_for`. No rate, cap, minimum spend or
  existing quote changes. The site's rankings stay the same on its sample purchases. A few other searches change: fast food
  by name earns the dining rate (Citi, Maybank); on Maybank, "air ticket" earns 4 mpd, and Shopee coins, and food orders
  that also mention groceries or a mart, show the base rate.
- Maybank's Dine, Shop and Travel entries quote the MCCs in its T&C.
- Citi Cash Back: dining, groceries and petrol count worldwide, private commute in Singapore dollars only for now. Citi's
  footnote says private commute counts worldwide too, which is left for its own PR.
- `tests/test_network_perks.py` only looks at perk errors, so facts checked after its pinned date don't fail it.

## 2026-12-31: banking-relationship rates (rules 2026-12-31.1)
- Rule 5: a rate on an earn row with a `relationship` is only for customers with that relationship. The bot answers and
  compares with the row that has none, and gives a relationship rate only when the user says they have it or asks,
  with who it is for and any asset requirement.
- No card on `main` has such a row yet. SC Beyond (#300) will be the first.

## 2026-12-30: Mastercard hotel status perks (schema, data, tooling)
- New standalone file `data/network_perks.yaml` and generated `data/network_perks.json` for two time-limited Mastercard hotel status offers: GHA DISCOVERY and Wyndham Rewards. Checked 2026-12-30 on Mastercard Priceless Specials.
- Each perk has a tier table, steps, limits, source, quote, last-verified date and end date `2026-12-31`. After that date in Asia/Singapore, consumers hide the perk.
- No card is linked to a Mastercard tier. Readers are told to check the card's tier. World Select stays unmapped. These rows never affect earn rates or ranking.
- Card welcome offers and sign-up gifts stay outside this dataset.
- `data/index.json` is unchanged, so existing card-list readers keep working.

## 2026-12-30: DBS Woman's World first-year waiver no longer stated (data)
- `dbs-womans-world` `facts.fees.first_year_waiver`: `waived` → `null`. The World card's Eligibility & Fees section on the product page no longer states an annual fee waiver (checked 2026-12-30). The S$15,000 waiver on the same page is for DBS Woman's Card only. Fixes #279.

## 2026-12-30: OCBC foreign currency fee re-quoted (data)
- OCBC 365, OCBC 90°N and OCBC Rewards: the FX fee quote no longer appeared in OCBC's Fees & Charges for Credit Cards PDF, which was reworded (version date 22 December 2026). Re-quoted from the new wording, which states the 3.25% fee directly, so `derived` is dropped. The fee is still 3.25%. `last_verified` 2026-12-30. Fixes #274, #275 and #276.

## 2026-12-29: add Standard Chartered Beyond (data)
- New card `sc-beyond`, from the Beyond product page and T&C, checked 2026-12-29 (SGT). Depends on the optional earn-row `relationship` field.
- Base rates are 1.5 mpd local and 3 mpd foreign. Priority Banking rows use `relationship: Priority Banking` (2 / 3.5 mpd). Priority Private rows use `relationship: Priority Private` (2 local, 4 foreign, 8 overseas dining). Annual fee S$1,500 excluding GST, not waivable.
- Every earn row has `counts_for`. Local rows are `everything_else`; foreign rows are `currencies: foreign`. Priority Private overseas dining is dining in foreign currency under MCCs 5811 to 5814, and the 4 mpd foreign row leaves dining out.
- Foreigner minimum income is S$200,000 with an Employment Pass. Quotes, rates, caps, fees and income figures are the same as in the earlier #293 card file.

## 2026-12-29: banking relationship on an earn row (schema, tooling)
- New optional `relationship` on earn rows: the banking relationship a rate applies to, in the issuer's wording.
  Leave it out when the row applies regardless of relationship. Rows with different values may claim the same
  purchases in `counts_for`; rows with the same value, or with none, still clash.
- `validate.py` uses `relationship` in that clash check. Existing cards have no `relationship` and validate unchanged.
- No card data changed. The site, iOS app and bot need to read the new field before they pick a rate.

## 2026-12-29: add Citi Prestige and OCBC VOYAGE (data)
- New cards `citi-prestige` and `ocbc-voyage`, from each issuer's product page and T&Cs, checked 2026-12-29 (SGT).
- Citi Prestige earn is recorded in ThankYou Points (3.25 local, 5 overseas), quoted from the product page, with conversion 25,000 points = 10,000 KrisFlyer miles. The annual fee is S$651.82 inclusive of GST; the Prestige Program T&C still says S$598 plus GST. The first-year fee is not waived. A Citigold Private Client waiver promotion runs to 31 December 2026 and is noted, not recorded as the standing value. Spend-based waiver is null: none is stated.
- OCBC VOYAGE is the base card only. Premier, Premier Private Client and Bank of Singapore VOYAGE stay out: OCBC says those applications are by invitation only. Annual fee S$498; listing pages still show S$492.50.
- `#290` is now merged, so each card has `min_income_foreigner_sgd`. Citi Prestige and OCBC VOYAGE stay null: each page gives one figure without saying who it is for.
- Citi Prestige and OCBC VOYAGE earn rows say which purchases they pay for in `counts_for`.

## 2026-12-29: which purchases a rate pays for (schema, data)
- New optional `counts_for` on earn rows: the shops, kinds of spend, MCCs, currencies and way of paying that a row pays for.
  Until now this was only in notes, so the site needed its own code for each card. `validate.py` checks it against the quotes.
- Where the issuer doesn't say it outright, the entry is marked `basis: our_reading`, with the reason.
- New optional `statement_names` on exclusion rows, for payments an issuer leaves out by name.
- POSB Everyday: filled in for every row. Added the 21 names in Table 2 of the T&C (Amaze, AXS, SAM, EZ-Link, ShopeePay,
  YouTrip and others), which earn nothing.
- No other card changes. No rate, cap, minimum spend, quote or date changes.

## 2026-12-29: who the SC Smart minimum income is for (data)
- `min_income_sgd` (S$30,000) now has `applies_to: Singapore Citizens/PR`, as SC Journey already does. The bank lists it under
  "Singaporean Citizens & PR", which the quote alone doesn't show. The value and quote are unchanged.

## 2026-12-29: minimum income for foreigners (data)
- New optional fact `min_income_foreigner_sgd` on every card, with its own quote. Before, the figure was only in the text of
  `min_income_sgd` on 13 cards, so apps had to pick it out of the wording.
- 20 cards have a figure. New to the data: HSBC Live+, Revolution and TravelOne (S$65,000), Standard Chartered Journey and
  Smart (S$90,000, Employment Pass required), Trust Freedom and Link (S$60,000, valid work pass).
- 10 are null, with the reason: DBS Vantage and Woman's World give one figure without saying who it is for, American Express
  gives none, and the OCBC and Maybank pages could not be read by an agent.
- Filled in `min_income_sgd` (S$30,000) for SC Journey, Trust Freedom and Trust Link, which were null.
- No existing value, quote or date changed.

## 2026-12-29: add POSB Everyday (data)
- New card `posb-everyday`, from the Cash Rebates Programme T&C (updated 4 March 2026), the product page and the DBS Credit Card Agreement.
- Issuer is recorded as DBS, because POSB is a DBS brand and the schema has no separate POSB issuer.
- Merchant-only rates (Sheng Siong, SPC, POPULAR, Pet Lovers Centre, six online shops) have their own rows, so a site rule must not apply them to a whole category.
- Dining and online food delivery share one Daily$20 cap, and their cap notes say so in the wording the site reads as one shared cap.

## 2026-12-29: POSB Everyday exclusion MCCs, quote and cap note (data)
- Table 1 MCCs 5047, 5199, 6051, 6211 and 7995 now sit in exclusion `mccs` rows, with quotes from the Cash Rebates Programme T&C. They were only in a note.
- The online food delivery rate quote now reads `9.7% bonus cash rebates`, matching the T&C.
- The online shopping cap note now says it is unclear from the T&C whether the online shops and POPULAR share one cap.
- No rate, cap, minimum spend or date changed.

## 2026-12-28: HSBC Revolution bonus MCC list (data)
- Recorded the 51 MCCs and MCC ranges that earn the contactless and online bonus, quoted from the FAQ on HSBC's product page.
  The earlier null said the list was only in a PDF scripts may not fetch; the same list is on the page itself.
- HSBC leaves out travel agencies, fast food and hotel dining, and does not list bus and train fares (4111).
- Transactions that earn no points at all stay null: that list is still only in the PDF.
- `validate.py` now fails a bonus MCC list with a code that is not in its own quote, and AGENTS.md says how to maintain these lists.
- Existing rates, caps, quotes and dates are unchanged.

## 2026-12-26: complete the OCBC 90°N, Citi PremierMiles and Citi Cash Back exclusion lists (data)
- OCBC 90°N: added the 27 remaining MCCs of OCBC's exclusion list, and public transport (4111, 4131). Listed taxi and
  ride-hail operators still earn, so 4121 is explained in the note instead of listed.
- Citi PremierMiles: added the 30 missing MCCs of Citi's exclusion list, and BUS/MRT.
- Citi Cash Back: added 6050, 6051, 8651, 8661, the government block (9211 to 9405), 9754, and BUS/MRT.
- Existing rows, values, quotes and dates are unchanged.

## 2026-12-26: rest of the OCBC and Citi exclusion lists (data)
- OCBC Rewards and OCBC 365: added the 19 MCCs after 7995 in OCBC's exclusion list (hospitals, education, charities,
  memberships, government), so the new base rows are not applied to spend that earns nothing.
- Citi Rewards: added 6050, 6051, 8651, 8661, the government block (9211 to 9405) and 9754 from Citi's exclusion list.
- Existing rows, values, quotes and dates are unchanged.

## 2026-12-26: base earn rows for OCBC Rewards, OCBC 365 and Citi Rewards (data)
- These cards had bonus rows but no general base row, so sgcards.cc and the iOS app showed no rate for most
  everyday spend. Added an `other` earn row to each: OCBC Rewards 0.4 mpd (derived: 5 OCBC$ per S$5, and
  25,000 OCBC$ = 10,000 KrisFlyer miles), OCBC 365 0.25% Base Cashback, Citi Rewards 1 point per S$1.
- Citi Rewards: added the missing rows of Citi's exclusion list (quasi-cash, utilities, education, hospitals) and
  the transit exclusion, so the new base row is not applied to spend that earns nothing.
- No existing value, quote or date changed. OCBC 365's base cap stays null: the T&C states neither a cap nor no cap.

## 2026-12-21: Grok Bot skill files and bundled snapshots (bot skills)
- Added canonical Grok Bot skills under `bot/skills/`: `sg-cards-guide-rules` (hard rules, live
  load of the dataset, citation rules) and `sg-cards-getting-started` (user-facing skippable
  card-profile onboarding). Maintainer snapshot-refresh notes stay in `bot/README.md`.
- `sg-cards-guide-rules` bundles `references/system_prompt.md` and `references/index.json`, exact
  copies of `bot/system_prompt.md` and `data/index.json`, so Grok Bot can read them without starting
  a computer when the live raw files cannot be loaded. Card YAML files are not bundled: they are
  re-verified weekly and must be fetched live.
- New `scripts/sync_skill_refs.py` refreshes those snapshots and the Rules version / card count in
  the skill. `tests/test_skill_refs.py` and `validate` fail if the copies drift.
- Raw GitHub URLs in the skill use the `<repo owner>` placeholder, matching the rest of the repo.
- `bot/system_prompt.md` is unchanged. Changes under `bot/` need owner review and merge.

## 2026-12-01: manual-source re-verify (data)
- Re-checked the Maybank, American Express and HSBC application-form sources (the ones scripts cannot fetch) by hand.
  73 facts across 8 card files had their exact quote confirmed on the source and `last_verified` moved to 2026-12-01.
  No values, quotes or source URLs changed.
- Not bumped: `maybank-family-friends` fees.spend_based_waiver (the S$12,000 yearly waiver note was not on the fetched page)
  and three `maybank-horizon-visa-signature` earn facts whose quotes differ from the page only by footnote markers.

## 2026-11-02: DBS Vantage local earn change now in effect (data)
- Applied the pending change that took effect 2026-11-02 and emptied `pending_changes` for dbs-vantage:
  local earn 1.5 -> 1.4 mpd (1.4% cashback). Fixes the red `validate` on main.
- The issuer page was redesigned; local and overseas (2.2 mpd, unchanged) rates now quote its new
  "Accelerated Rewards" line, `last_verified` 2026-11-02, fingerprints refreshed for those two facts only.
- `test_expired_pending_change_fails` now borrows its sample entry from trust-freedom (dbs-vantage has none left).
- Not touched here: the two fee-waiver quotes no longer appear on the redesigned page (follow-up).
## 2026-11-01: OCBC 365 changes now in effect (data)
- Applied the three pending changes that took effect 2026-11-01 and emptied `pending_changes` for ocbc-365:
  dining rate 5% -> 6%, dining cap S$80 (S$800 tier) / S$160 (S$1,600 tier) -> single S$160 per month
  with the single S$800 minimum, and the combined groceries/utilities/streaming/EV row (3%) -> groceries 6%
  plus telco/utilities/streaming/EV charging 0.25% base rate (split into two earn rows).
- Quotes now come from the issuer page as it reads on 2026-11-01; `last_verified` 2026-11-01 on the changed
  facts. Fingerprints refreshed for those facts only. Added the new land transport 6% row (same null cap/min_spend
  convention as groceries). The 0.25% base-rate row now quotes OCBC's T&C effective 1 Nov 2026 (Clause 2B).
## 2026-10-09: rules 2026-10-09.1 (bot rules, owner merge)
- Memory: closed-card facts now expire. A "Closed <card>, <month year>" fact is removed once 13 months
  have passed since the closure month, checked at the start of every conversation alongside the "Until"
  notes (e.g. "Closed Citi Rewards, Mar 2026" is removed from 1 Apr 2027). Memory stays on by default.

## 2026-10-08: Maybank Family & Friends, two more MCC exclusion rows (data)
- Added the two missing rows of Maybank's 1-Dec-2025 MCC table to Family & Friends: cash
  disbursement/quasi-cash/top-ups (6010, 6011, 6050, 6529, 6530, 6534, 7511) and cleaning, maintenance
  and janitorial services (7349). Quotes come from the reviewer's 2026-10-07 manual read, same framing
  statement and issuer page as the existing rows. F&F now lists all five table rows, matching XL.

## 2026-10-08: rules 2026-10-08.1 (bot rules, owner merge)
- New "Memory" section: each private copy remembers its owner's card profile (cards, categories, goal, closed cards, expiring trip notes), never card numbers, IDs, income or third parties; plus family one-off questions, stricter "outcomes, not orders", and unconfirmed merchant/charge treatment.

## 2026-10-07: merge rights for the bot rules
- `REVIEW.md`: any PR that changes `bot/system_prompt.md` is merged by the repo owner in person, even
  after both reviewers say OK (every installed bot loads it live); such changes go in their own PR
  marked owner-merge. Agents may merge only data, sources and tooling PRs.

## 2026-10-07: Maybank manual read and Maybank XL Rewards (data)
- Maybank blocks automated fetches, so a reviewer read the issuer pages manually in a browser on
  2026-10-07. Facts whose quote matched that read verbatim now carry last_verified 2026-10-07 and the
  note "Manual read by reviewer". Family & Friends: annual fee and 3-year waiver, both tiers (6% at
  S$800, S$20 cap; 8% at S$1,600, S$30 cap), base 0.22%, FX fee. Horizon: 2.8 mpd with S$800 minimum,
  1.2 mpd (minimum spend filled: none), FX fee, the insurance/medical/education earn statement. FX fee
  2.25% + up to 1% re-confirmed on the charges page. After review, the reviewer supplied verbatim quotes
  for the rest (F&F S$12,000 waiver and MCC exclusions; Horizon minimum income, fee and waivers, 40,000 TP
  air-ticket cap), so those are also 2026-10-07.
- New `overseas_processed_sgd_fee_pct` (up to 1%) on all three Maybank cards (charges page).
- Horizon's reported 26 May 2025 change stays unconfirmed (no issuer quote; T&C PDF not read).
- New card: Maybank XL Rewards (29 in `data/index.json`): minimum income S$30,000, age 21 to 39, the
  1-Dec-2025 Maybank MCC exclusions, and the full S$500 minimum-spend sentence (all spend counts).
  Conversion ratio and fee stay null (no exact quote).

## 2026-10-07: stable weekly re-verify (tooling)
- `scripts/reverify.py` now writes card files with `sgcards_lib.dump_card` (no YAML anchors, stable
  quoting), so a re-run changes only `last_verified` lines. Six card files that still used anchors or
  non-canonical quoting were re-dumped once (formatting only; parsed content identical).
- New `scripts/check_bump_diff.py`: fails if a card file changes in anything but `last_verified`, or a
  date moves backwards or into the future. The weekly workflow now runs the validator, unit tests,
  privacy scan and this guard, and puts the results in the PR body (Actions-opened PRs get no CI).
- Tests: dump is lossless and idempotent; a date bump changes only date lines.

## 2026-10-07: issue #8 gaps and three new cards (data)
- New cards (28 in `data/index.json`): UOB Visa Signature, Citi Cash Back, DBS Live Fresh (closed to
  new applicants from 7 Sep 2026; existing cardmembers still earn). Maybank XL Rewards not added: every
  maybank2u.com.sg URL returned Akamai 403 / HTTP 500 on 2026-10-07, so no fact could be quoted.
- UOB Lady's / Lady's Solitaire: category lock period (calendar quarter, change applies from the next
  quarter), selection deadline and default; Travel defined in the T&C as airlines and hotels only, with
  no MCC list (so MCC 4722 travel agencies and 7512 car rental are not confirmed); product page wording
  recorded alongside; Transport MCC whitelist; `UNI$1 = 2 miles` conversion filled.
- UOB One / Preferred Visa / Lady's / Solitaire: `overseas_processed_sgd_fee_pct` = 1 (UOB general card
  information), as already on PRVI Miles.
- DBS (Altitude, Vantage, Woman's World, yuu, Live Fresh): `overseas_processed_sgd_fee_pct` = 1 from the
  DBS Credit Card Agreement cl. 9.3 (last updated 30 June 2026); the 2.8% figure is recorded separately
  as the debit-card section of the Rates & Fees page ("As at 30 December 2020"). `fx_fee_pct` (3.25%,
  unchanged) now quotes the credit card agreement instead of the debit-card section.
- Trust Freedom: Miles / Unlimited / Bonus cashback modes added as earn rows with `value: null` (rates
  shown only as images in the KFS); quarterly mode switching, bonus minimum-spend period, overseas SGD
  treatment, Trust Miles conversion ratio and S$27.25 fee filled.

## 2026-10-07: Maybank and AMEX manual re-check (data)
- AMEX KrisFlyer Ascend and True Cashback: every quote re-read verbatim from the product pages and
  T&C PDFs on 2026-10-07 (dates bumped). No value changed. Filled: Ascend SIA/Scoot/KrisShop/Pelago cap
  (none, "with no cap"); True Cashback minimum spend (none) for both rows; exclusions from the AMEX
  non-eligible purchases list (updated 21 Aug 2025): Ascend 8 entries (insurance except via AMEX
  channel, utilities, education/non-profit, public hospitals, bill payments/SingPost, public transit,
  wallet top-ups, SPC); True Cashback public transit and wallet top-ups.
- Maybank Family & Friends and Horizon Visa Signature: not re-readable (Akamai 403 to scripted and
  browser fetches from the box, WebFetch HTTP 500). Dates NOT bumped; a note records the attempt.
- Files rewritten with the canonical dumper (no YAML anchors), so `*id001` aliases are expanded.

## 2026-10-07: licences
- Data under CC BY 4.0 (`LICENSE-DATA`): `data/`, `sources.yaml`, `tests/eval_set.yaml`, plus
  `snapshots/`, `reports/` and the docs. Code under MIT (`LICENSE`): `scripts/`, workflows, `schema/`,
  test code. Issuer quote excerpts are not relicensed. README "Licence" section added.
- No card data or bot rules changed.

## 2026-10-05: answer-quality rules from test chats (rules version 2026-10-05.2)
- New ground rules 11-14 in `bot/system_prompt.md`: coverage honesty ("among the N cards I track";
  no "no card beats X" without a market check on issuer pages in the chat); cards outside the dataset
  only with figures read live from the issuer page in the chat, cited with link and date and labelled
  "not in my checked list"; outcomes, not orders ("on these numbers X comes out ahead"); unsourced
  claims marked "unconfirmed" with no number, or left out.
- Citations required inline in follow-up answers too; the disclaimer goes on every shortlist or
  comparison; never save a user's cards, spending, trips or income beyond the conversation.
- "Only the data" and the load-failure rule now allow the rule-12 exception.
- Tests check the new wording. No card data changed.

## 2026-10-05: live bot rules (rules version 2026-10-05.1)
- `bot/system_prompt.md` is now loaded live by each installed bot at the start of every conversation
  (bootstrap prompt keeps the hard safety rules inline). Added the `Rules version: 2026-10-05.1` line,
  a "How this file is used" section (bootstrap rules win; bump version on every change; report the
  version when asked) and an explicit "say so when data can't be loaded, never answer from memory" rule.
- Tests: the rules file must carry a well-formed version line that is recorded in this changelog, and
  must keep the core safety rules.
- No card data changed.

## 2026-10-05: portal bonuses and UOB overseas-processed SGD fee (data)
- UOB PRVI Miles: added promotion earn rows for the dedicated Agoda site (up to 8 mpd, foreign-currency
  hotel spend, bookings to 2027-08-15, Japan stays excluded) and Expedia site (up to 8 mpd hotels/other,
  up to 3 mpd flights, bookings to 2027-03-31); new fact `overseas_processed_sgd_fee_pct` = 1% for SGD
  transactions on Visa/Mastercard processed outside Singapore (UOB general card information).
- Citi PremierMiles: added promotion earn rows for Kaligo (10 mpd, to 2026-12-31) and Agoda (up to
  7.2 mpd, bookings to 2026-12-31, stays to 2027-04-30) via the dedicated links.
- All quotes verbatim from issuer pages, checked 2026-10-05. Caps and minimum spend not stated on the
  product pages, so `null` with a reason.

## 2026-10-04: MoneySmart knowledge hub audited (explainer tier)
- New `tier3_explainer` tier in `sources.yaml` and source `moneysmart-knowledge-hub`
  (kind: reference, fetch: manual, so the pipeline never fetches it). Concepts only: never the source
  or check for a number, not a change signal, link only a bare canonical article URL.
- Audit: 10 sampled claims; 6 matched issuer/MAS pages, 4 wrong or stale (DBS Vantage fee waiver,
  Maybank F&F tier, OCBC 365 streaming rate and the 1 Nov revision missing, MAS credit-limit table).
  No card data changed.

## 2026-10-03: fix 1 (self-test findings)
- Eval set: M7 expected answer now matches the quoted exclusion data (MCC 6300 quoted for DBS, UOB,
  OCBC; Maybank F&F lists 5960/6381/6399; no insurance MCC quoted for Citi). F1 cites the 30,000-mile
  option from the now-quoted Citi PremierMiles welcome text. Meta: owner Maxis, maintained with grokbot.
- Filled with verbatim issuer quotes: FX fees for HSBC Live+/Revolution/TravelOne (up to 3.25%),
  Maybank F&F/Horizon (up to 3.25%, derived 2.25% + up to 1%), AMEX KrisFlyer Ascend/True Cashback
  (3.25%), SC Journey/Smart (3.5%, derived 1% + 2.5%), Citi Rewards (up to 3.25%); Citi points
  transfer fee S$27.25 (PremierMiles and Rewards); OCBC 365 spend-based waiver S$10,000 a year.
- New generated `data/index.json` (card id, issuer, name, path) and `scripts/build_index.py`; the
  validator fails when the index is stale. Bot prompt and README point to the raw index file.

## 2026-10-03: phase 1 pilot
- 25 pilot cards (DBS, UOB, OCBC, Citi, HSBC, Standard Chartered, Trust, Maybank, American Express),
  every fact issuer-sourced with a verbatim quote, checked 2026-10-03 (SGT).
- Pending changes recorded: DBS Vantage local earn 1.5 to 1.4 mpd (from 2026-11-02); OCBC 365
  cashback programme revision (from 2026-11-01); Trust Freedom stockback 3% promo ends 2026-12-31,
  then 2% local / 0.5% foreign.
- Already in effect and recorded: DBS Altitude / Woman's World / Vantage spend-based fee waivers
  ceased from 2026-08-01.
- Left out of the pilot: SC Simply Cash (no fee data on its page), DBS Live Fresh (not on the DBS
  listing when checked), DBS Chromo (ages 21-29 only).
- Pipeline: schema, validator, daily scan, weekly re-verify with section fingerprints, weekly
  health report with canary and a 7-day review-backlog alarm, repo secret/personal-data scan.
- Eval set (57 cases) and bot system prompt.
