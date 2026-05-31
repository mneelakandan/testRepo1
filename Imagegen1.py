import vertexai
from vertexai.preview.vision_models import ImageGenerationModel
from google.oauth2 import service_account
from google.cloud import aiplatform
from google import genai
from google.genai.types import GenerateImagesConfig
from PIL import Image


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

vertexai.init(project="gcp-daai-wega-dev", location="us-central1")
model = ImageGenerationModel.from_pretrained("imagen-3.0-generate-001")

response = model.generate_images(
    #prompt="A cute cat sitting on a laptop in a cozy room",
    prompt="generate the dog",
    number_of_images=1,
)

response[0].save(location="c:/Mahendran/generated_image_dog.png")