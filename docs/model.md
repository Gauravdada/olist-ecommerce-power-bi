# Data model and metric definitions

The model starts at the order level. An order can have several items, payment records or reviews. Keeping these tables separate avoids multiplying an item's price when joining it to multiple payments or reviews.

## How filters travel

```mermaid
flowchart TD
    Cal[Calendar] -->|Purchase date| O[Orders]
    Cal -.->|Delivery date, inactive| O
    States[StateNames] --> C[Customers]
    Seg[CustomerSummary] <--> C
    C <--> O
    O --> I[OrderItems]
    O --> Pay[Payments]
    O --> R[Reviews]
    Sellers --> I
    Tr[CategoryTranslation] --> P[Products]
    P --> I
```

The [relationship inventory](../model/relationships.csv) records all 11 links, including the inactive delivery-date relationship. The date table normally filters purchases. The `Orders Delivered` measure activates the other relationship for delivery analysis.

- **Customers** stores an order-specific customer key. **CustomerSummary** groups purchases by the persistent `customer_unique_id`. The report links these tables in both directions.
- **Sellers** filters item rows by seller location. **StateNames** filters buyers by their state. The city and state views describe different sides of a transaction.
- **Win-back Rate**, **MonthOffset** and **FunnelStages** supply input values to measures without physical relationships.

## Counting rules

| Metric | Rule used for the snapshot |
|---|---|
| Total orders | 405,473 order rows less 2,401 canceled and 2,200 unavailable orders leave 400,872 distinct qualifying orders. |
| Item revenue | Sum of qualifying item prices. Freight and payment amounts are excluded. The source currency is unspecified here. |
| Average order value | 66,006,590.10 divided by 400,872 gives 164.66. |
| Repeat rate | 44,215 customers with multiple qualifying orders divided by 346,074 unique qualifying customers. |
| On-time delivery | 374,904 of 391,669 orders with a known delivery outcome arrived by the estimate. The model leaves 13,804 missing outcomes blank. |
| Repeat rate by first delivery | Average the repeat flag on first-order rows placed at least 12 months before the last purchase date. The measure uses first purchase dates, so two orders on the same first date can both qualify. |
| Average review | Average review score across reviews in the selected delay group. The first-order cutoff belongs only to the repeat measure. |
| Seller handover | Compare the carrier handover date with the item shipping deadline. Positive differences indicate late handovers. The 1,500 threshold counts item rows with a known gap. |

### Customer segments and the win-back assumption

The model calculates recency in days since the last qualifying purchase, using the latest order date as the reference. It applies the first matching rule below.

| Segment | Rule |
|---|---|
| Champions | Three or more orders and recency up to 180 days |
| Loyal | Two or more orders and recency up to 180 days |
| New / Recent | Recency up to 90 days |
| At Risk | Recency up to 365 days |
| Lost | All remaining customers |

The model assigns segments at refresh time. Date slicers do not rebuild each customer's lifetime history. The saved 11% win-back assumption multiplies the at-risk customer count and the segment's historical item revenue independently. The DAX fallback is 10% when no single rate is selected.

## Refresh with local CSV files

The original PBIX can display its saved data without the CSV files. Refreshing requires compatible CSVs. An unrelated Olist download can produce different results.

1. Work in a copy of the report. In **Transform data**, create a blank query named `DataFolder`. Paste [DataFolder.pq](../model/power-query/DataFolder.pq) into the Advanced Editor and set your directory with a trailing slash.
2. Open each matching query and use the corresponding [Power Query source](../model/power-query) in the Advanced Editor. The nine CSV expressions use `DataFolder` in place of the original local paths. The geolocation query is separate from the eight loaded CSV tables.
3. Check the expected headers, comma delimiters, Windows-1252 encoding and data types before applying changes. The orders query calculates delivery duration, delay and a nullable late flag. The order items query sorts by freight and price.
4. Choose **Close & Apply**. Verify filter relationships, date coverage and totals with the [snapshot checks](validation.md). A different dataset will change the results.

The code extracts document the model. The visual definitions and interactions remain in the original Power BI file.
