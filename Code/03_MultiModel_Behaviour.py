from google import genai
from google.genai import types
from PIL import Image



client = genai.Client(api_key='AIzaSyABsqawIc5kkd8i3LIw7iKJatHj1i3Avto')

prompt = "Tell me about this image"    #input
image = Image.open('Images/Cat.jpg')

response = client.models.generate_content(
    model='gemini-2.5-flash-lite',                              
    contents=[image, prompt],                                            
    config=types.GenerateContentConfig(                         
        system_instruction = 'response should be within 10 words, be funny',
        temperature = 0.1
    )
)

print("The response: \n",response.text)