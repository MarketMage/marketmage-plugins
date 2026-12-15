# Costs

The rules (the estimate, the spending limit, floors) and every actor's prices: `shared/prices.md`. This skill's actors: `cleanpull/supplier-price-finder`, `cleanpull/aliexpress-scraper`, `cleanpull/marketmage-notebook`.

## This skill's estimates

- **This skill:** 3 ideas on Made-in-China plus AliExpress's top 3 each with their product pages (`aliexpress-scraper`, never more than 3) about USD 0.11 (about USD 0.13 on the free plan), spending limit USD 0.28; the single-unit check on 3 ideas (AliExpress's top 3 each, with their product pages) about USD 0.04 (about USD 0.06 on the free plan), spending limit USD 0.21; one idea on Made-in-China alone (about USD 0.025) or the single-unit check on one idea (about USD 0.013, USD 0.02 on the free plan) needs no yes.
- **Floor:** a `supplier-price-finder` cap always leaves USD 0.02 per idea per Alibaba source above the high end: the actor reserves it before each search, and a cap near the estimate stopped a read after 1 of 7 ideas. When the formula gives less, the floor is the limit. The AliExpress read reserves nothing: its cap is the formula's.
