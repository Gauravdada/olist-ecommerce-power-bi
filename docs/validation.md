# Reproduce the results

These checks use the embedded model of the original report, without refreshing sources or changing the file. Use a trusted copy of the report. The [SHA-256 checksum](report.sha256) identifies the exact snapshot.

## Python checks

From the repository root, using Python 3.12 and a virtual environment, run the following commands. Replace the last argument with the report path.

```shell
python -m pip install -r analysis/requirements.txt
python analysis/check_snapshot.py "C:/Reports/olistprojectfinal.pbix"
```

The script reads the saved tables locally. It checks customer counts and repeat flags against the customer summary, reconciles item revenue with customer spending, and compares every output row with [annual.csv](../analysis/annual.csv) and [delivery.csv](../analysis/delivery.csv). It prints aggregate results only. A mismatch raises an error.

## Power BI cross-check

In DAX query view, run the following against the original model to check the order and delivery breakdowns.

```dax
EVALUATE
SUMMARIZECOLUMNS(
    'Calendar'[Year],
    "Orders", [Total Orders],
    "Item revenue", [Total Revenue]
)
ORDER BY 'Calendar'[Year]

EVALUATE
SUMMARIZECOLUMNS(
    Orders[DelayBucket],
    "Repeat rate", [Repeat Rate (First Orders)],
    "Review score", [Avg Review Score]
)
ORDER BY Orders[DelayBucket]
```

Compare the rates as percentages. The CSV stores 13.8851 for a fraction of roughly 0.138851. The report combines two populations in the delivery visual. Only the repeat measure uses the first-order and observation-window filters.

The [DAX extract](../model/measures.dax) contains query-scoped measure definitions and a summary query. The snapshot figures were checked with Python against the imported tables. A native Power BI rendering and DAX-engine comparison are separate checks.
