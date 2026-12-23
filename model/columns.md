# Calculated columns

Each expression belongs to a separate model object. These definitions use the table and column names in the original report.

## Orders[PurchaseDate]

```dax
DATE(YEAR(Orders[order_purchase_timestamp]), MONTH(Orders[order_purchase_timestamp]), DAY(Orders[order_purchase_timestamp]))
```

## Orders[DeliveredDate]

```dax
IF(
    ISBLANK(Orders[order_delivered_customer_date]),
    BLANK(),
    DATE(YEAR(Orders[order_delivered_customer_date]), MONTH(Orders[order_delivered_customer_date]), DAY(Orders[order_delivered_customer_date]))
)
```

## CustomerSummary[Recency]

```dax
DATEDIFF(CustomerSummary[LastOrder], MAX(Orders[PurchaseDate]), DAY)
```

## CustomerSummary[Segment]

```dax
SWITCH(TRUE(),
    CustomerSummary[Frequency] >= 3 && CustomerSummary[Recency] <= 180, "Champions",
    CustomerSummary[Frequency] >= 2 && CustomerSummary[Recency] <= 180, "Loyal",
    CustomerSummary[Recency] <= 90, "New / Recent",
    CustomerSummary[Recency] <= 365, "At Risk",
    "Lost"
)
```

## CustomerSummary[CohortMonth]

```dax
DATE(YEAR(CustomerSummary[FirstOrder]), MONTH(CustomerSummary[FirstOrder]), 1)
```

## Orders[DelayBucket]

```dax
SWITCH(TRUE(),
    ISBLANK(Orders[DelayDays]), "Not delivered",
    Orders[DelayDays] <= 0, "1. On time",
    Orders[DelayDays] <= 3, "2. Late 1-3 days",
    Orders[DelayDays] <= 7, "3. Late 4-7 days",
    "4. Late 8+ days")
```

## Orders[IsFirstOrder]

```dax
IF(Orders[PurchaseDate] = RELATED(CustomerSummary[FirstOrder]), 1, 0)
```

## Orders[CustomerRepeated]

```dax
IF(RELATED(CustomerSummary[Frequency]) > 1, 1, 0)
```

## StateNames[Region]

```dax
IF(StateNames[customer_state] IN {"AM","RR","AP","AC","PA","RO","TO","MA","PI","CE","RN","PB","PE","AL","SE","BA"}, "North / Northeast", "Rest of Brazil")
```

## Sellers[SellerLabel]

```dax
"Seller " & RIGHT(Sellers[seller_id], 5) & " (" & Sellers[seller_state] & ")"
```

## CustomerSummary[SegmentOrder]

```dax
SWITCH(TRUE(),
    CustomerSummary[Frequency] >= 3 && CustomerSummary[Recency] <= 180, 1,
    CustomerSummary[Frequency] >= 2 && CustomerSummary[Recency] <= 180, 2,
    CustomerSummary[Recency] <= 90, 3,
    CustomerSummary[Recency] <= 365, 4,
    5)
```

## OrderItems[ItemCategory]

```dax
COALESCE(RELATED(CategoryTranslation[product_category_name_english]), "Unknown")
```

## Orders[FirstCategory]

```dax
MAXX(FILTER(RELATEDTABLE(OrderItems), OrderItems[order_item_id] = 1), OrderItems[ItemCategory])
```

## OrderItems[HandoverGapDays]

```dax
DATEDIFF(OrderItems[shipping_limit_date], RELATED(Orders[order_delivered_carrier_date]), DAY)
```
