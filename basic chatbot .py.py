def basic_chatbot():
    print("Chatbot: Hello! I am a simple rule-based bot. (Type 'bye' to exit)")
    
    while True:
        # Get user input and normalize it (lowercase, strip whitespace)
        user_input = input("You: ").lower().strip()
        
        # Core if-elif logic block for predefined responses
        if user_input in ["bye", "goodbye", "exit"]:
            print("Chatbot: Goodbye! Have a great day.")
            break
        elif user_input in ["hello", "hi", "hey"]:
            print("Chatbot: Hi! How can I help you today?")
        elif user_input == "how are you" or user_input == "how are you?":
            print("Chatbot: I'm fine, thanks for asking! And you?")
        elif "thank" in user_input:
            print("Chatbot: You're very welcome!")
        else:
            print("Chatbot: I'm not sure how to respond to that. Try saying hello!")

if __name__ == "__main__":
    basic_chatbot()