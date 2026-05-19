import os
import requests
client = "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"

messages = [
    {"role": "system", "content": "You are Iris, a helpful AI assistant."}
]

def completion(message):
    global messages
    messages.append({"role": "user", "content": message})

    chat_completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages,
    )

    reply = chat_completion.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print(f"Iris: {reply}")

if __name__ == "__main__":
    user_question = input("Iris: Hi this is Iris at your service. How can I help you today? ")
    completion(user_question)

