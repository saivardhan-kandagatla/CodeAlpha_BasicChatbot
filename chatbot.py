def get_chatbot_response(user_input):
    """
    Returns the chatbot's response based on the user's input.
    Uses rule-based matching with if-elif-else statements.
    """
    # Normalize input: strip whitespace and convert to lowercase
    user_input = user_input.strip().lower()

    if user_input in ["hello", "hi", "hey", "greetings"]:
        return "Hi! How can I help you today?"
    
    elif user_input in ["how are you", "how are you doing", "how's it going"]:
        return "I'm doing well, thank you for asking! How are you?"
    
    elif user_input in ["fine", "good", "great", "i'm good", "i'm fine"]:
        return "That's wonderful to hear!"
    
    elif user_input in ["bad", "not good", "sad"]:
        return "I'm sorry to hear that. I hope your day gets better!"

    elif user_input in ["what is your name", "who are you", "what's your name"]:
        return "I am a simple rule-based chatbot created in Python."
    
    elif user_input in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a great day!"
        
    elif user_input in ["help", "commands"]:
        return (
            "Here are some things you can say to me:\n"
            " - 'hello'\n"
            " - 'how are you'\n"
            " - 'what is your name'\n"
            " - 'bye'"
        )
    
    else:
        return "I'm sorry, I don't quite understand that. Type 'help' to see what I can do!"


def start_chatbot():
    """
    Starts the chatbot interactive command-line interface.
    Uses a loop to continuously prompt for input until the user says goodbye.
    """
    print("=" * 50)
    print("            WELCOME TO THE BASIC CHATBOT            ")
    print("=" * 50)
    print("Type your message below. Type 'bye' or 'exit' to quit.")
    print("Type 'help' to see list of commands.")
    print("-" * 50)

    while True:
        try:
            # Input from user
            user_input = input("You: ")
            
            # Get response from the rule-based function
            response = get_chatbot_response(user_input)
            
            # Output response
            print(f"Chatbot: {response}")
            print("-" * 50)
            
            # Check if user wants to exit
            normalized_input = user_input.strip().lower()
            if normalized_input in ["bye", "goodbye", "exit", "quit"]:
                break
                
        except (KeyboardInterrupt, EOFError):
            print("\nChatbot: Goodbye! (Session interrupted)")
            print("-" * 50)
            break


if __name__ == "__main__":
    start_chatbot()
