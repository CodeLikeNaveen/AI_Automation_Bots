from google import genai
from google.genai import types

client = genai.Client(api_key='AIzaSyABsqawIc5kkd8i3LIw7iKJatHj1i3Avto')

print('chat starts here... type "endchat" to close')

userInput = input('User : ')
chat = []

while userInput != 'endchat':
    chat.append("User : "+userInput)
    systemOutput = client.models.generate_content(
        contents=chat,
        model='gemini-2.5-flash-lite',
        config=types.GenerateContentConfig(
            system_instruction='Answer in 1 Line, within 50 characters'
        )
    )
    chat.append("Bot : " + systemOutput.text)
    print("Bot :",systemOutput.text)
    userInput = input('User : ')