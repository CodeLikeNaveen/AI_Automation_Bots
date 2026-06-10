from google import genai
from google.genai import types


client = genai.Client(api_key='AIzaSyABsqawIc5kkd8i3LIw7iKJatHj1i3Avto')

# prompt = input("Enter your prompt : ")
prompt = "Who is viral Kholi?"


response = client.models.generate_content(
    model='gemini-2.5-flash-lite',                              # llm model to be used
    contents=prompt,                                            # input text
    config=types.GenerateContentConfig(                          # tell instruction to the llm
        system_instruction = 'Do not think about football, your response should be within 50 words',
        temperature = 2 # value 0-2   denotes creativity level
    )
)

print("The response: \n",response.text)