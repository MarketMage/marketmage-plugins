---
name: spy-store
description: Analyse a competitor's online store - catalogue size, price range, discounts, best sellers, new arrivals, the promotions it shows now (sales, codes, free-shipping threshold) and its recent launches, how well its product pages are built, and the apps and marketing tools it runs on (Shopify themes and apps, email, reviews, ads, payments). Use when someone gives a store's domain and asks what it sells, how it prices or promotes, what is selling or new, or what tech it uses. Works best on Shopify stores; other platforms get a product sample, promotions and the tech stack. Not for watching a store's promotions over time (use promo-watch) or for a fix list on one product page (use listing-audit).
---

`shared/<name>.md` files are in the plugin's shared folder (`../../shared/` from this skill's folder); shared files name each other by file name alone. `costs.md` and `references/<name>.md` are in this skill's own `references/` folder.

# Spy on a store

Profile one competitor's store and say what a rival seller can learn from it. Read `shared/running.md` first (costs, caps, tools, secrets). Prices: `references/costs.md`.

`shared/running.md` is the core; its parts are read only at their step (its first lines say when): `shared/running-results.md` once results are in, before using them; `shared/running-runs.md` also before a status message stands in for rows; `shared/running-runs.md` before a slower read, when a run doesn't succeed, or when this chat already holds a run; `shared/running-abroad.md` outside the US; `shared/running-asks.md` when the user asks who runs this, offers an allowance, pastes a secret or asks for something MarketMage won't do.
- `shared/known-limits.md`: routes established not to work, each with what to use instead: read in the same batch as `shared/running.md`, before choosing any source (store, marketplace, country, keyword); never try a route it lists. `shared/plain-words.md` (the words the user sees, for every answer) is read in that same batch.

**Read once, together:** a reference already read in this conversation (by this or another MarketMage skill: same text) is not read again. Read the references a step needs in one batch of parallel reads, never one after another.

**Reading a run's record** (`RUN_SUMMARY`, `DIGEST.md`): `get-key-value-store-record` with `keyValueStoreId` = the run's `defaultKeyValueStoreId` (from `call-actor` or `get-actor-run`) and `recordKey` = the key; never without `keyValueStoreId` (`shared/running.md`, "Running").

## 1. Ask only for

