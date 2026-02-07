# OPaNet Chatbot Implementation

class ChatBot:
    def __init__(self):
        self.context = ""

    def respond(self, user_input):
        # Simple response logic for demonstration
        if "hello" in user_input.lower():
            return "Hello! How can I assist you today?"
        else:
            return "I'm sorry, I don't understand that."

    def chat(self):
        print("Welcome to OPaNet Chatbot!")
        while True:
            user_input = input("You: ")
            response = self.respond(user_input)
            print(f"Bot: {response}")
            if user_input.lower() in ["exit", "quit"]:
                break

if __name__ == '__main__':
    bot = ChatBot()
    bot.chat()