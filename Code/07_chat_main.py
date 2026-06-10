from google import genai
from google.genai import types

client = genai.Client(api_key='AIzaSyABsqawIc5kkd8i3LIw7iKJatHj1i3Avto')
chat = client.chats.create(model='gemini-2.5-flash-lite')

print('chat starts here... type "endchat" to close')

userInput = input('User : ')

while userInput != 'endchat':
    systemOutput = chat.send_message(userInput)
    print("Bot :",systemOutput.text)
    userInput = input('User : ')

print('Chat History:\n')
for message in chat.get_history():
    print(f"Role - {message.role}\n {message.parts[0].text}")