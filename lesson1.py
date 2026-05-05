import requests
import sqlite3

def main():
    messages = []
    while True:
        user_message = input("\nyou: ")
        messages.append({"role": "user", "content": user_message})
        response = requests.request(
            "POST",
            "http://127.0.0.1:1234/v1/chat/completions",
            json= {
                "model": "google/gemma-4-e4b",
                "messages": messages # передача списку на сервер
            }
        )
        ai_message = response.json()["choices"][0]["message"]["content"]
        messages.append({"role": "assistant", "content": ai_message})
        print("\nai: " + ai_message)

if __name__ == "__main__":
    main()
