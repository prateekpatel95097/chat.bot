import random

# Predefined responses
responses = {
    "hello": ["Hello!", "Hi there!", "Hey! How can I help you?"],
    "how are you": ["I'm doing great!", "All good! What about you?", "Fantastic!"],
    "your name": ["I'm your AI Chatbot!", "You can call me ChatBot."],
    "bye": ["Goodbye!", "See you soon!", "Bye! Have a nice day!"]
}

# Function to process user input
def get_response(user_input):
    user_input = user_input.lower() 

    for key in responses:
        if key in user_input:       
            return random.choice(responses[key])

    return "Sorry, I didn't understand that."

# Chatbot loop
print("🤖 Chatbot is ready! Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "bye":
        print("Chatbot: Goodbye! 👋")
        break

    print("Chatbot:", get_response(user_input))