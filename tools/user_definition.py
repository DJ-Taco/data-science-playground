import os

from dotenv import load_dotenv

from google.oauth2 import service_account
from google.cloud import storage

# Load environment variables from .env file
load_dotenv()
project_id = os.getenv('GCP_PROJECT_ID')
vertex_ai_project_id = os.getenv('VERTEX_AI_PROJECT_ID')
search_engine_id = os.getenv('SEARCH_ENGINE_ID')
bucket_name = os.getenv('GCP_BUCKET_NAME')
service_account_key = os.getenv('GCP_SERVICE_ACCOUNT_KEY')
credentials = service_account.Credentials.from_service_account_file(service_account_key)