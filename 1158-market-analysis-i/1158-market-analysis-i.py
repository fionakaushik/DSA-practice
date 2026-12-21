import pandas as pd

def market_analysis(users: pd.DataFrame, orders: pd.DataFrame, items: pd.DataFrame) -> pd.DataFrame:

    orders_2019=orders[
        (orders["order_date"]>="2019-01-01")&(orders["order_date"]<"2020-01-01")
    ]

    counts=(
        orders_2019.groupby("buyer_id",as_index=False )["order_id"].count()
        .rename(columns={"order_id":"orders_in_2019"})

    )

    merged=pd.merge(
        users[["user_id", "join_date"]],
        counts,
        left_on="user_id",
        right_on="buyer_id",
        how="left",

    )

    merged["orders_in_2019"]=merged["orders_in_2019"].fillna(0).astype(int)
    return merged[["user_id","join_date","orders_in_2019"]].rename(
        columns={"user_id":"buyer_id"}
    )

    return merged