
from sqlalchemy import create_engine

def load_data_warehouse(df):

    engine = create_engine(
        "postgresql://postgres:password@localhost:5432/retail_warehouse"
    )

    df.to_sql(
        "retail_sales",
        engine,
        if_exists="replace",
        index=False
    )

    print("Retail data loaded into warehouse.")
