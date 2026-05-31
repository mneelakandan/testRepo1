"""
Generate music using Lyria 3 on Google Cloud Vertex AI.

Prerequisites:
1. Install dependencies:
   pip install google-cloud-aiplatform

2. Authenticate with Google Cloud:
   gcloud auth application-default login

3. Enable Vertex AI API in your GCP project.
"""

from google.cloud import aiplatform
import os

# ---------------------------
# CONFIGURATION
# ---------------------------
PROJECT_ID = "your-gcp-project-id"  # Replace with your GCP project ID
LOCATION = "us-central1"            # Lyria is available in limited regions
MODEL_NAME = "lyria-3-pro-preview"  # Lyria 3 model
OUTPUT_FILE = "generated_music.wav" # Output file name

# ---------------------------
# INITIALIZE VERTEX AI
# ---------------------------
aiplatform.init(project=PROJECT_ID, location=LOCATION)

# ---------------------------
# CREATE MODEL INSTANCE
# ---------------------------
model = aiplatform.models.TextGenerationModel.from_pretrained(MODEL_NAME)

# ---------------------------
# GENERATE MUSIC
# ---------------------------
try:
    prompt = """
    Create an upbeat electronic dance track with a catchy melody,
    120 BPM, 2 minutes long, with a strong bassline and synth layers.
    """

    # Send request to Lyria
    response = model.predict(
        prompt=prompt,
        temperature=0.7,  # Creativity level
        max_output_tokens=8192  # Large enough for music data
    )

    # The response contains base64-encoded audio data
    if hasattr(response, "predictions") and response.predictions:
        audio_base64 = response.predictions[0].get("audio", None)
        if audio_base64:
            import base64
            audio_bytes = base64.b64decode(audio_base64)

            # Save to file
            with open(OUTPUT_FILE, "wb") as f:
                f.write(audio_bytes)

            print(f"✅ Music generated and saved to {OUTPUT_FILE}")
        else:
            print("⚠ No audio data found in the response.")
    else:
        print("⚠ No predictions returned from the model.")

except Exception as e:
    print(f"❌ Error generating music: {e}")