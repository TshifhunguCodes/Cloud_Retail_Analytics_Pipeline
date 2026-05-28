
import pandas as pd

def clean_retail_data():

    df = pd.read_csv("data/retail_transactions.csv")

    df = df.drop_duplicates()

    df = df[df["sales_amount"] >= 0]

    df = df[df["quantity"] > 0]

    return df
