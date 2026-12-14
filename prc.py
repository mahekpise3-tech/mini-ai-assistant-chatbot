import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
    
if not api_key:
    print("API Key is not found. Check your .env file.")
else:
    print("API Key is found.")
    try:
        client = genai.Client(api_key = api_key)
        chat_histroy=[]
        print("================================")
        print("       MINI AI ASSISTANT        ")
        print("================================")
        print("Memory enabled!")
        print("Type 'exit' to end the chat.")

        while True:
            user_message = input("\nYou: ").strip()

            if not user_message:
                print("Please enter a message.")
                continue

            if user_message.lower() in ["exit","bye","quit"]:
                print("Gemini: Goodbye!")
                break

            chat_histroy.append(
                types.Content(
                    role="user",
                    parts=[types.Part.from_text(text=user_message)]
                ) 
            )

            try:

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=chat_histroy
                )

                chat_histroy.append(
                                types.Content(
                                    role="model",
                                    parts=[types.Part.from_text(text=response.text)]
                                ) 
                )

                print("\n Gemini:", response.text)
                

            except Exception as error:
                chat_histroy.pop()
                print("Something went wrong",error)
            
    except Exception as error:
        print("Connection error",error)
   




                                        

        


