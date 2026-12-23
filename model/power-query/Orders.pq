let
    Source = Csv.Document(File.Contents(DataFolder & "olist_orders_dataset.csv"),[Delimiter=",", Columns=8, Encoding=1252, QuoteStyle=QuoteStyle.None]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",{{"order_id", type text}, {"customer_id", type text}, {"order_status", type text}, {"order_purchase_timestamp", type datetime}, {"order_approved_at", type datetime}, {"order_delivered_carrier_date", type datetime}, {"order_delivered_customer_date", type datetime}, {"order_estimated_delivery_date", type datetime}}),
    #"Added Custom" = Table.AddColumn(#"Changed Type", "Custom", each Duration.Days(Date.From([order_delivered_customer_date]) - Date.From([order_purchase_timestamp]))),
    #"Renamed Columns" = Table.RenameColumns(#"Added Custom",{{"Custom", "DeliveryDays"}}),
    #"Added Custom1" = Table.AddColumn(#"Renamed Columns", "DelayDays", each Duration.Days(Date.From([order_delivered_customer_date]) - Date.From([order_estimated_delivery_date]))),
    #"Added Custom2" = Table.AddColumn(#"Added Custom1", "IsLate", each if [DelayDays] = null then null else if [DelayDays] > 0 then 1 else 0),
    #"Changed Type1" = Table.TransformColumnTypes(#"Added Custom2",{{"DeliveryDays", Int64.Type}, {"DelayDays", Int64.Type}, {"IsLate", Int64.Type}})
in
    #"Changed Type1"
