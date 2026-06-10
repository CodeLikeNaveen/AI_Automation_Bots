from google import genai
from google.genai import types
from pydantic import BaseModel # used for data validation and data models
import enum

class Grade(enum.Enum):
    A_PLUS = "a+"
    A = "a"
    B = "b"
    C = "c"
    D = "d"
    E = "e"

class Recipe(BaseModel):
    recipe_name: str
    ingredients: list[str]
    rating: Grade

client = genai.Client(api_key='AIzaSyDgBKM-iRLbghH9pXLweFnEMH1RMGF9t_k')

prompt = "List a few popular cookie recipes, and include the amounts of ingredients."


response = client.models.generate_content(
    model='gemini-2.5-flash-lite',                              
    contents=prompt,
    config={
        "response_mime_type":"application/json",
        "response_schema":list[Recipe]
    }
)

print("The response: \n",response.text)