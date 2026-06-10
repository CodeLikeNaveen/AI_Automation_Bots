from google import genai
from google.genai import types


client = genai.Client(api_key='AIzaSyDgBKM-iRLbghH9pXLweFnEMH1RMGF9t_k')

prompt = "Visit the site 'https://anjaliredhu18.netlify.app/' and tell about Anjali Redhu"

'''For our Model to get realtime Data we provide grounding(real-time) information'''
grounding_tool = types.Tool(
    google_search = types.GoogleSearch()
) 


response = client.models.generate_content(
    model='gemini-2.5-flash-lite',                              
    contents=prompt,
    config=types.GenerateContentConfig(
        tools=[grounding_tool]
    )
)

print("The response: \n",response.text)