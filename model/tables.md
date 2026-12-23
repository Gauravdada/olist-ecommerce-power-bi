# Calculated tables

Each expression belongs to a separate model object. These definitions use the table and column names in the original report.

## Calendar

```dax
ADDCOLUMNS(
    CALENDAR(DATE(2018,1,1), DATE(2026,12,31)),
    "Year", YEAR([Date]),
    "Quarter", "Q" & QUARTER([Date]),
    "MonthNo", MONTH([Date]),
    "Month", FORMAT([Date], "MMM"),
    "YearMonth", FORMAT([Date], "YYYY-MM"),
    "YearMonthNo", YEAR([Date]) * 100 + MONTH([Date]),
    "DayName", FORMAT([Date], "ddd"),
    "WeekdayNo", WEEKDAY([Date], 2)
)
```

## CustomerSummary

```dax
SUMMARIZECOLUMNS(
    Customers[customer_unique_id],
    FILTER(ALL(Orders[order_status]), NOT Orders[order_status] IN {"canceled", "unavailable"}),
    "FirstOrder", MIN(Orders[PurchaseDate]),
    "LastOrder", MAX(Orders[PurchaseDate]),
    "Frequency", DISTINCTCOUNT(Orders[order_id]),
    "Monetary", SUM(OrderItems[price])
)
```

## MonthOffset

```dax
SELECTCOLUMNS(GENERATESERIES(0, 12, 1), "Offset", [Value])
```

## Win-back Rate

```dax
GENERATESERIES(0, 0.3, 0.01)
```

## StateNames

```dax
DATATABLE(
    "customer_state", STRING,
    "State Name", STRING,
    {
        {"SP","São Paulo"}, {"RJ","Rio de Janeiro"}, {"MG","Minas Gerais"},
        {"RS","Rio Grande do Sul"}, {"PR","Paraná"}, {"SC","Santa Catarina"},
        {"BA","Bahia"}, {"DF","Distrito Federal"}, {"GO","Goiás"},
        {"ES","Espírito Santo"}, {"PE","Pernambuco"}, {"CE","Ceará"},
        {"PA","Pará"}, {"MT","Mato Grosso"}, {"MA","Maranhão"},
        {"MS","Mato Grosso do Sul"}, {"PB","Paraíba"}, {"PI","Piauí"},
        {"RN","Rio Grande do Norte"}, {"AL","Alagoas"}, {"SE","Sergipe"},
        {"TO","Tocantins"}, {"RO","Rondônia"}, {"AM","Amazonas"},
        {"AC","Acre"}, {"AP","Amapá"}, {"RR","Roraima"}
    }
)
```

## FunnelStages

```dax
DATATABLE(
    "Stage", STRING,
    "StageNo", INTEGER,
    { {"1. Bought at least once", 1}, {"2. Bought 2 or more times", 2}, {"3. Bought 3 or more times", 3} }
)
```

## Table1

```dax
Row("Column", BLANK())
```