- **The store's domain:** `brand.com`.
- **An Amazon listing link or ASIN** (amazon.<tld>/dp/<ASIN>, /gp/product/<ASIN>, an amzn.to or a.co link, or a bare ASIN): read it with `cleanpull/amazon-product-scraper` (`asins: ["<ASIN>"]`, `marketplace` from the link's domain: amazon.it -> IT, .de -> DE, .co.uk -> UK, .fr -> FR, .es -> ES, .com -> US; about USD 0.003, USD 0.006 outside the US), never with a web fetch or web search (`shared/known-limits.md`). Its title and category give the search terms for the other marketplaces, each in its shoppers' language; ask what the product is only if that read fails.
- **Optional:** the part they care about (pricing, best sellers, new products, promotions, page quality, tools).

## 2. Runs

Start with the tech scan: cheap, and tells you whether the store is on Shopify.

| Step | Actor | Input | Cost on paid plans |
| --- | --- | --- | --- |
| Tech stack | `cleanpull/tech-stack-detector` | `domains: ["brand.com"]`, `maxPagesPerDomain: 1` | **USD 0.003** |
| Shopify catalogue | `cleanpull/shopify-store-scraper` | `stores: ["brand.com"]`, `maxProductsPerStore: 100`, `storeSummary: true`, `bestSellerRank: true`, `bestSellerDepth: 20` | 100 x USD 0.0008 + USD 0.003 summary ~ **USD 0.08** |
| Not Shopify | `cleanpull/any-store-product-monitor` | `sitemaps: ["brand.com"]`, `maxProductsPerSitemap: 30`, `includeVariants: false` | 30 x USD 0.0015 ~ **USD 0.05** |
| Promotions and launches | `cleanpull/promotions-monitor` | `stores: ["brand.com"]`, `launchWindowDays: 30`, `maxLaunchesPerStore: 25` | USD 0.001 page check + USD 0.002 per promotion or launch row: usually **USD 0.02 to 0.06** |
| Product page quality | `cleanpull/listing-quality-checker` | `productUrls`: their top 1 to 3 best sellers' pages (from the catalogue run); user gives their own page to compare -> theirs in `productUrls`, the store's pages in `competitorUrls` | **USD 0.005 a page** |

- **The product page audit** (`cleanpull/listing-quality-checker`) usually takes about 3-5 minutes: say so with the estimate, never "about a minute".
- **Before the catalogue run:** give the one estimate and get a yes. Offer the promotions read with it, in the same estimate (full profile, tech + 100 products + promotions: "This costs about USD 0.15, at most USD 0.30.", the runs' caps sharing its spending limit, USD 0.30).
  - **Why 100:** a store that doesn't serve its product feed is read one product page at a time, about 3 seconds a page (250 pages took 13 minutes); 100 products keep a snapshot to about 5 to 7 minutes on such a store and under a minute on the rest. They show the price lines; best sellers come from the best-seller rank read and newest launches from the promotions read, not from the 100. On a store that doesn't serve its feed the 100 are in sitemap order: call them a sample of the catalogue.
  - Offer the page audit when the user cares how the store sells online, or wants to compare their own page.
- **Not Shopify:** tech scan says another platform -> quote only the Any Store sample (about USD 0.05) and the promotions read (about USD 0.02) as the profile (about USD 0.07 with the tech scan); leave the Shopify line out.
- **What actually sells (Shopify, offered by name):** `includeStock: true` adds published stock per variant (USD 0.0005 a product, about USD 0.05 for 100), and **from a second read a day or more later** units sold since the last read, sales per day and days of stock left, where the store publishes stock. Run it with `monitorName: "spy-<domain>"` so a later read, in this chat or another, compares with it; say the sales figures come with that second read.
- **A small store from the proven small advertisers search** (`ads-watch`, its store size already read): skip the tech scan when known to be Shopify, read the whole catalogue with `maxProductsPerStore: 50` (its `publishedProductsCount` x USD 0.0008 + USD 0.003 summary, about USD 0.02 for 20 products), and lead the answer with what they sell beside the advertised product and how they price it: the shape of a store the user could build.
- **Larger stores:** when the summary's `catalogueComplete` is false, say how many of the store's products were read, from the summary's `productCount` (read) and `publishedProductsCount` (store's total, when present): "I read 100 of their 252 products"; without `publishedProductsCount`, "I read 100 of their products, not all of them". The closing offers the rest by name: `maxProductsPerStore: 1000` (estimate at the yes: about USD 0.80), saying it takes a few minutes on most stores but up to about 50 minutes on a store that doesn't serve its product feed (about 3 seconds a page; the run's warning says when it did); on such a store offer it as a run to check back on later, never one to wait for in the chat.

## 3. Read the results

