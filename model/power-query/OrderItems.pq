let
    Source = Csv.Document(File.Contents(DataFolder & "olist_order_items_dataset.csv"),[Delimiter=",", Columns=7, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"order_id", type text}, {"order_item_id", Int64.Type}, {"product_id", type text}, {"seller_id", type text}, {"shipping_limit_date", type datetime}, {"price", type number}, {"freight_value", type number}}),
    #"Sorted Rows" = Table.Sort(#"Changed Type",{{"freight_value", Order.Ascending}, {"price", Order.Descending}})
in
    #"Sorted Rows"
