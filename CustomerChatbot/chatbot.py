def chatbot_response(user_input):
    # Convert input to lowercase to make it case-insensitive
    user_input = user_input.lower()
    
    # Define rules
    responses = {
        "hello": "Hi there!",
        "how are you": "I am good ,how can i help you ",
        "price": "Our basic plan starts at $10/month. Would you like more details?",
        "help": "I'm here to help! You can ask me about our pricing or hours.",
        "bye": "Goodbye! Have a great day!"
    }
    
    # Return response if found, else a default one
    return responses.get(user_input, "I'm sorry, I don't understand that. Could you rephrase?")

# Main loop to keep the bot running
print("Chatbot: Hello! Type 'bye' to exit.")
while True:
    user_text = input("You: ")
    if user_text.lower() == "bye":
        print("Chatbot: Goodbye!")
        break
    print("Chatbot:", chatbot_response(user_text))