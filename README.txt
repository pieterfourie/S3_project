🪣 Boto3 S3 Utilities

A simple Python project with three scripts to create, upload, and destroy Amazon S3 buckets using boto3.

1️⃣ Configure AWS CLI

Before running any script, configure your AWS credentials:

aws configure


Enter your:

AWS Access Key ID

AWS Secret Access Key

Default region (e.g. af-south-1)

Output format (e.g. json)

Check that your credentials work:

aws sts get-caller-identity

2️⃣ Environment Setup
# Create and activate virtual environment
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows
.\.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt


requirements.txt

boto3>=1.34

3️⃣ Run the scripts
🧱 Create a bucket

Creates a new S3 bucket in your selected region.

python create_bucket.py my-unique-bucket-name --region af-south-1


If you skip --region, the default region from your AWS configuration is used.

📂 Upload a folder

Uploads all files from a local folder into the specified bucket.

python upload_folder.py my-unique-bucket-name .\upload_folder


Example:
python upload_folder.py faasen1-bucket-uploads .\upload_folder

💣 Destroy the bucket (careful!)

Empties and deletes the entire S3 bucket.

python destroy_bucket.py my-unique-bucket-name


Example:
python destroy_bucket.py faasen1-bucket-uploads

Use this only when you’re finished — this action is permanent and removes all objects.

📝 Notes

Bucket names must be:

Globally unique

All lowercase

DNS-compatible

If no region is specified, AWS uses your configured default region.
For us-east-1, no CreateBucketConfiguration is required (your script handles this automatically).

If you have multiple AWS profiles:

AWS_PROFILE=myprofile python create_bucket.py my-bucket --region eu-north-1