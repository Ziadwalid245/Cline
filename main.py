from ollama import chat
from pydantic import BaseModel, Field
from fetch_images import fetch_images


# response structure
class VocabItems(BaseModel):
    vocab_item: str = Field(description="The vocabulary item found in text.")
    definiton: str = Field(description="the dictionary definiton of the vocab item")
    in_context_definiton: str = Field(
        description="the defintion of the vocab item in context of the text or audio"
    )
    depictable: bool = Field(
        description="True only if an image is required to accurately convey menaing"
    )


class VocabAnalysis(BaseModel):
    items: list[VocabItems]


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


def show_vocab_items(items):
    print(f"found {len(items)}")
    for item in items:
        print(f"• {item.vocab_item}")
        print(f"    definition: {item.definiton}")
        print(f"    in context: {item.in_context_definiton}")
        print(f"    depictable: {item.depictable}")


# Change reading_text to be the text that the user inputs
analysis = get_blocking_vocab(student_level, reading_text)
show_vocab_items(analysis)
words_to_fetch = [item.vocab_item for item in analysis.items if item.depictable == True]
fetch_images(words_to_fetch)
