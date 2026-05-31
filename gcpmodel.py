import vertexai
from vertexai.generative_models import GenerativeModel, ChatSession
from google.oauth2 import service_account
from google.cloud import aiplatform

def chat_with_gemini():
    """Chat with Gemini using Vertex AI"""
    
    # Initialize
    vertexai.init(project="YOUR_PROJECT_ID", location="us-central1")
    
    # 1. Path to your JSON key file
    KEY_FILE_PATH = 'C:/Mahendran/key.json'

    # 2. Load credentials
    credentials = service_account.Credentials.from_service_account_file(KEY_FILE_PATH)

    # 3. Initialize the Vertex AI client
    aiplatform.init(
        project='gcp-daai-wega-dev',
        location='global', # e.g., 'us-central1'
        credentials=credentials
    )
    
    # Load model
    model = GenerativeModel("gemini-2.5-pro")
    
    # Start chat
    chat = model.start_chat()
    
    # Send message
    response = chat.send_message("What is Google Cloud Platform?")
    print(f"Gemini: {response.text}")
    
    # Continue conversation
    response = chat.send_message("Tell me more about Vertex AI")
    print(f"Gemini: {response.text}")

if __name__ == "__main__":
    chat_with_gemini()