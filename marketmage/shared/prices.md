# Prices

Every actor's Store pricing, in one file for all skills (each skill's own estimates are in its `costs.md`) (regenerate with `scripts/sync-references.py`; CI fails when it is out of date).
Estimate with the Bronze column: the paid-plan price (Silver and Gold pay less), so no paid-plan user pays more than you said.
Where the Free column differs, free-plan users pay that price: at the approval, quote its figure too, in the same line ("This costs about USD 0.09 (about USD 0.17 on Apify's free plan), at most USD 0.32"), so they never pay more than you said either. These prices are for that one approval line before a yes (`running.md`, "Before any run"), never for cost lines elsewhere.
Every run also has a start event of $0.00005 per GB of memory.

## Estimate and spending limit

The approval line gives the estimate and the most it can cost: "This costs about USD 0.35, at most USD 0.53." The "at most" figure is the spending limit below, always said (`running.md`, "Before any run", items 4 to 6).
- **The estimate:** the counted worst case of what is planned (its high end), each event at its Bronze price × the count the input can return (change events included where the read repeats one this account made). Item 5's USD 0.25 bound for a go-ahead in the message compares the estimate, never the spending limit.
- **The spending limit (said as "at most"):** max(1.5 × the estimate, the estimate + USD 0.15), from the estimate as said at the approval (the free-plan figure when higher), rounded up to the cent (said USD 0.17: limit USD 0.32); never above a budget or allowance the user gave. One run's `maxTotalChargeUsd` is the limit; several runs on one yes: each floored run gets its floor first (below), and the rest is split across the others in proportion to their high ends; when the floors together come to more than the limit, the limit is raised to their sum. It sits above the estimate so a job finishes instead of stopping part-way (owner's rule of 9 Nov 2026: a supplier read capped near its estimate stopped after 1 of 7 ideas). It is said at every approval: users are told the most a run can cost them.
- **Floors** (per-search reserves the actor holds before it starts; a cap under one stops a read part-way): `supplier-price-finder`, its high end + USD 0.02 per idea per Alibaba source (AliExpress is read with `aliexpress-scraper`, which reserves nothing ahead, so its cap is the formula's share with no floor); `marketplace-search-scanner`, its high end + USD 0.02 per keyword per service marketplace (eBay, Etsy, Walmart, Target, Best Buy, Home Depot, Lowe's).
- **No yes needed** (estimate USD 0.05 or less): no line is said; the cap follows the same formula from the run's own high end.
- **Watches** keep their monthly estimate and their own Max cost per run (`watchlists.md`); this limit is for one-off checks.

## Prices

### `cleanpull/ad-library-monitor`: Ad Library Monitor: Facebook, Google & TikTok Ads

Default memory 256 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `watch-item-checked` (main) | Watch item checked | $1.00 | $1.00 | $0.90 | $0.80 |
| `ad` | Ad | $1.50 | $1.50 | $1.35 | $1.20 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `library-request` | Ad library request | $7.00 | $3.50 | $3.25 | $3.00 |

### `cleanpull/aliexpress-scraper`: AliExpress Scraper: Real Dropshipping Prices

Default memory 512 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `listing` (main) | Product | $1.50 | $1.00 | $0.90 | $0.80 |
| `product-details` | Product page details | $5.00 | $3.50 | $3.15 | $2.80 |
| `review` | Review | $1.20 | $0.90 | $0.81 | $0.72 |

### `cleanpull/amazon-bestsellers-tracker`: Amazon Best Sellers Scraper & Rank Tracker

Default memory 1024 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `chart-item` (main) | Product row | $1.50 | $1.50 | $1.35 | $1.20 |
| `item-change` | Change | $2.00 | $2.00 | $1.80 | $1.60 |
| `item-checked` | Unchanged product checked | $0.10 | $0.10 | $0.090 | $0.080 |
| `chart-summary` | Chart summary | $2.00 | $2.00 | $1.80 | $1.60 |
| `product-details` | Product details | $4.00 | $4.00 | $3.60 | $3.20 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/amazon-keyword-rank-tracker`: Amazon Keyword Rank Tracker: Organic & Sponsored

Default memory 512 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `search-page` (main) | Search page | $2.00 | $2.00 | $1.80 | $1.60 |
| `residential-page` | Search page from home-network addresses | $6.00 | $6.00 | $6.00 | $6.00 |
| `rank` | Product rank | $1.00 | $1.00 | $0.90 | $0.80 |
| `result` | Search result | $0.50 | $0.50 | $0.45 | $0.40 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `provider-record` | Provider record | $3.00 | $3.00 | $2.70 | $2.40 |
| `provider-search` | Provider search | $15.00 | $15.00 | $15.00 | $15.00 |

### `cleanpull/amazon-product-scraper`: Amazon Product Scraper: Buy Box, Offers & BSR

Default memory 1024 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `product` (main) | Product | $3.00 | $3.00 | $2.70 | $2.40 |
| `product-offers` | Every seller's offer | $1.00 | $1.00 | $0.90 | $0.80 |
| `local-market` | Product read outside the US | $3.00 | $3.00 | $2.70 | $2.40 |
| `product-checked` | Product checked, unchanged | $0.50 | $0.50 | $0.45 | $0.40 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/any-store-product-monitor`: Price Tracker & Stock Monitor for Any Online Store

