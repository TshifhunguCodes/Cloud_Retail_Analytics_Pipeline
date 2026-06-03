
from ingestion.generate_retail_data import generate_retail_data
from ingestion.s3_upload import upload_to_s3
from transform.retail_cleaning import clean_retail_data
from warehouse.load_warehouse import load_data_warehouse

def run_pipeline():
    print("Starting cloud retail pipeline...")

    raw_file = generate_retail_data()

    upload_to_s3(raw_file)

    cleaned_df = clean_retail_data(raw_file)

    load_data_warehouse(cleaned_df)

    print("Retail analytics pipeline completed.")


if __name__ == "__main__":
    run_pipeline()
