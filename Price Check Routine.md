---
type: routine
---
# Price Check Routine

**Every month, before buying (around the 20th)**, and whenever a plan change depends on prices. The result can change the Year Plan. Claude does it; the user only opens Chrome with the Claude extension connected.

## Sites, in order
1. **Walt's** (waltscomicshop.com): `/search/suggest.json?q=<title>&resources[type]=product` from a Walt's page. Shipping 12, free from 150.
2. **Cheap-Comics** (cheap-comics.com): needs the user's Chrome (Cloudflare). Search **by the book's title only**, never "Epic" or a number. Shipping 20, three books minimum.
3. **Vinted** (vinted.pt/catalog?search_text=…): check language (Panini Italian/French editions are not wanted) and condition.
4. **eBay** (ebay.de, ebay.co.uk): European sellers only; note shipping and UK import VAT.
5. **Kingpin Books** (Portugal): current singles, free shipping from 50.

## What to check
0. **Ask what was read since last time** (and how it went); update `read:`, the Reading Log and each line's state. Reading speed changes what each line needs next.
1. **Go through every line in full (user, 2026-12-26):** run `python Tools/line_check.py` and search **every row** of [[Line Check]] in the shops: the six lines every month; parked lines and extras when a shop search already shows them, and all of them each quarter. Write `price_seen`, `store` and `price_checked` in each note, run it again, and say plainly which rows were not checked. For each line look at next read, books owned ahead, gaps, and the formats that cover each gap (Epic, omnibus, Masterworks, Premier, Renown, TP), comparing issue lists.
- Every book with a `cart:` tag in the next 3 months: still in stock, same price.
- Every **out-of-print** gap in the lines: any new copy or reprint.
- **Quarterly pre-orders, before the FOC:** November for Jan-Mar, February for Apr-Jun, May for Jul-Sep, August for Oct-Dec. In those months read the "Recent and upcoming releases" lists on Wikipedia (Marvel Epic Collection, Marvel Omnibus) and compare them with every line.
- **Pre-order cutoffs:** check those of the next two quarters; a cutoff can come before the quarterly cart (Avengers Omnibus 1 did).
- **[[Road to Secret Wars]]:** recheck its links, first of all *Secret Wars* (2015) in stock. Always save the links of what you find.
- **Vinted: always look at the cover photo**, not only the title and the language field (sellers mark Italian or French editions as English).
- **Marvel Bricks** (new cheap paperback format): compare each one with the gaps. First: Daredevil *The Assassin Elektra*, its price and FOC, **every check from January** (the user wants to pre-order it; tell them as soon as Walt's lists it). Also *Uncanny X-Men* Brick 1 (ISBN 9781302973568): only note price and stock; the user decides after trying the Daredevil Brick.
- **Iron Man Epic 16, *War Games*** (used, English), or the singles #267-269 and #276-277. If Epic 16 turns up before Armor Wars and Dragon Seed are bought, it replaces both. Up to about 110 landed it costs no more than the two together.
- **Iron Man Epic 18, *The Return of Tony Stark*** (used, English): ceiling 150 landed. **Tell the user the moment 16 or 18 is seen, in any month** (user, 2026-12-26): a rare gap is worth breaking the monthly order, with something else moved to pay for it. Neither was on Vinted on 2026-12-26.
- **Modern books count too (user, 2026-12-26):** search the *Modern* tables in [[Line Check]], and add a note for each modern book the user mentions or likes. First wanted: ***Invincible Iron Man* by Duggan Vol 3** (#13-20), about 35 landed is fair, and the user has offered 50 before; sets of Vols 1-3 count too (resell the duplicates). Or the singles #14-18.
- **Vinted finds for parked lines:** Fantastic Four Epic 2, X-Men Epic 5 and Uncanny X-Men Omnibus 1.
- New solicitations (comicreleases.com): Epics, omnibuses, Premier, Renown, #1s.
- **Whole Epics only:** run `python Tools/epic_coverage.py` and check that each planned book completes an Epic when its line needs it.
- **Compare every planned book across all the shops**, not only the one in the plan: still there, cheaper elsewhere, shipping included.
- **Goal of every revision (2026-12-22):** the debt goes down over the year while every line keeps something to read. A cheaper find is not a reason to spend more: first move out what is not read soon. Compare the debt at the end of the year **and** its peak, before and after.
- **Revise the Year Plan:** swap books whose price or stock changed, keep the rotation (no line two months running, no empty month), recompute the debt, and tell the user what changed and why.
- Record results in `Year Plan.md` under a dated "check" section and in the book notes' `price_seen`.

## Log
- 2026-12-19: first full check (Walt's, Cheap-Comics, Vinted, eBay, Kingpin).
- 2026-12-20: Wikipedia upcoming releases to September 2027.
- 2026-12-22: Armor Wars 125 at Walt's, 85 at Cheap-Comics; Year Plan v15.
