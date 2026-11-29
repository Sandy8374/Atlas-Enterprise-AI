# Atlas-Enterprise-AI

### Create Virtual Env
python -m venv atlas-entreprise-ai

atlas-entreprise-ai\Scripts\activate.bat


### Install all dependencies
pip install -r requirements.txt

### Create Project Folder Structure 
create_structure.py

### AWS Setup
Create IAM role/user and give access to AmazonS3FilesFullAccess , But for project AdministratorAccess and Create Access Key , AWS_REGION and mention in .env 
BEDROCK_EMBED_MODEL = amazon.titan-embed-text-v2:0
BEDROCK_CHAT_MODEL = amazon.nova-lite-v1:0
EMBED_DIM = 1024

Create a s3 Bucket and EDIT CORS in permissions
[
    {
        "AllowedHeaders" : ["*"],
        "AllowedMethods" : ["PUT"],
        "AllowedOrigins" : [
            "https://127.0.0.1:8000",
            "https://localhost:8000"
            ],
        "ExposedHeaders" : ["ETag"],
        "MaxAgeSeconds" : 3000
    }
    ]

S3_BUCKET = atlas-project-thimancherla-bucket

Pinecone Create ACCOUNT , and api key and other details add in .env

Setup POSTgreSQL in render 

