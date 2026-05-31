from vertexai.preview.vision_models import ImageGenerationModel
import vertexai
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

#vertexai.init(project="gcp-practice-genai", location="us-central1")

generation_model = ImageGenerationModel.from_pretrained("imagen-4.0-fast-generate-001")

images = generation_model.generate_images(
    prompt="generate the dog",
    number_of_images=4,
    aspect_ratio="1:1",
    negative_prompt="",
    person_generation="allow_all",
    safety_filter_level="",
    add_watermark=True,
)
images[3].save(location="c:/Mahendran/generated_image_4dog.png")
#images.generate_images[0].image.save(output_file)
#print(f"Created output image using {len(images.generate_images[0].image.image_bytes)} bytes")