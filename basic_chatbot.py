
# CodeAlpha Task 4 - Basic Chatbot

def chatbot():

    print("===================================")
    print("       WELCOME TO PYTHON CHATBOT")
    print("===================================")
    print("Type 'bye' to exit the chatbot.")

    while True:

        user = input("\nYou: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Bot: Hello! Welcome to Chatbot.")

        elif user == "how are you":
            print("Bot: I am fine, thank you!")

        elif user == "what is your name":
            print("Bot: My name is Python Chatbot.")

        elif user == "what can you do":
            print("Bot: I can answer your simple questions.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "thank you":
            print("Bot: You are welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day!")
            print("===================================")
            print("       CHATBOT SESSION ENDED")
            print("===================================")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()
