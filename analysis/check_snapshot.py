"""Recalculate aggregate checks from a trusted local PBIX. No network or row exports."""
from argparse import ArgumentParser
import csv
from pathlib import Path

import pandas as pd
from pbixray import PBIXRay


def summarize(read_table):
    orders = read_table('Orders')
    items = read_table('OrderItems')
    customers = read_table('Customers')[['customer_id', 'customer_unique_id']]
    segments = read_table('CustomerSummary')
    reviews = read_table('Reviews')[['order_id', 'review_score']]
    assert orders.order_id.is_unique and customers.customer_id.is_unique
    valid = orders.loc[~orders.order_status.isin(['canceled', 'unavailable'])]
    buyers = valid.customer_id.map(customers.set_index('customer_id').customer_unique_id)
    assert buyers.notna().all()
    frequency = buyers.value_counts()
    sales = items.loc[items.order_id.isin(valid.order_id)]
    revenue = sales.price.sum()
    assert abs(revenue - segments.Monetary.sum()) < .01, 'Segment revenue differs from item revenue'
    assert len(frequency) == len(segments) and (frequency > 1).sum() == (segments.Frequency > 1).sum()
    risk = segments.loc[segments.Segment == 'At Risk']
    print(f"Order dates: {orders.PurchaseDate.min():%Y-%m-%d} to {orders.PurchaseDate.max():%Y-%m-%d}")
    print(f"Orders: {len(valid):,} of {len(orders):,} | Customers: {len(frequency):,} | Repeat: {(frequency > 1).sum():,}")
    print(f"Item revenue: {revenue:,.2f} | Average order: {revenue/len(valid):,.2f}")
    print(f"On time: {1 - orders.IsLate.mean():.2%} | Repeat rate: {(frequency > 1).mean():.2%}")
    print(f"At risk: {len(risk):,} | Historical spend: {risk.Monetary.sum():,.2f}")
    cutoff = orders.PurchaseDate.max() - pd.DateOffset(months=12)
    first = orders.loc[(orders.IsFirstOrder == 1) & (orders.PurchaseDate <= cutoff)]
    print(f"First-order cutoff: {cutoff:%Y-%m-%d}")
    # Reviews use all orders, matching the different scope of Avg Review Score.
    review_bucket = reviews.order_id.map(orders.set_index('order_id').DelayBucket)
    scores = reviews.groupby(review_bucket).review_score
    rates = first.groupby('DelayBucket').CustomerRepeated
    rows = []
    for name, group in rates:
        score = scores.get_group(name)
        rows.append([name, len(group), int(group.sum()), f'{group.mean()*100:.4f}',
                     int(score.count()), f'{score.mean():.4f}'])
    yearly = []
    year = valid.set_index('order_id').PurchaseDate.dt.year
    spend = sales.groupby(sales.order_id.map(year)).price.sum()
    for y, count in year.value_counts().sort_index().items():
        dates = valid.loc[valid.PurchaseDate.dt.year == y, 'PurchaseDate']
        yearly.append([int(y), dates.min().date(), dates.max().date(), count, f'{spend[y]:.2f}'])
    return {
        'delivery.csv': [['delay_group', 'eligible_first_orders', 'repeat_flags', 'repeat_pct',
                           'all_order_reviews', 'avg_review_all_orders'], *rows],
        'annual.csv': [['year', 'first_purchase', 'last_purchase', 'orders', 'item_revenue'], *yearly],
    }


def check(tables):
    for name, rows in tables.items():
        with Path(__file__).with_name(name).open(encoding='utf-8', newline='') as f:
            actual = list(csv.reader(f))
        if actual != [list(map(str, row)) for row in rows]:
            raise ValueError(f'{name} differs from the supplied snapshot')
        print(f'{name} verified')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('pbix', type=Path)
    args = parser.parse_args()
    with PBIXRay(str(args.pbix)) as model:
        check(summarize(model.get_table))
