
from faker import Faker
import pandas as pd
import random
from pathlib import Path

fake = Faker()

def generate_retail_data(output_path="data/retail_transactions.csv", rows=10000):
    data = []

    for i in range(rows):

        row = {
            "order_id": i,
            "customer_name": fake.name(),
            "country": fake.country(),
            "product": fake.word(),
            "quantity": random.randint(1, 10),
            "sales_amount": round(random.uniform(-50, 5000), 2)
        }

        data.append(row)

    df = pd.DataFrame(data)

    duplicates = df.sample(min(500, len(df)))
    df = pd.concat([df, duplicates])

    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_file, index=False)

    print(f"Retail dataset generated: {output_file}")
    return str(output_file)


if __name__ == "__main__":
    generate_retail_data()
