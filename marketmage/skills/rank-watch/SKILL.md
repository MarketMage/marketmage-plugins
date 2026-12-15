---
name: rank-watch
description: Check or monitor where Amazon products rank for search keywords - organic and sponsored position, page, who outranks them - once, or on a schedule that reports rank moves and milestones (entered the top 10, reached page 1, ad started or stopped). Ongoing tracking is saved in the user's Apify account as a task with its own daily or weekly schedule. Use when a seller asks where their listing ranks for a keyword, who outranks them, or wants their keyword ranks tracked every day or week.
---

`shared/<name>.md` files are in the plugin's shared folder (`../../shared/` from this skill's folder); shared files name each other by file name alone. `costs.md` and `references/<name>.md` are in this skill's own `references/` folder.

# Rank watch

Amazon keyword ranks, now or over time. Read first:
- `shared/running.md`: costs, caps, tools, secrets;
- `shared/running.md` is the core; its parts are read only at their step (its first lines say when): `shared/running-results.md` once results are in, before using them; `shared/running-runs.md` also before a status message stands in for rows; `shared/running-runs.md` before a slower read, when a run doesn't succeed, or when this chat already holds a run; `shared/running-abroad.md` outside the US; `shared/running-asks.md` when the user asks who runs this, offers an allowance, pastes a secret or asks for something MarketMage won't do.
- `shared/known-limits.md`: routes established not to work, each with what to use instead: read in the same batch as `shared/running.md`, before choosing any source (store, marketplace, country, keyword); never try a route it lists. `shared/plain-words.md` (the words the user sees, for every answer) is read in that same batch.
- `shared/watchlists.md`: scheduling;
- `references/costs.md`: the prices.

**Read once, together:** a reference already read in this conversation (by this or another MarketMage skill: same text) is not read again. Read the references a step needs in one batch of parallel reads, never one after another.

**Reading a run's record** (`RUN_SUMMARY`, `DIGEST.md`): `get-key-value-store-record` with `keyValueStoreId` = the run's `defaultKeyValueStoreId` (from `call-actor` or `get-actor-run`) and `recordKey` = the key; never without `keyValueStoreId` (`shared/running.md`, "Running").

## 1. Ask only for

