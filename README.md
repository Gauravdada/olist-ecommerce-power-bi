# Olist e-commerce sales and operations

**Gaurav Mashere** · Power BI Desktop · Power Query · DAX

How often do customers return after a late first delivery? I analysed **400,872 orders** and found that the repeat purchase rate was **13.89%** for on-time first deliveries and **5.04%** for those at least eight days late. I also built a win-back scenario to estimate how much revenue a retention campaign might recover.

[**Download the Power BI report**](https://github.com/Gauravdada/olist-ecommerce-power-bi/releases/download/v1.0.0/olistprojectfinal.pbix) · 140.2 MiB · [Release notes](https://github.com/Gauravdada/olist-ecommerce-power-bi/releases/tag/v1.0.0) · [Verify the file](docs/report.sha256)

## Sales and operations dashboard

![Power BI DashBoard showing the year and state filters, 11% win-back rate and eight KPI cards](assets/01-dashboard.webp)

On **DashBoard** (page 11), the year and state filters let you explore sales and delivery performance. With all states selected, the cards show **66.01M** in revenue, **401K** orders and **346K** customers. **95.72%** of orders with a known delivery outcome arrived on time, and **12.78%** of customers bought more than once.

The two dark cards on the right are estimates. With the win-back rate set to **11%**, the model projects **4,271** returning customers and **877K** in recovered revenue.

## Where revenue comes from

![Lower portion of DashBoard with seller cities, handovers, yearly sales, product categories and customer segments](assets/02-dashboard-charts.webp)

Scrolling down on the same page reveals the full set of charts. Three comparisons stand out.

- **Seller location.** Sellers in São Paulo generated **15.7M**, more than twice the **6.4M** from Campinas. The chart groups sales by the seller’s city, while the state filter refers to the customer.
- **Product category.** Bed, bath and table products led with **6.5M**, followed by watches and gifts at **5.1M**.
- **Customer history.** Customers now classified as **Lost** accounted for **53.03M (80.35%)** of historical revenue. This segment last purchased more than 365 days before the latest order date.

## Yearly performance

![Sandbox matrix with annual revenue, orders, on-time delivery, average review score and repeat rate for 2018 to 2026](assets/03-yearly-results.webp)

The **Sandbox** page (page 1) shows the exact figures behind the rounded dashboard cards. The total row gives **66,006,590.10** in revenue, **400,872** orders and an average review score of **4.41**.

Revenue grew **16.42%** from 2024 to 2025, the last two complete calendar years. The [annual results](analysis/annual.csv) end on **13 December 2026**.

**Why is the total repeat rate higher than any individual year?** A customer who places one order in 2024 and another in 2025 counts as a repeat customer across the full period. That customer made only one purchase within each year. Power BI recalculates the measure for the total row.

## Customer retention by cohort

![Cohort Matrix showing customer groups by first purchase month and repeat activity from month 0 to month 12](assets/04-cohort-matrix.webp)

On **Cohort Matrix** (page 3), each row groups customers by the month of their first purchase. The columns show months since that purchase. Read across the **January 2025** row to follow one group over time.

| Month | Calendar month | Share of the original group that purchased |
|---|---|---:|
| 0 | January 2025 | 100.00% |
| 1 | February 2025 | 0.90% |
| 3 | April 2025 | 3.98% |
| 12 | January 2026 | 0.49% |

Each cell counts activity in that particular month. A customer can skip February and return in April, so the percentage can rise between columns.

## Win-back scenario

![Power BI what if slider set to 20%, showing 39K at-risk customers, 7,765 projected returns and 2M displayed revenue](assets/05-win-back-scenario.webp)

On **what if slider** (page 5), I applied a **20%** recovery assumption to **38,823** at-risk customers and **7,969,157.16** in historical spending. The dashboard and this page show two settings of the same calculation.

| Power BI page | Assumed win-back rate | Customers won back | Revenue recovered on screen |
|---|---:|---:|---:|
| DashBoard | 11% | 4,271 | 877K |
| what if slider | 20% | 7,765 | 2M |

The 20% calculation gives **1,593,831.43**. The card rounds that amount to **2M** because it displays whole millions. The model assumes the same recovery rate for customers and spending. A campaign would need a controlled test to measure actual results.

## First delivery and repeat purchases

![First late delivery chart comparing the repeat rate bars with the average review score line across five delivery groups](assets/06-first-delivery.webp)

On **First late delivery** (page 14), the bars use the percentage scale on the left. The blue line uses the review score scale on the right.

| Delivery outcome | Eligible first orders | Repeat rate | Average review score |
|---|---:|---:|---:|
| On time | 272,615 | 13.89% | 4.51 |
| 1–3 days late | 6,163 | 9.05% | 3.27 |
| 4–7 days late | 3,559 | 5.54% | 2.38 |
| 8+ days late | 3,215 | 5.04% | 1.83 |
| Undelivered | 4,835 | 2.23% | 1.93 |

The gap of **8.85 percentage points** between on-time and 8+ days late is an association. Product mix, location and purchase date may also influence repeat buying.

The [delivery breakdown](analysis/delivery.csv) uses first orders placed by 13 December 2025, allowing at least one year to observe a return. The repeat flag uses the full available purchase history. The review score includes all reviewed orders in each delivery group.

**What I would test next.** Compare first deliveries within the same category, state and purchase month. Then pilot earlier carrier pickups with a group of sellers and measure repeat purchases over the same follow-up period for both groups.

## Explore the model

Open `olistprojectfinal.pbix` in Power BI Desktop and start with the saved data. The six screenshots above show the original report pages. Refreshing the report requires compatible source CSVs and updated file paths.

- [Model guide](docs/model.md) explains relationships, metric definitions and refresh steps.
- [44 DAX measures](model/measures.dax), [14 calculated columns](model/columns.md) and [7 calculated tables](model/tables.md) show how the metrics are calculated.
- [Power Query files](model/power-query) use a configurable source folder.
- [Page inventory](docs/report-pages.csv) lists the visuals and fields on all 21 report pages.
- [Validation instructions](docs/validation.md) explain how to reproduce the summary tables.

The findings describe this project dataset. The files follow Olist naming conventions, but the origin of the extended 2018–2026 series is unverified.
