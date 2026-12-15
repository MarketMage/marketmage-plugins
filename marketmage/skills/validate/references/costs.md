# Costs

The rules (the estimate, the spending limit, floors) and every actor's prices: `shared/prices.md`. This skill's actors: `cleanpull/amazon-product-scraper`, `cleanpull/tiktok-shop-sales-tracker`, `cleanpull/google-trends-scraper`, `cleanpull/marketplace-search-scanner`, `cleanpull/supplier-price-finder`, `cleanpull/aliexpress-scraper`, `cleanpull/reviews-monitor`, `cleanpull/ad-library-monitor`, `cleanpull/shopify-store-scraper`, `cleanpull/marketmage-notebook`.

## This skill's estimates

- **This skill, estimate said and spending limit (said as "at most"):** the standard check about USD 0.14 in the US (USD 0.11 elsewhere), limit USD 0.29 (USD 0.26). With the AliExpress read (`aliexpress-scraper`, the top 3 with their product pages, about USD 0.013) about USD 0.15 (about USD 0.16 on the free plan), limit USD 0.31; with where they'd compete too about USD 0.20 (about USD 0.21 on the free plan), limit USD 0.36; the Maker lens about USD 0.22 (about USD 0.31 on the free plan), limit USD 0.47.
- The runs share the check's limit in proportion to their high ends (a run with a floor, "Floors" above, gets it first; the AliExpress read has none); a budget the user gave ("up to 30 cents") is the limit when it is lower.
