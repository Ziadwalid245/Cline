from ollama import chat
from create_doc import create_lesson_plan
from fetch_images import fetch_images
from models import VocabItem
from pydantic import BaseModel


class VocabAnalysis(BaseModel):
    items: list[VocabItem]


student_level = input("Student level:")

with open("./example_text.txt") as text:
    reading_text = text.read()


def get_blocking_vocab(student_level: str, text: str):
    response = chat(
        model="WordsWorth",
        messages=[
            {
                "role": "user",
                "content": f"CEFR level is {student_level}\n\nPassage:\n{reading_text}",
            }
        ],
        format=VocabAnalysis.model_json_schema(),
    )
    return VocabAnalysis.model_validate_json(response.message.content)


def show_vocab_items(items: list[VocabItem]):
    print(f"found {len(items)}")
    for item in items:
        print(f"• {item.word}")
        print(f"    definition: {item.definiton}")
        print(f"    in context: {item.in_context_definiton}")
        print(f"    depictable: {item.depictable}")


# Change reading_text to be the text that the user inputs
analysis = get_blocking_vocab(student_level, reading_text)
create_lesson_plan(analysis.items)
words_to_fetch = [item.word for item in analysis.items if item.depictable == True]
fetch_images(words_to_fetch)
