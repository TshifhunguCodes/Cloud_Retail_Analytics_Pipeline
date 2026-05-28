
from faker import Faker
import pandas as pd
import random

fake = Faker()

data = []

for i in range(100000):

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

duplicates = df.sample(5000)
df = pd.concat([df, duplicates])

df.to_csv("data/retail_transactions.csv", index=False)

print("Retail dataset generated.")
