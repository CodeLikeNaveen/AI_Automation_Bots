from google import genai
from google.genai import types


client = genai.Client(api_key='AIzaSyDgBKM-iRLbghH9pXLweFnEMH1RMGF9t_k')
model = 'gemini-2.5-flash'
chat = client.chats.create(model=model)


goal = "Book a ticket from London to New York"
print(f"Goal : {goal}")
modified_goal = f''' You are a virtual a agent expert in booking tickets. Your goal is {goal}
                    For know acknowledge the goal, going forward I will be asing you to create a plan and executes the plans
'''