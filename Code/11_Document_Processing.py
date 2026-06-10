# offline document processing

from google import genai
from google.genai import types
import pathlib


client = genai.Client(api_key='AIzaSyDgBKM-iRLbghH9pXLweFnEMH1RMGF9t_k')

filePath = pathlib.Path('The_Bhagavad_Gita.pdf')
doc_data = filePath.read_bytes()
pdf = types.Part.from_bytes(
    data=doc_data,
    mime_type='application/pdf'
)

prompt = 'Who is Shri Krishan?'

response = client.models.generate_content(
    model='gemini-2.5-flash-lite',                              
    contents=[pdf,prompt],
    config=types.GenerateContentConfig(
        system_instruction = "You are a Teacher, Answer within 100 words"
    )
)

print("The response: \n",response.text)