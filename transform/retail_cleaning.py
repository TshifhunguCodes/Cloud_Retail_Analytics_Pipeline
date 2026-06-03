
import pandas as pd
from pathlib import Path

def clean_retail_data(input_path="data/retail_transactions.csv", output_path="data/retail_transactions_clean.csv"):

    df = pd.read_csv(input_path)

    df = df.drop_duplicates()

    df = df[df["sales_amount"] >= 0]

    df = df[df["quantity"] > 0]

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)

    print(f"Cleaned retail dataset saved: {output_file}")
    return df


if __name__ == "__main__":
    clean_retail_data()