- **The keywords,** as shoppers type them (at most 300 per watchlist).
- **The ASINs** to find for each keyword (theirs, and any competitors to compare). Different products with different keywords (a catalogue: each product's own search terms) -> ask for them **as sets**, product or product group -> its keywords, and keep them apart (step 3, "One watcher per set").
- **The marketplace:** US by default.
- **A brand's best seller, not its ASIN** ("watch TruSkin's best seller"): find it with `cleanpull/amazon-product-scraper` (`searches: ["<brand> <product>"]`, `marketplace`, about USD 0.03 for 10 results), keeping the brand's rows (most "bought in past month" leads); never with a web search (`shared/known-limits.md`).
- **Once or ongoing.** If ongoing: daily or weekly.

## 2. One-off check

- **Run** `cleanpull/amazon-keyword-rank-tracker` with `keywords`, `asins`, `marketplace` and `maxResults: 48` (page 1).
  - Offer `maxResults: 144` when a product isn't on page 1: up to 9 pages at 16 results a page (3 at 48), so worst case 9 x USD 0.008 + USD 0.001 per ASIN ~ **USD 0.073 per keyword**; quote it as the estimate and its maximum (one keyword: "This costs about USD 0.07, at most USD 0.22.") and cap the run at its spending limit (USD 0.23), never under one keyword's worst case, or the tracker won't start the keyword.
  - `stopWhenFound: true` saves pages.
- **Cost per keyword:**
  - Per search page read: USD 0.002 (`search-page`) plus, in the US, USD 0.006 for the ad read (`residential-page`) = **USD 0.008 a page**; plus USD 0.001 per product rank.
  - **Pages per keyword:** Amazon shows 16 to about 60 results a page; the actor reads up to `maxResults` / 16 pages (rounded up), so `maxResults: 48` reads **1 to 3 pages** (`stopWhenFound` stops sooner when every ASIN is found).
  - The estimate is the worst case, every page read (`stopWhenFound` often reads fewer; never say a range or "up to"): one keyword and 1 ASIN on page 1 ~ **USD 0.025** (3 x 0.008 + 0.001; a real check on "wireless earbuds" read 3 pages for USD 0.025); 10 keywords ~ USD 0.25.
  - **Cap** at the spending limit, max(1.5 x the estimate, the estimate + USD 0.15) (one keyword, which needs no yes: USD 0.18; with a yes, 10 keywords said as "This costs about USD 0.25, at most USD 0.40.", cap USD 0.40, `shared/running.md`, item 6), and never under one keyword's full worst case.
  - Why the floor: the tracker starts a keyword only when that keyword's worst case still fits what is left of the cap, counting every page it may read (`maxResults` / 16, rounded up) at USD 0.008, ads or not, plus USD 0.001 per ASIN; at `maxResults: 48`, **USD 0.025 for one ASIN**. A cap under that (even USD 0.015, above one page) stops the run before the keyword, uncharged; organic-only checks need the same floor, though they usually cost less.
  - **Organic only** (`sponsored: false`): about USD 0.002 a page instead of 0.008 (the ad read is the dear part). Offer it when the user only cares where they rank, not who buys the top slot, with no price in the offer itself (the estimate is the approval line's): 10 keywords ~ USD 0.07 at most (3 pages x 0.002 + 0.001 a keyword), said as "This costs about USD 0.07, at most USD 0.22." (cap USD 0.22, never under the keyword floor above).
- **Read the `rank` rows:** `organicRank`, `organicPage`, `sponsoredRank`; `outrankedBy` (listings above theirs); `badges`, `boughtPastMonth`, `rating`, `reviewCount`; `adsShown` (whether ads were read at all).
- **Rows with `source: "provider"`** (only on watches made before 0.4.31, which left `providerFallback` on) come from the fallback read, not Amazon's pages: organic places only, no sponsored data. Say so instead of "no ad place", and don't compare them with Amazon readings. `sourceChanged: true` = first reading from a new source, a baseline rather than a move.
- **Keywords Amazon doesn't answer** (common on amazon.fr) are reported as not read, uncharged: always pass `providerFallback: false`, on one-off checks and new watches alike. Say which keywords weren't read and offer to try them again later.
  - Keep `stopWhenFound: true` (the default) on every read, the `maxResults: 144` deep read above all; never turn it off.
- **Several readings for a noisy keyword:** organic places move 1 to 3 spots between two reads of the same page. When the user doubts a reading, compares with another tool, or a product sits near a page or top-10 edge on a keyword, offer `samples: 3` for those keywords only: each search read 3 times on fresh sessions; the row gives the median rank with `rankRange`.
  - Each reading is billed as its pages, so up to 3x that keyword: over USD 0.05 -> it is the approval estimate ("3 readings of 'cordless eye mask' for a steadier rank: it costs about USD 0.08, at most USD 0.23. Go ahead?"); under it, run with no cost mention. Cap at its spending limit (`shared/running.md`, item 6).
  - Report median and range ("#7, read between #6 and #9"). Run those keywords as their own call so the other keywords stay at one reading.
- **Where Amazon is read:** as a signed-out shopper in the marketplace's own country, at Amazon's default delivery location (no postcode). Say it in one line with the first ranks: places can differ by a few spots from what the user sees signed in at their own address.
- **Answer:**
  - **the visual moment, just above the table** (`shared/running-results.md`, "Explaining results": "One visual, where it helps"; only where you can draw one, otherwise nothing about it is said; never in the first answer to this skill's new reads, only in a follow-up turn: the full detail or list, a chart the user asks for, a deeper turn): only with 2 or more keywords or ASINs, **a grid of organic places**: keywords as rows, ASINs as columns, each cell labelled with its `organicRank` (and `organicPage` past page 1), or "not found" when not on the pages read; shaded by page as a second cue (page 1 green, later pages grey, not found red), a `source: "provider"` cell marked so. Caption: marketplace, "a signed-out shopper at the default delivery location", date read;
  - a table of keyword, ASIN, organic place, sponsored place, page;
  - the top 3 listings that outrank them, with price and reviews;
  - one line on what to do: improve the title for a keyword where they're on page 2, bid on keywords where they rank organically but rivals buy the top slot.

## 3. Ongoing (a watchlist)

- **The task:** `cleanpull/watch-digest`, named `cw-rank-<name>`, with:
  - `rankKeywords`, `rankAsins`, `rankMarketplace`;
  - `rankSponsored: false` for an **organic-only** watch (below), when the user doesn't need ad places;
  - `monitorName: "<name>"`;
  - `title`;
  - `maxRunCostUsd`: 1.5x the **top** of the per-run range (3 pages a keyword: 10 keywords x 2 ASINs ~ 1.5 x 0.25 ~ USD 0.38), never under one keyword's worst case (about USD 0.025 + USD 0.001 per extra ASIN, as in step 2), at least USD 0.03, so no keyword is skipped for its worst case (step 2).
- **Cost per run:**
  - digest USD 0.005;
  - keyword x ASIN pairs x USD 0.00025;
  - each keyword's search pages, USD 0.008 a page in the US, 1 to 3 pages a keyword (tracker's default 48 results; 3 when Amazon shows 16 a page);
  - USD 0.001 per rank that changed.
  - **Example:** 10 keywords x 2 ASINs daily ~ 0.005 + 20 x 0.00025 + 10 x 0.008 + a few changes ~ **USD 0.09 a run, about USD 2.70 a month**, up to about USD 0.25 a run (USD 7.50 a month) when Amazon shows 16 results a page. Weekly about USD 0.40 to 1.10 a month. Quote the range; set `maxRunCostUsd` from its top.
  - **Organic only (`rankSponsored: false`):** the ad read is about USD 0.006 of each USD 0.008 page, so the same 10 keywords x 2 ASINs daily ~ 0.005 + 20 x 0.00025 + 10 x 0.002 ~ **USD 0.03 a run, about USD 0.90 a month** (up to about USD 0.07 a run, USD 2.10 a month, at 3 pages a keyword), saving about USD 1.80 to 5.40 a month.
    - Offer it whenever the user hasn't said they care who buys the top slot, as a choice in plain words with no price, saving or relative cost ("Do you want only where you rank, or also who pays for the top ad places?"; never "about a quarter as much").
    - Apify costs are said only where a run needs approval (`shared/running-asks.md`), so these figures go in the approval line, with the one estimate for the watch they chose; for ad places as well, a second weekly watch with ads on adds about USD 0.40 to 1.10 a month, said there too.
- **One watcher per set.** A watch's `rankAsins` are tracked on **every** keyword in its `rankKeywords`, so a catalogue in one flat list pays for pairs nobody wants (40 ASINs x 120 keywords = 4,800 pairs).
  - User's ASINs come with their own keywords -> first work out both totals with the formula above: each set is its own task with its own USD 0.005 digest fee a run, so for a few ASINs and keywords one flat list can be cheaper.
  - Offer one watch per set (`cw-rank-<name>-<set>`, each with its own `monitorName`), staggered 10 to 15 minutes apart (`shared/watchlists.md`, step 1; 8 sets spread over about 2 hours), only when it costs less, and show the saving in one line: "One flat list: about USD <x> a month; one watch per product group: about USD <y>, the same ranks you asked for."
  - Search pages are per keyword, so the saving is in the pairs and in keywords read for ASINs that don't need them; a keyword shared by two sets is read in each.
- **Steps:** follow `shared/watchlists.md`: create the task, do a baseline run with a cap, schedule it, and say where results go: "your briefing in Claude, on request or on a Monday schedule" (step 6).
- **What the digests report:** rank moves of at least 3 places and 25%, with milestones and ads starting or stopping.
  - When you explain one, lead with milestones (reached page 1, left the top 10).
  - Remind the user that 1 to 3 place moves are normal reshuffling.
  - A watch reads each keyword once a run (Watch Digest has no readings setting); its 3-place and 25% rule keeps the reshuffle out. A reported move looks like noise -> offer a one-off check of that keyword with 3 readings (step 2).
