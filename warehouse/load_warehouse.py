
from sqlalchemy import create_engine
import os

def load_data_warehouse(df, table_name="retail_sales"):
    database_url = os.getenv("DATABASE_URL", "sqlite:///warehouse/retail_warehouse.db")

    engine = create_engine(database_url)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"Retail data loaded into warehouse table: {table_name}")
