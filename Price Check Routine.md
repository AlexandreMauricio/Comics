---
type: routine
---
# Price Check Routine

Run before each monthly cart (around the 20th) and whenever a plan change depends on prices. Claude does it; the user only opens Chrome with the Claude extension connected.

## Sites, in order
1. **Walt's** (waltscomicshop.com): `/search/suggest.json?q=<title>&resources[type]=product` from a Walt's page. Shipping 12, free from 150.
2. **Cheap-Comics** (cheap-comics.com): needs the user's Chrome (Cloudflare). Search **by the book's title only**, never "Epic" or a number. Shipping 20, three books minimum.
3. **Vinted** (vinted.pt/catalog?search_text=…): check language (Panini Italian/French editions are not wanted) and condition.
4. **eBay** (ebay.de, ebay.co.uk): European sellers only; note shipping and UK import VAT.
5. **Kingpin Books** (Portugal): current singles, free shipping from 50.

## What to check
- Every book with a `cart:` tag in the next 3 months: still in stock, same price.
- Every **out-of-print** gap in the lines: any new copy or reprint.
- New solicitations (comicreleases.com): Epics, omnibuses, Premier, Renown, #1s.
- Record results in `Year Plan.md` under a dated "check" section and in the book notes' `price_seen`.

## Log
- 2026-12-19: first full check (Walt's, Cheap-Comics, Vinted, eBay, Kingpin).
