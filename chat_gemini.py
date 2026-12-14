import os
from dotenv import load_dotenv
from google import genai


# STEP 1: Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


# STEP 2: Check API key
if not api_key:
    print("API key not found. Check your .env file.")

else:

    try:
        # STEP 3: Connect to Gemini
        client = genai.Client(api_key=api_key)

        print("==============================")
        print("       MINI AI ASSISTANT")
        print("==============================")
        print("Type 'exit' to end the chat.")

        # STEP 4: Start conversation
        while True:

            user_message = input("\nYou: ").strip()

            # STEP 5: Check empty input
            if not user_message:
                print("Please enter a message.")
                continue

            # STEP 6: Check exit command
            if user_message.lower() in ["exit", "bye", "quit"]:
                print("Gemini: Goodbye! Have a nice day.")
                break

            # STEP 7: Send message to Gemini
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=user_message
                )

                # STEP 8: Display AI response
                print("\nGemini:", response.text)

            except Exception as error:
                print("Something went wrong:", error)

    except Exception as error:
        print("Connection error:", error)
