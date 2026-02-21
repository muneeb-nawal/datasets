# AOV Drop Investigation — Past 2 Weeks

**Period analyzed:** Mar 17–30, 2019 (last 2 weeks) vs Jan 1–Mar 16, 2019 (prior period)
**Dataset:** `supermarket_sales.csv` (1,000 orders, 3 branches: Yangon A, Mandalay B, Naypyitaw C)

---

## Summary

| Metric | Prior Period | Last 2 Weeks | Change |
|--------|-------------|--------------|--------|
| AOV | $324.38 | $314.51 | **-$9.87 (-3.0%)** |
| Orders | 857 | 143 | — |
| Revenue | $277,992 | $44,975 | — |

The AOV decline is real and driven by **two compounding factors**: a sharp within-category drop in Food & Beverages basket size, and a significant volume surge at Branch A (the lowest-AOV location), which diluted the overall average.

---

## Root Causes

### 1. Food & Beverages — AOV collapsed -34% (biggest single driver)

| | Prior | Last 2W | Change |
|-|-------|---------|--------|
| AOV | $339.93 | $224.46 | **-$115.47 (-34%)** |
| Avg Quantity per order | 5.70 | 4.19 | -1.51 items |
| Avg Unit Price | $56.35 | $54.06 | -$2.29 |

Customers in this category are buying **fewer items per transaction** — average basket size dropped by 1.5 units. This is the single largest within-category driver of the AOV decline, contributing approximately **-$19.94** to the overall AOV drop.

The drop appears across all three branches:
- Branch A: $312.95 → $236.96
- Branch B: $322.39 → $141.45 (sharpest decline)
- Branch C: $374.46 → $256.03

The consistency across locations suggests a demand-side or pricing issue rather than a branch-specific operational problem.

### 2. Branch A Volume Surge — mix dilution effect

| | Prior Share | Last 2W Share | Shift |
|-|------------|--------------|-------|
| Branch A (Yangon) | 32.4% | 43.4% | **+10.9pp** |
| Branch B (Mandalay) | 34.2% | 27.3% | -6.9pp |
| Branch C (Naypyitaw) | 33.4% | 29.4% | -4.0pp |

Branch A has the lowest AOV of the three locations ($293 vs ~$335 for C). When Branch A suddenly accounts for 43% of all orders (up from 32%), it pulls the blended average down even if each branch's per-order value is unchanged.

Branch A's own AOV also declined within the period ($316.64 → $293.12, -7.4%), so both the volume shift and the within-A decline are acting together.

### 3. Credit Card AOV dropped -23% ($334 → $258)

| | Prior | Last 2W | Change |
|-|-------|---------|--------|
| Avg Unit Price | $55.42 | $47.65 | **-$7.77** |
| Avg Quantity | 5.59 | 5.17 | -0.42 |
| AOV | $334.00 | $258.19 | **-$75.81 (-22.7%)** |

Credit card customers specifically are transacting at lower unit prices across nearly every product line. This could reflect: credit-card-paying customers gravitating toward lower-priced SKUs, a promotion exclusive to non-CC channels, or a change in the type of customer using credit cards.

### 4. Female Customer AOV dropped -18.7% ($344 → $280)

| | Prior | Last 2W | Change |
|-|-------|---------|--------|
| AOV | $343.81 | $279.62 | **-$64.19 (-18.7%)** |
| Male AOV | $304.53 | $346.15 | +$41.61 |

The female customer decline is concentrated in two categories:
- **Food & Beverages**: $405.57 → $209.66 (-$195.91)
- **Home & Lifestyle**: $399.41 → $282.76 (-$116.65)

Male customers moved in the opposite direction (AOV up +13.7%), so this is a gender-segment-specific issue rather than a broad market trend.

---

## Decomposition of the -$9.87 AOV Drop

| Driver | Contribution |
|--------|-------------|
| Food & Beverages within-category decline | **-$19.94** |
| Home & Lifestyle within-category decline | **-$7.42** |
| Health & Beauty improvement (offset) | +$9.22 |
| Sports & Travel improvement (offset) | +$8.08 |
| Electronic accessories improvement (offset) | +$3.01 |
| Branch mix shift (A growing) | ~-$4.74 |
| **Total** | **-$9.87** |

The within-category effect in Food & Beverages alone (-$19.94) more than accounts for the total drop; it is partially offset by improvements in Health & Beauty and Sports & Travel.

---

## Hypotheses to Investigate

1. **Stockout or reduced assortment in Food & Beverages** — fewer items available per transaction, especially at Branch B (AOV halved to $141)
2. **Branch A promotion or campaign** — something drove a volume surge to Yangon that attracted lower-basket customers
3. **Credit card processing issue or friction** — CC users may be abandoning higher-value carts, or a competitor is offering CC-specific discounts
4. **Female-targeted promotion elsewhere** — female customers are spending significantly less in Food & Bev and Home & Lifestyle, possibly captured by a competitor promotion

---

## What Did NOT Drive the Drop

- **Unit price inflation/deflation**: Average unit prices barely moved overall ($55.62 → $56.01), so pricing is not the issue
- **Mix shift between product lines**: The product mix shift effect was actually **+$1.20** (slight tailwind), meaning the distribution of categories improved; the problem is within-category
- **Member vs Normal customer ratio**: Only a 2.7pp shift in member share; minimal impact

---

## Next Steps

- Pull inventory/stockout logs for Food & Beverages at all branches for Mar 17–30
- Check if Branch A ran a specific campaign or had unusual order sources (web vs in-store)
- Audit credit card transactions for cart abandonment rates or CC-specific promotions from competitors
- Segment female Food & Bev customers to see if they shifted to a competitor or simply reduced purchase frequency
