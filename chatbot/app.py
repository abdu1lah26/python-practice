from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

class ChatHistory:
    def __init__(self):
       self.messages = []

    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})

    def get_last_n(self, n):
        return self.messages[-n:]
    
    def get_by_role(self, role):
        return [mess for mess in self.messages if mess["role"] == role]    

    
    def clear(self):
        self.messages = []

    def conversationHistory(self):
        conversation = ""
        for msg in self.messages:
            if msg["role"] == "user":
                conversation += f"User:{msg['content']}\n"
            else :
                conversation += f"Assistant:{msg['content']}\n"

        conversation += "Assistant:"
        return conversation

chat = ChatHistory()    

while True:
    user_input = input("You: ")
    if user_input == "quit":
        break
    elif user_input == "history":
        print(chat.messages)
    elif user_input == "clear":
        chat.clear()
        print("History cleared")
    else:
        chat.add_message("user", user_input)
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=f"{chat.conversationHistory()}",
        )

        print(response.text)
        chat.add_message("assistant", response.text)