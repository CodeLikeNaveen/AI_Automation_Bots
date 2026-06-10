from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

prompt = input("Enter your prompt : ")


response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)

print("The response: \n",response.text)