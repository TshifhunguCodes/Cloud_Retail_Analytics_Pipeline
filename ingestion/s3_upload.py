
import boto3

def upload_to_s3():

    s3 = boto3.client("s3")

    bucket_name = "your-bucket-name"

    file_path = "data/retail_transactions.csv"

    s3.upload_file(
        file_path,
        bucket_name,
        "retail_transactions.csv"
    )

    print("File uploaded to AWS S3.")
