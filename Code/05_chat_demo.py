from google import genai
from google.genai import types

client = genai.Client(api_key='AIzaSyABsqawIc5kkd8i3LIw7iKJatHj1i3Avto')

print('chat starts here... type "endchat" to close')

userInput = input('User : ')

while userInput != 'endchat':
    systemOutput = client.models.generate_content(
        contents=userInput,
        model='gemini-2.5-flash-lite',
        config=types.GenerateContentConfig(
            system_instruction='Answer in 1 Line, within 50 characters'
        )
    )
    print("Bot :",systemOutput.text)
    userInput = input('User : ')

# But there is no chat history