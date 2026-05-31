from google.oauth2 import service_account
from google.cloud import aiplatform

# 1. Path to your JSON key file
KEY_FILE_PATH = 'C:/Mahendran/key.json'

# 2. Load credentials
credentials = service_account.Credentials.from_service_account_file(KEY_FILE_PATH)

# 3. Initialize the Vertex AI client
aiplatform.init(
    project='gcp-daai-wega-dev',
    location='us-central1', # e.g., 'us-central1'
    credentials=credentials
)

# 4. Access your model/endpoint
# Example: Sending a prediction request to an existing endpoint
endpoint = aiplatform.Endpoint('projects/your-project-id/locations/us-central1/endpoints/your-endpoint-id')

# Data format depends on your specific model requirements
instances = [{"input_column": "sample_data_value"}]
prediction = endpoint.predict(instances=instances)

print(prediction)
