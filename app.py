from chatbot import get_response

print("================================")
print("       MINI AI ASSISTANT")
print("================================")

print("Type 'bye' to end the conversation.")

while True:
    try:
        user_message = input("\nYou: ").strip()

        if not user_message:
            print("Bot: Please enter a message.")
            continue

        response = get_response(user_message)

        print("Bot:", response)

        if user_message.lower().strip() in ["bye", "goodbye", "exit"]:
            break

    except KeyboardInterrupt:
        print("\nBot: Chat ended.")
        break

print("Thank you for using Mini AI Assistant!")
