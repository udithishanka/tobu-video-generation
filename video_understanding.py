from google import genai

client = genai.Client()

myfile = client.files.upload(file="veo3_with_image_input.mp4")

response = client.models.generate_content(
    model="gemini-2.5-flash", contents=[myfile, "Explain what is happening in the video?"]
)

print(response.text)