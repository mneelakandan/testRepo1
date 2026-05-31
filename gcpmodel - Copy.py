import vertexai
from vertexai.generative_models import GenerativeModel, ChatSession

def chat_with_gemini():
    """Chat with Gemini using Vertex AI"""
    
    # Initialize
    vertexai.init(project="YOUR_PROJECT_ID", location="us-central1")
    
    # Load model
    model = GenerativeModel("gemini-1.5-pro")
    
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