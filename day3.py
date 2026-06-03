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

class Conversation:
    def __init__(self):
        self.history = ChatHistory()

    def send(self, message):
        self.history.add_message("user", message)
        self.history.add_message("assistant", f"I am a bot, I received: {message}")

    def show_last(self, n):
        return self.history.get_last_n(n)
    
    def reset(self):
        self.history.clear()    

conv = Conversation()
conv.send("Hello")
conv.send("What is LangChain?")
conv.send("How does RAG work?")
conv.send("Thanks bye")

print(conv.show_last(5))
conv.reset()
print(conv.show_last(2))        
