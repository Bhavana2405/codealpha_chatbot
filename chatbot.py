from datetime import datetime
import random

def chatbot():

    print("Simple Chatbot")
    print("Type 'bye' to exit.\n")

    greetings = ["Hi!", "Hello!", "Hey!"]

    while True:

        user_input = input("You: ").lower()

        if user_input in ["hello", "hi", "hey"]:
            print("Bot:", random.choice(greetings))

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user_input == "time":
            current_time = datetime.now().strftime("%H:%M:%S")
            print("Bot: Current time is", current_time)

        elif user_input == "date":
            current_date = datetime.now().strftime("%d-%m-%Y")
            print("Bot: Today's date is", current_date)

        elif user_input == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand.")

chatbot()