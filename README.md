# Olist e-commerce sales and operations

**Gaurav Mashere** · Power BI Desktop · Power Query · DAX

How often do customers buy again after a late first delivery? This report connects order history, shipping deadlines and reviews to identify where a seller operations team could test improvements.

![Annual item revenue and repeat purchase rate by first delivery, calculated from the Power BI model](assets/overview.svg)

## What the data shows

**Repeat buying varied with delivery delays.** Among eligible first orders, the repeat rate was **13.89%** for on-time deliveries and **5.04%** for deliveries at least eight days late. That gap of **8.85 percentage points** warrants a closer look at products, locations and sellers before attributing it to delivery speed.

| First delivery | Eligible first orders | Repeat flags | Repeat rate |
|---|---:|---:|---:|
| On time | 272,615 | 37,853 | 13.89% |
| 1–3 days late | 6,163 | 558 | 9.05% |
| 4–7 days late | 3,559 | 197 | 5.54% |
| 8+ days late | 3,215 | 162 | 5.04% |

The report includes first orders placed by 13 December 2025, giving each at least a year of observation. It counts later purchases across the available history. The [delivery breakdown](analysis/delivery.csv) also includes undelivered orders and review scores.

**Revenue grew 16.42% from 2024 to 2025**, from 9.42 million to 10.97 million. These are the last two complete calendar years. The [annual results](analysis/annual.csv) cover purchases through 13 December 2026.

**The win-back scenario targets 38,823 customers** with 7.97 million in historical spending. At the saved 11% setting, the report estimates about 4,271 returning customers and 876,607 in recovered revenue. The calculation assumes the same recovery rate for customers and spending. Actual campaign results would require a controlled test.

## How to explore the report

[**Download the Power BI report**](https://github.com/Gauravdada/olist-ecommerce-power-bi/releases/download/v1.0.0/olistprojectfinal.pbix) · 140.2 MiB · [Release notes](https://github.com/Gauravdada/olist-ecommerce-power-bi/releases/tag/v1.0.0) · [Verify the file](docs/report.sha256)

Open a trusted copy of `olistprojectfinal.pbix` in Power BI Desktop. Start with the saved data before refreshing. The original report contains imported records and local source paths, so this repository keeps the binary separate from the code.

| Report page | What to try |
|---|---|
| **DashBoard** | Choose a year and customer state. Compare seller cities, product categories and customer segments. |
| **First late delivery** | Compare repeat purchase rates and review scores by delay. The score includes reviews for all orders in each group. |
| **seller late** | Compare carrier handover delays across seller cities. The missed-deadline measure requires 1,500 eligible item rows. |
| **Cohort Matrix** | Follow customers by first purchase month and months since acquisition. |
| **what if slider** | Change the assumed win-back rate and compare projected customers and revenue. |

**Next test.** Compare on-time and late first deliveries within the same category, state and purchase month. Pilot earlier carrier pickups with a subset of sellers, then compare repeat purchases over a fixed follow-up period.

## Explore the implementation

- [Model guide](docs/model.md) explains the relationships, metric definitions and refresh steps.
- [44 DAX measures](model/measures.dax), [14 calculated columns](model/columns.md) and [7 calculated tables](model/tables.md) preserve the report logic.
- [Power Query files](model/power-query) use one configurable source folder.
- [Page inventory](docs/report-pages.csv) maps all 21 report pages to their visuals and fields.
- [Validation instructions](docs/validation.md) show how to reproduce the two summary tables from the report.

The chart above is a static summary calculated from the embedded Power BI data. The analysis describes this project dataset only. The source files follow Olist naming conventions, but the origin of the extended 2018–2026 series is unverified.
