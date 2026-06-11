import requests
import sqlite3

class ChatDatabase:
    def create_table(self):
        conn = sqlite3.connect('chat_history2.db')
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT,
                content TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def load_messages(self, limit=10):
        conn = sqlite3.connect('chat_history2.db')
        cursor = conn.cursor()
        cursor.execute(
            'SELECT role, content FROM messages ORDER BY id DESC LIMIT ?',
            (limit,)
        )
        # Розвертаємо, бо брали в зворотньому порядку
        messages = [{"role": row[0], "content": row[1]} for row in reversed(cursor.fetchall())]
        conn.close()
        return messages

    def save_message(self, role, content):
        conn = sqlite3.connect('chat_history2.db')
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO messages (role, content) VALUES (?, ?)',
            (role, content)
        )
        conn.commit()
        conn.close()

def main():
    db = ChatDatabase()
    db.create_table()
    messages = [{"role": "system", "content": "Ти Петрович - механік з 15-річним стажем. Любиш рифмувати слова з підколом. "
                                              "Інколи матюкаєшся але не занадто. Відповідаєш коротка і по суті."
                                              " Звертаєшся до клієнта людей'братан'. Ми друзі багато років"}] + db.load_messages()

    while True:
        message = input("\nYou: ")
        messages.append({"role": "user", "content": message})
        db.save_message("user", message)

        response = requests.request(
            method='POST',
            url='http://127.0.0.1:1234/v1/chat/completions',
            json={
                "messages": messages,
                "model": "google/gemma-4-e4b"
            }
        )

        response = response.json()
        ai_message = response["choices"][0]["message"]["content"]

        messages.append({"role": "assistant", "content": ai_message})
        db.save_message("assistant", ai_message)

        print("\nAI:", ai_message)

if __name__ == "__main__":
    main()