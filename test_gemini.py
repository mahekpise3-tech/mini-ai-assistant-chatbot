import os
from dotenv import load_dotenv
from google import genai

# Step 1: Load environment variables
load_dotenv()

# Step 2: Read API key
api_key = os.getenv("GEMINI_API_KEY")

# Step 3: Check API key
if not api_key:
    print("API key not found. Check your .env file.")

else:
    try:
        # Step 4: Connect to Gemini
        client = genai.Client(api_key=api_key)

        # Step 5: Send prompt to AI
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Explain Artificial Intelligence in simple English."
        )

        # Step 6: Display AI response
        print("\nGemini:", response.text)

    except Exception as error:
        print("Something went wrong:", error)


#cd mini_chatgpt_agent , python test_gemini.py