---
name: map-watch
description: Check sellers against a minimum advertised price (MAP) by barcode across Amazon, Best Buy, Walmart, Target and other Google Shopping stores, once or on a schedule that reports new violations, price drops and new sellers. Use when a brand or distributor asks who is selling below MAP, or wants ongoing MAP monitoring for their UPCs/EANs.
---

Files named `shared/<name>.md` are in the plugin's shared folder, `../../shared/` from this skill's folder; shared files name each other by file name alone (all in that folder). `costs.md` and `references/<name>.md` are in this skill's own `references/` folder.

# MAP watch

Find sellers below MAP, now and over time. Read first:
- `shared/running.md`: costs, caps, tools, secrets;
- `shared/running.md` is the core; its parts are read only at their step (its first lines say when): `shared/running-results.md` once results are in, before using them; `shared/running-runs.md` also before a status message stands in for rows; `shared/running-runs.md` before a slower read, when a run doesn't succeed, or when this chat already holds a run; `shared/running-abroad.md` outside the US; `shared/running-asks.md` when the user asks who runs this, offers an allowance, pastes a secret or asks for something MarketMage won't do.
- `shared/known-limits.md`: routes established not to work, each with what to use instead. Read in the same batch as `shared/running.md`, before choosing any source (store, marketplace, country, keyword); never try a route it lists. `shared/plain-words.md` (the words the user sees, for every answer) is read in that same batch.
- `shared/watchlists.md`: scheduling;
- `references/costs.md`: the prices.

**Read once, together:** a reference already read in this conversation (by this or another MarketMage skill: same text) is not read again. Read the references a step needs in one batch of parallel reads, never one after another.

**Reading a run's record** (`RUN_SUMMARY`, `DIGEST.md`): `get-key-value-store-record` with `keyValueStoreId` = the run's `defaultKeyValueStoreId` (from `call-actor` or `get-actor-run`) and `recordKey` = the key; never without `keyValueStoreId` (`shared/running.md`, "Running").

## 1. Ask only for

- **The barcodes** (UPC or EAN) with each one's **MAP**, e.g. `{"027242923232": 329.99}`.
- **Their UPC and MAP sheet, as it is:** offer it in one line ("Paste your UPC and MAP sheet, upload the file, or share the CSV: I'll read the columns"). Take a pasted table or CSV, an uploaded spreadsheet, or the rows of a Google Sheet the user pastes or a connected Google Drive opens. Then:
  - find the barcode column (UPC, EAN, GTIN, barcode), the MAP column (MAP, min price, minimum advertised), and a dealer column if any (below);
  - read barcodes as text: a spreadsheet that dropped a leading zero leaves an 11-digit UPC or 12-digit EAN; name those rows and ask, never pad them on a guess;
  - before the quote, one line: how many barcodes, and any row left out with its reason (no MAP, not a barcode, a duplicate with two different MAPs).
  - The whole sheet goes in one run (`products` and `mapPrices`): the actor reads 5 barcodes at a time, so a long list takes longer; follow the run until it ends.
- **Optional:**
  - **their authorised dealers:** store or seller names, or a column in the sheet. With it, each violation is tagged as on the list or not (step 2, "Dealer tags"). Never ask for it as a gate; offer it once when the user mentions dealers, resellers or authorised sellers;
  - which stores matter (`googleStores`, default Walmart and Target);
  - whether to include used or refurbished offers (`conditions`, default new only).
  - Target and Best Buy matched by exact barcode (`serviceStores: ["target", "bestbuy"]`): USD 0.02 per store per run + USD 0.003 per barcode it sells, 3 to 5 minutes a run; best for scheduled checks.

## 2. First check

User already wants it scheduled -> make this first check the watchlist's baseline (`monitorMode: true` and the `monitorName`, as in step 3), so it isn't paid twice.

- **Run** `cleanpull/barcode-price-checker` with:
  - `products: [barcodes]`;
  - `mapPrices: {...}`;
  - `sources: ["amazon", "bestbuy", "google"]`.
- **Cost per barcode:** USD 0.003 + 3 Google searches x USD 0.004 ~ **USD 0.015**; add USD 0.004 for each extra `googleStores`. 20 barcodes ~ USD 0.30, so over USD 0.05: say the estimate and its maximum ("This costs about USD 0.30, at most USD 0.45."), get a yes, cap the run at its spending limit, USD 0.45.
- **Read all three lists** in each record, never only the first:
  - `mapViolations`: confirmed-new offers below MAP, each with `store`, `seller`, `price`, `belowBy`, `title`, `condition`, `conditionBasis`, `url` with `urlSource` and `googleUrl`, and `isInternationalVersion`;
  - `mapUnconfirmed`: offers below MAP with condition `unknown`. **These are breaks too:** a new or unstated-condition offer under MAP is a violation unless its title shows another condition. Put them in the violations table, each marked "condition not stated"; never drop them;
  - `mapOtherCondition`: renewed, used and open-box offers below MAP: listed separately, as "below MAP, not new"; not violations.
  - Also `lowestNewPrice`, `lowestPrice` with `lowestPriceCondition`, `storeCount`, `conditionCounts`, and any set-aside listing's `flag` (the actor's reason, e.g. "store outside the US"): mention it when saying what was left out.
