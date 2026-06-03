
import os

def upload_to_s3(file_path="data/retail_transactions.csv"):
    bucket_name = os.getenv("S3_BUCKET_NAME")

    if not bucket_name:
        print("S3_BUCKET_NAME is not set. Skipping S3 upload.")
        return

    import boto3

    s3 = boto3.client("s3")
    s3.upload_file(
        file_path,
        bucket_name,
        os.path.basename(file_path)
    )

    print("File uploaded to AWS S3.")
