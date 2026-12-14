
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types


# STEP 1: Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")


if not api_key:
    print("API key not found. Check your .env file.")

else:
    try:
        # STEP 2: Connect to Gemini
        client = genai.Client(api_key=api_key)

        # STEP 3: Create conversation memory
        chat_history = []

        print("==============================")
        print("    MINI AI ASSISTANT")
        print("==============================")
        print("Memory enabled!")
        print("Type 'exit' to end the chat.")

        # STEP 4: Start conversation
        while True:

            user_message = input("\nYou: ").strip()

            if not user_message:
                print("Please enter a message.")
                continue

            if user_message.lower() in ["exit", "bye", "quit"]:
                print("Gemini: Goodbye!")
                break

            # STEP 5: Store user message
            chat_history.append(
                types.Content(
                    role="user",
                    parts=[types.Part.from_text(text=user_message)]
                )
            )

            try:
                # STEP 6: Send complete conversation to Gemini
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=chat_history
                )

                # STEP 7: Store Gemini response
                chat_history.append(
                    types.Content(
                        role="model",
                        parts=[types.Part.from_text(text=response.text)]
                    )
                )

                # STEP 8: Display response
                print("\nGemini:", response.text)

            except Exception as error:
                # Remove the failed user message from history
                chat_history.pop()
                print("Something went wrong:", error)

    except Exception as error:
        print("Connection error:", error)
