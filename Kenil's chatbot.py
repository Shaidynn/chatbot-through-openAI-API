from openai import OpenAI

client = OpenAI(api_key="sk-project...")

def chat_with_gpt(prompt: str) -> str:
    resp = client.chat.completions.create(
        model="gpt-4o",  # valid current model
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )
    return resp.choices[0].message.content.strip()

if __name__ == "__main__":
    try:
        while True:
            user_input = input("You: ")
            if user_input.lower() in {"quit", "exit", "bye"}:
                print("Chatbot: Bye!")
                break
            print("Chatbot:", chat_with_gpt(user_input))
    except KeyboardInterrupt:
        print("\nChatbot: Bye!")
