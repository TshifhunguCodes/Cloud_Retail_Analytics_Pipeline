
from ingestion.s3_upload import upload_to_s3
from transform.retail_cleaning import clean_retail_data
from warehouse.load_warehouse import load_data_warehouse

print("Starting cloud retail pipeline...")

upload_to_s3()

cleaned_df = clean_retail_data()

load_data_warehouse(cleaned_df)

print("Retail analytics pipeline completed.")
