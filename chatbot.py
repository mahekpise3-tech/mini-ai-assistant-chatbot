responses = {
    "greetings": ["hello", "hi", "hey", "hii", "greetings"],
    "your name": ["your name", "who are you"],
    "ai": ["what is ai", "what ai", "define ai", "artificial intelligence", "ai"],
    "python": ["what is python", "python meaning", "explain python", "python"],
    "bye": ["bye", "goodbye", "exit"]
} #--> identify user message

answers = {
    "greetings": "Hello! How can I help you?",
    "your name": "I am Mini AI Assistant.",
    "ai": "AI means Artificial Intelligence. It enables computers to perform intelligent tasks.",
    "python": "Python is a popular programming language.",
    "bye": "Goodbye! Have a nice day."
}


def get_response(user_message):

    message = user_message.lower().strip().strip("!?.,")

    words = message.split()

    for category in responses:

        for keyword in responses[category]:

            if " " in keyword:

                if keyword in message:
                    return answers[category]

            else:

                if keyword in words:
                    return answers[category]

    return "Sorry, I don't understand. Can you ask another question?"