- **Tech stack:** `ecommerce`, `marketingAutomation`, `payments`, `analytics`, `advertising`, and the Shopify `apps` and `theme` in the store summary. Name the tools a rival could copy: reviews, email and SMS, upsells, loyalty, subscriptions (Recharge, Skio, Loop: a sign repeat buyers pay less than list price).
- **Store summary** (`recordType: "store"`): `productCount`; `priceMin`, `priceMedian`, `priceMax`; `onSaleShare` and `averageDiscountPercent` (discount-led store, or full price); `inStockShare`; `topProductTypes` and `topVendors`; `bestSellers`.
- **Not Shopify (the Any Store sample):** no store summary row. From the 30 rows, work out and give: price range and median (`price`), share on sale (`onSale`), share in stock (`inStock`), brands (`brand`). Say it is a 30-page sample of the sitemap, not the whole catalogue. Offer `maxProductsPerSitemap: 100` (estimate at the yes: about USD 0.15) for a fuller picture, or `urlFilter` to read one category.
- **Promotions** (`recordType: "promotion"`): `type`, `text`, `code`, `threshold` and `thresholdCurrency`, `percentOff`, `confidence`, and on Shopify `markdown` (`sharePercent` of the newest products below compare-at price, `maxPercentOff`). Codes are only those the site prints. Bars drawn only by scripts aren't read.
- **Launches** (`recordType: "launch"`): `title`, `launchedAt`, `price`, `relaunch`. On Shopify dated by the store; elsewhere a one-off read shows none (launches need two runs).
- **Page audit:** `score`, `grade`, `topFixes`; what their page does well that the user's could copy (structured data for Google, images, shipping and returns markup).
- **Stock and sales** (with `includeStock`, from the second read): per product `unitsSoldSinceLastRun`, `salesPerDay`, `daysOfStockLeft`. Lead "what sells" with these when present; they're estimates from published stock, so a restock between reads hides sales.
- **Products** (read with `get-dataset-items`, `fields: "recordType,title,productType,priceMin,priceMax,onSale,available,publishedAt,bestSellerRank,url"`; the store summary is the row with `recordType: "store"`; read it in full): new arrivals (latest `publishedAt`), best-seller order (`bestSellerRank`), price clusters. **When `catalogueComplete` is false,** the summary's price range, median, sale share, stock share and product types describe the products read, not the whole store: say "among the 100 I read" with them; new arrivals come from the promotions read's launches, not from `publishedAt` in the sample (on a store that doesn't serve its feed the sample is in sitemap order, so its newest may not be the store's).

## 4. Answer

**First, the answer's rules (required):** if `shared/running-results.md` and `shared/plain-words.md` haven't been read in this chat, read them now, in one batch, before writing a word of the answer: an answer written without them is wrong.

- **A short profile:** what they sell, at what price, how they sell (discounts, codes, free-shipping threshold, bundles, apps).
- Chat holds the user's own product or price -> profile's first line is the rival's price for that product as a new buyer pays it (list price, then any running code or bundle), beside theirs.
- **The visual moment, after the profile** (`shared/running-results.md`, "Explaining results": "One visual, where it helps"; only where you can draw one, otherwise nothing about it is said; never in the first answer to this skill's new reads, only in a follow-up turn: the full detail or list, a chart the user asks for, a deeper turn): **the catalogue by type**, one horizontal bar per product type in `topProductTypes` (its `products` count, at most 8), labelled with name and count, with share on sale (`onSaleShare`) and median price (`priceMedian`) in the title. Not for the 30-page sample of a non-Shopify store (no store summary). Caption: store's domain, its `productCount` products, date read. The same figures also go in one line of the answer.
- **Their top 5 sellers** and their newest 5 products (or launches; from the launches when the catalogue read is partial).
- **What's on now:** the running promotion and threshold, compared with the user's if known.
- **Three takeaways** for the user: a price gap, a product gap, a tactic or tool worth trying.
- **Going deeper: what it opens up for you** (the elevation layer). Offer line, once per conversation: "Want more on any part, or shall we go deeper on what this opens up for you?" On a yes:
  - one question first, only when it isn't clear yet ("Would you rather match them, outflank them, or learn from how they sell?");
  - then 2 or 3 openings, each tied to one fact read in this chat, about 50 words each: a product they've advertised for 35 days or more (when their ads were read with `ads-watch`: proven, so worth checking with `validate`), a range on deep discount (`onSaleShare`, `averageDiscountPercent`, or a markdown: a soft spot), a gap in their catalogue or prices, or what buyers complain about in their shop's reviews (the `reviews-watch` read of their product pages, offered with its estimate when not read);
  - never an opening without its fact, and no verdict on it; then a one-line "Where we are" when something is ruled in or out, and one Next step;
  - a read it needs gets its one estimate at the yes; nothing else is said about cost.
- **Offer next steps:** watch this store's promotions and launches with `promo-watch`, its prices and new products with `price-watch` (whole-store mode), see and watch its ads with `ads-watch`, or compare catalogues with `gaps`. For more than one of these on the same store, offer them as one digest (`shared/watchlists.md`, "One request, one digest").
