import time
from google import genai
from google.genai import types
# Initialize the Gemini API client
client = genai.Client()
# Define the text prompt for the video
prompt = """
A close-up of two people staring at a cryptic drawing on a wall, torchlight flickering
A man murmurs, 'This must be it. That's the secret code.'
The woman looks at him and whispers excitedly, 'What did you find?'
"""
# Start the video generation process
operation = client.models.generate_videos(
   model="veo-3.0-generate-preview",
   prompt=prompt,
)
# Poll the operation status until the video is ready
while not operation.done:
   print("Waiting for video generation to complete...")
   time.sleep(10)
   operation = client.operations.get(operation)
# Download and save the generated video
generated_video = operation.response.generated_videos[0]
client.files.download(file=generated_video.video)
generated_video.video.save("dialogue_example.mp4")
print("Generated video saved to dialogue_example.mp4")