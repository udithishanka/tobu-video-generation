import time
from google import genai
from google.genai import types

client = genai.Client()

# Use cat.jpeg as the input image for video generation
prompt = """person in the image, saying "Hey Guys, Lets have party tonight!"."""
# prompt = "Person in the image saying, 'Mmm nalla Nutella irukku!. Super taste da! "

# Read the image file as bytes
with open("image6.jpg", "rb") as f:
    image_bytes = f.read()

# Try passing image data directly as a dict (similar to JavaScript example)
image_data = {
    "imageBytes": image_bytes,
    "mimeType": "image/jpg"
}

config = types.GenerateVideosConfig(
    person_generation="allow_adult"  # For image-to-video, use "allow_adult"
)

operation = client.models.generate_videos(
    model="veo-3.0-generate-001",
    prompt=prompt,
    image=image_data,
    # config =config
)

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)
    print(operation)

# Download the video.
video = operation.response.generated_videos[0]
client.files.download(file=video.video)
video.video.save("veo3_with_image_input.mp4")
print("Generated video saved to veo3_with_image_input.mp4")