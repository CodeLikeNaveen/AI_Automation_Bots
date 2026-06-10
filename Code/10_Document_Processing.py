# online document processing

from google import genai
from google.genai import types
import httpx
import io # large file data

client = genai.Client(api_key='AIzaSyDgBKM-iRLbghH9pXLweFnEMH1RMGF9t_k')

# small size document
doc_url = 'https://ebooks.tirumala.org/downloads/The%20Bhagavad%20Gita.pdf'
doc_data = httpx.get(doc_url).content
pdf = types.Part.from_bytes(
    data=doc_data,
    mime_type='application/pdf'
)


# large size document
# doc_url = 'https://ebooksxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx.pdf'
# doc_data = io.BytesIO(httpx.get(doc_url).content)   # it will upload the file to server of gemini
# pdf = client.files.upload(
#     file=doc_data,
#     config={
#         'mime_type': 'application/pdf'
#     }
# )

prompt = 'Who is Shri Krishan?'


response = client.models.generate_content(
    model='gemini-2.5-flash-lite',                              
    contents=[pdf,prompt],
    config=types.GenerateContentConfig(
        system_instruction = "Answer within 200 words"
    )
)

print("The response: \n",response.text)