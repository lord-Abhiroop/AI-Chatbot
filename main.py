from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
print("welcome to the ai chatbot! type exit to quit.")
while True:
    user_input = input("You: ")
    if user_input.strip().lower() == "exit":
        print("\nGoodbye!")
        break
    if not user_input.strip().lower():
        continue
    print("Thinking...")
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful,direct,witty AI assistant.",
            },
            {"role": "user", "content": user_input},
        ],
    )
    ai_answer = completion.choices[0].message.content
    print(f"\nAI: {ai_answer}\n")
    print("-" * 50)