- **Amazon's other sellers:** the Amazon offer (`store: "Amazon"`, in `offers`, ASIN in `storeId`) has no seller named.
  - `offerType: "listing"`: the listing's featured price, the one Amazon shows in search (its Buy Box price). `offerType: "lowest-offer"`: the listing has no featured offer; it is the lowest of its offers (say which).
  - Its `offerCount` is the number of offers on the listing when Amazon showed it, often `null` with `listing`: that means **not known**, never one seller.
  - Its place in the record still decides: in `mapViolations` a violation (a table row, whatever its `offerType`), in `mapUnconfirmed` a break marked "condition not stated", in `mapOtherCondition` not new. Other sellers on the same listing may be below MAP.
  - That Amazon price below MAP or within about 10% above it, and `offerCount` above 1 **or `null`** (only a count of exactly 1 rules other sellers out) -> **read the listing's offers**: `cleanpull/amazon-product-scraper` with `asins: [<storeId>]`, `marketplace: "US"`, `includeOffers: true`, `maxOffers` = that offer's `offerCount` (at most 100), or `maxOffers: 30` when the count is `null` (offers read is charged once per product, so more offers cost nothing more), about **USD 0.004** an ASIN. Run it straight away, without asking, while the MAP check and it stay under USD 0.05 together (up to about 8 such ASINs); for more, give the cost and ask.
  - Then each new offer below MAP goes in the violations table **by seller name** (`seller`, its price, `buyBox`, whether FBA), with the Amazon listing link; used and refurbished offers go with `mapOtherCondition`.
  - Not read (a no, or too many): name the Amazon price as "Amazon's featured (Buy Box) price, seller not named" for `listing` (or "Amazon's lowest offer" for `lowest-offer`) and add one line with the read's cost: "Name the <offerCount> sellers on this listing? (about USD 0.004)", or "Name the sellers on this listing? (about USD 0.004)" when the count is `null`.