Default memory 1024 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `product` (main) | Product | $1.50 | $1.50 | $1.35 | $1.20 |
| `product-checked` | Product checked, unchanged | $0.50 | $0.50 | $0.45 | $0.40 |
| `residential-read` | Read through residential addresses (never in a MarketMage run: `residentialRetry` is off) | $4.00 | $4.00 | $4.00 | $4.00 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `provider-record` | Provider record | $6.00 | $3.00 | $2.70 | $2.40 |
| `provider-search` | Provider search | $30.00 | $15.00 | $15.00 | $15.00 |

### `cleanpull/barcode-price-checker`: Barcode Price Checker: UPC & EAN Price Compare

Default memory 1024 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `product-result` (main) | Product with offers | $3.00 | $3.00 | $2.70 | $2.40 |
| `google-request` | Google Shopping search | $4.00 | $4.00 | $3.60 | $3.20 |
| `product-change` | Product with changes | $2.00 | $2.00 | $1.80 | $1.60 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `provider-record` | Provider record | $6.00 | $3.00 | $2.70 | $2.40 |
| `provider-search` | Provider search | $40.00 | $20.00 | $20.00 | $20.00 |

### `cleanpull/catalog-matcher`: Catalog Matcher: Competitor Product Matching & Price Gaps

Default memory 256 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `matched-pair` (main) | Matched pair | $2.00 | $2.00 | $1.80 | $1.60 |
| `gap-row` | Gap | $0.10 | $0.10 | $0.090 | $0.080 |
| `pair-checked` | Pair or gap checked, unchanged | $0.050 | $0.050 | $0.045 | $0.040 |
| `catalogue-compared` | Competitor catalogue compared | $50.00 | $50.00 | $50.00 | $50.00 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/google-trends-scraper`: Google Trends Scraper & API

Default memory 4096 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `term-result` (main) | Term result | $1.00 | $1.00 | $0.90 | $0.80 |
| `comparison-result` | Comparison result | $1.50 | $1.50 | $1.30 | $1.10 |
| `calibrated-term` | Calibrated term | $10.00 | $10.00 | $9.00 | $8.00 |
| `trending-item` | Trending item | $1.00 | $1.00 | $0.90 | $0.80 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/listing-quality-checker`: Listing Quality Checker: Product Page Audit & Score

Default memory 256 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `audit` (main) | Page audit | $5.00 | $5.00 | $4.50 | $4.00 |
| `page-checked` | Page checked, unchanged | $0.60 | $0.60 | $0.55 | $0.50 |
| `residential-page` | Read through residential addresses (never in a MarketMage run: `residentialRetry` is off) | $7.00 | $7.00 | $7.00 | $7.00 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/marketmage-notebook`: MarketMage Notebook: Saved Ideas & Seller Profile

Default memory 128 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `notebook-read` (main) | Notebook read | $0.20 | $0.20 | $0.20 | $0.20 |
| `notebook-entries-read` | Extra entry read | $0.010 | $0.010 | $0.010 | $0.010 |
| `notebook-write` | Notebook write | $0.30 | $0.30 | $0.30 | $0.30 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/marketplace-search-scanner`: Marketplace Search Scanner: Amazon, eBay, Etsy

Default memory 512 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `keyword-summary` (main) | Keyword summary | $3.00 | $3.00 | $2.70 | $2.40 |
| `listing` | Listing | $0.50 | $0.50 | $0.45 | $0.40 |
| `search-page` | Amazon search page | $2.00 | $2.00 | $1.80 | $1.60 |
| `residential-page` | Amazon page from home-network addresses | $12.00 | $12.00 | $12.00 | $12.00 |
| `market-change` | Market change | $1.00 | $1.00 | $0.90 | $0.80 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `provider-record` | Provider record | $6.00 | $3.00 | $2.70 | $2.40 |
| `provider-search` | Provider search | $30.00 | $15.00 | $15.00 | $15.00 |

