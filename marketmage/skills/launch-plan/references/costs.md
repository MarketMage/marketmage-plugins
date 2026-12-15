# Costs

The rules (the estimate, the spending limit, floors) and every actor's prices: `shared/prices.md`. This skill's actors: `cleanpull/amazon-product-scraper`, `cleanpull/marketplace-search-scanner`, `cleanpull/supplier-price-finder`, `cleanpull/aliexpress-scraper`, `cleanpull/reviews-monitor`, `cleanpull/watch-digest`, `cleanpull/amazon-keyword-rank-tracker`, `cleanpull/marketmage-notebook`.

## This skill's estimates

- **This skill:** steps 1 and 2 (suppliers at the first-order quantity and the leaders' complaints) as one approval line, "This costs about USD <total>, at most USD <its spending limit>", the spending limit max(1.5 × the total, the total + USD 0.15). The launch watch keeps its monthly estimate and its own Max cost per run (`launch-plan-more.md`).