- **Verify the clues against the titles** (`shared/running-results.md`, "Read the data like an analyst"): an offer in `mapViolations` whose title shows a bundle, an accessory or another model is left out, and the answer says so. A confirmed-new offer far below MAP is a violation all the same: never dismiss a real violator for being cheap. Runs from before these fields (only `mapViolations`, no condition): match each violation to its offer and read its `condition` and title.
- **Answer:**
  - **the check time** above the table, from the record's `scrapedAt`, in the user's time zone ("Checked 3 Nov, 14:05 ET"): a price is evidence for the moment it was read;
  - **the visual moment, just above the violations table** (`shared/running-results.md`, "Explaining results": "One visual, where it helps"; only where you can draw one, otherwise nothing about it is said; never in the first answer to this skill's new reads, only in a follow-up turn: full detail or list, a chart the user asks for, a deeper turn): **sellers' prices against MAP**, one dot per seller in the violations table (`mapViolations` and `mapUnconfirmed` rows), plus those at or above MAP only where the answer gives their price, on one price line, with `mapPrice` as a marked line labelled "MAP USD <x>"; each break below it red, labelled with seller and how far below (`belowBy`); a "condition not stated" one hollow and labelled so; sellers at or above MAP grey; `mapOtherCondition` offers left out (not breaks). 2 to 5 barcodes: one row per barcode in the same visual; over 5: the barcode with the most breaks, said in the caption. Caption: sources and check time from `scrapedAt` ("Amazon, Best Buy and Google Shopping, checked 3 Nov, 14:05 ET");
  - a table of violations, worst first: seller, price, how far below, link: every `mapViolations` row, and every `mapUnconfirmed` row marked "condition not stated" (unless its title shows another condition).
    - Name each link by its `urlSource`: `"store"` = the store page; `"google"` (or no `urlSource`, on runs from before it) = Google's listing of the offer, not the store's page, since Google gave no store link: say so once. A Google Shopping row also has `googleUrl` (Google's listing), a second link where the main one is the store page.
    - A row with `isInternationalVersion: true` (title says International, Global Version or Intl) is a unit made for another country: mark it "international version" beside the row; it stays in the table; what it means for the policy is the user's call.
    - **More than 10 violations:** show the 10 worst, say how many more, offer the full list in chat on request, with the dataset link (`https://console.apify.com/storage/datasets/<datasetId>`) for a CSV;
  - then, apart, `mapOtherCondition` (renewed, used or open box, with condition): below MAP, not breaks;
  - **sellers at or above MAP, for context:** the record has no list of them, so take them from `offers`: each offer whose `price` is at or above `mapPrice`, new or condition not stated, after the same title checks. One line per barcode: "At or above MAP: Target USD 329.99, Crutchfield USD 329.99 and 3 more (5 sellers)", at most 5 named, the rest counted. None: "No seller found at or above MAP";
  - one plain line on what was set aside and why;
  - a count per store;
  - the barcodes with none.
  - Name the matching rule: Google listings are matched by model number and name (`minConfidence` 0.7). Say which matches are weaker.
- **Dealer tags** (when the user gave their authorised dealers): add a column to the violations table.
  - A row is **"authorised"** when its seller, or, when no seller is named, its store (unless it is a marketplace row, below), matches a name on the list: same name ignoring case, punctuation and endings such as Inc., LLC or Ltd.
  - Every other row is **"not on your list"**: never "unauthorised" or "illegitimate", since a list can be out of date and the brand decides. A close but different name ("Daily Spirit" against "Daily Spirit Deals") is "not on your list (close to: Daily Spirit)", for the user to decide.
  - Amazon's featured price with no seller named is "seller not named" until the listing's sellers are read. Same for a marketplace store's row from Google Shopping (`source: "google"`; Walmart, eBay, Target Plus, Newegg and the like) with `seller: null`: Google Shopping often leaves marketplace sellers unnamed, so the row may be the store's own stock or another seller's. Tag it "seller not named", never "authorised" on the store's name; point the user to the link to see who sells it.
  - Then one line each: how many violations are from dealers on the list, how many from sellers not on it. The two usually take different routes (a dealer conversation, or a marketplace or reseller route); that choice is the user's.
- **A draft MAP notice, on request** ("draft a notice to that seller", "write to the violators"): one draft per violation the user picks, for them to edit and send themselves. Ask once for what only they know: brand and policy name (and its date or version, if they have one), and who signs it. Never invent a policy clause, a deadline or a consequence. Each draft, in neutral, factual wording:
  - who it is to: seller and store as read. **A row with no seller named** (Amazon's featured price, or a marketplace store's `seller: null`) is never addressed to the store itself: for Amazon, read the listing's sellers first (above) and address the seller at that price; otherwise ask the user who the notice is for;
  - the product: its title as listed, and the barcode;
  - the facts: MAP, advertised price seen, how far below, when checked (from `scrapedAt`, with time zone) and the link. `urlSource: "store"` -> call it the store page; `"google"` (or none) -> say it is Google's listing of the offer, so the reader knows where to look. `googleUrl` can go as a second link ("also listed on Google Shopping");
  - the condition as read ("listed as new", or "condition not stated on the listing");
  - one request: to review the advertised price under the brand's MAP policy for its products, with a line inviting a reply if the reading is wrong. The notice never says the seller is bound by the policy, has received it or agreed to it: that isn't a fact we have.
  - **A seller not on the user's dealer list:** before the draft, one neutral line to the user: "A MAP policy usually applies to the dealers it was issued to; whether and how it reaches this seller is your call." Then the draft as above, worded as the brand's policy for its products, not the seller's obligation.
  - It is about the advertised price and the brand's own policy only. It never asks the seller to agree a price, never mentions other sellers or their prices, never makes legal claims or threats. It says "not on our authorised dealer list" only when the user gave a list and asks for that line.
  - After the drafts, one line: "Drafts to edit: check them against your policy before sending."

## 3. Scheduled (if wanted)

- **The task:** `cleanpull/barcode-price-checker`, named `cw-map-<name>`, with the same input plus:
  - `monitorMode: true`;
  - `monitorName: "<name>"`;
  - `minPriceChangePercent: 1`.
  - **The dealer list,** when the user gave one: in the task's description after "MarketMage:" ("MarketMage: MAP watch. Authorised dealers: Best Buy; Crutchfield; B&H Photo"), so later reads tag violations the same way. A list of names, not a secret.
- **What later runs return:** only products whose offers changed (new offer, removed, price up or down, stock). A changed product costs USD 0.003 + USD 0.002; an unchanged one only its searches.
- **Cost:** every run still pays the searches, about USD 0.012 per barcode. Daily, 20 barcodes with a few changes ~ USD 0.26 a run, or **about USD 8 a month**; weekly about USD 1.10. Show both.
- **The cheaper split, about USD 1.40 a month for 20 barcodes:** a daily check of the exact-barcode stores only (`sources: ["amazon", "bestbuy"]`: no Google searches, unchanged products cost nothing, about USD 0.30 a month) plus a weekly full run with Google Shopping for Walmart, Target and the rest (about USD 1.10 a month). Two tasks, `cw-map-<name>` (daily, exact) and `cw-map-<name>-all` (weekly, full), each with its own `monitorName`, so each records its own baseline. Offer it alongside the daily full run; trade-off: a Walmart or Target violation shows up within a week, not a day.
- **Baseline:** first check ran with `monitorMode` and this `monitorName` -> it is the baseline: skip `shared/watchlists.md` step 4 ("Run it once now"). Ran without -> the first scheduled run records the baseline (its products show `firstCheck: true`, no changes); say so instead of paying for another run now.
- **Bound each run:** add `maxRunCostUsd` to the task input, about 1.5x the per-run cost, at least USD 0.02.
- **Steps:** follow `shared/watchlists.md`. Results stay in Apify; the `briefing` and `watchlists` skills read them. Where results go: "your briefing in Claude, on request or on a Monday schedule".
- **Amazon sellers on a scheduled run:** the watch reads Amazon's Buy Box price only. When the `watchlists` skill reads a run where that price is below or near MAP, it offers the listing's sellers as in step 2.