### `cleanpull/promotions-monitor`: Competitor Promotions & New Products Monitor

Default memory 256 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `promotion` (main) | Promotion or launch | $2.00 | $2.00 | $1.80 | $1.60 |
| `page-checked` | Page checked | $1.00 | $1.00 | $0.90 | $0.80 |
| `residential-request` | Read through residential addresses (never in a MarketMage run: `residentialRetry` is off) | $6.00 | $6.00 | $6.00 | $6.00 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/reviews-monitor`: Reviews Monitor: Shopify, Amazon & Trustpilot

Default memory 256 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `rating-summary` (main) | Product rating summary | $3.00 | $3.00 | $2.70 | $2.40 |
| `review` | Review | $0.50 | $0.50 | $0.45 | $0.40 |
| `product-checked` | Product checked | $0.50 | $0.50 | $0.45 | $0.40 |
| `residential-request` | Read through residential addresses (never in a MarketMage run: `residentialRetry` is off) | $6.00 | $6.00 | $6.00 | $6.00 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `provider-record` | Provider record | $6.00 | $3.00 | $2.70 | $2.40 |
| `provider-search` | Provider search | $6.00 | $3.00 | $3.00 | $3.00 |

### `cleanpull/shopify-store-scraper`: Shopify Scraper: Products, Stock & Sales Estimates

Default memory 1024 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `product-result` (main) | Product | $0.80 | $0.80 | $0.70 | $0.60 |
| `product-change` | Product change | $1.00 | $1.00 | $0.90 | $0.80 |
| `product-checked` | Unchanged product checked | $0.15 | $0.15 | $0.13 | $0.12 |
| `stock-tracking` | Stock and sales tracking | $0.50 | $0.50 | $0.45 | $0.40 |
| `market-price` | Price in another market | $0.30 | $0.30 | $0.27 | $0.24 |
| `store-summary` | Store summary | $3.00 | $3.00 | $2.70 | $2.40 |
| `comparison-result` | Cross-store comparison | $1.00 | $1.00 | $0.90 | $0.80 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/supplier-price-finder`: Supplier Price Finder: Wholesale & Landed Cost

Default memory 256 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `product-summary` (main) | Product summary | $5.00 | $5.00 | $4.50 | $4.00 |
| `offer` | Supplier offer | $2.00 | $2.00 | $1.80 | $1.60 |
| `residential-request` | Read through residential addresses (never in a MarketMage run: `residentialRetry` is off) | $7.00 | $7.00 | $7.00 | $7.00 |
| `provider-record` | Provider record | $3.00 | $3.00 | $2.70 | $2.40 |
| `provider-search` | Provider search | $20.00 | $20.00 | $20.00 | $20.00 |

### `cleanpull/tech-stack-detector`: Tech Stack Detector: Website Technology Lookup

Default memory 1024 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `domain-result` (main) | Domain result | $3.00 | $2.00 | $1.80 | $1.60 |
| `domain-checked` | Domain checked | $0.50 | $0.50 | $0.45 | $0.40 |
| `tech-change` | Technology change | $5.00 | $5.00 | $4.50 | $4.00 |
| `extra-request` | Extra page or script | $0.30 | $0.30 | $0.27 | $0.24 |
| `browser-render` | Browser render | $5.00 | $5.00 | $4.50 | $4.00 |
| `history-snapshot` | History snapshot | $2.00 | $2.00 | $1.80 | $1.60 |
| `subdomain-discovery` | Subdomain discovery | $1.00 | $1.00 | $0.90 | $0.80 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |

### `cleanpull/tiktok-shop-sales-tracker`: TikTok Shop Scraper & Sales Tracker: Units per Day

Default memory 1024 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `product` (main) | Product | $3.00 | $2.00 | $1.80 | $1.60 |
| `product-checked` | Unchanged product (Changes only) | $0.50 | $0.50 | $0.45 | $0.40 |
| `product-details` | Product details | $1.00 | $1.00 | $0.90 | $0.80 |
| `source-summary` | Summary | $1.00 | $1.00 | $0.90 | $0.80 |

### `cleanpull/watch-digest`: Watch Digest: Price, Stock & Rank Changes

Default memory 128 MB. Prices per 1,000 events, by Apify plan:

| Event | What it is | Free | Bronze | Silver | Gold+ |
| --- | --- | --- | --- | --- | --- |
| `digest` (main) | Digest | $5.00 | $5.00 | $4.50 | $4.00 |
| `apify-actor-start` | Actor Start | $0.050 | $0.050 | $0.050 | $0.050 |
| `item-watched` | Item watched | $0.25 | $0.25 | $0.22 | $0.20 |
