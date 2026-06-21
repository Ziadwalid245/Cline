import requests

# ---Configs----#
OLLAMA_URL = "http://localhost:11434/api/chat"

student_level = input("Student level:")

with open("./example_text.txt") as text:
    reading_text = text.read()


def ask_ai(reading_text, student_level):
    res = requests.post(
        OLLAMA_URL,
        json={
            "model": "WordsWorth",
            "messages": [
                {
                    "role": "user",
                    "content": f"CEFR level is {student_level}, \n Passage: {reading_text}",
                }
            ],
            "stream": False,
        },
    )
    res.raise_for_status()
    return res.json()["message"]["content"]


print(ask_ai(reading_text, student_level))
