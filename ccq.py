from pydantic import BaseModel
from ollama import chat


class CCQs(BaseModel):
    question: str
    expected_answer: str


class Generated_CCQs(BaseModel):
    ccqs: list[CCQs]


def generate_CCQs(word, in_context_definiton, student_level):
    response = chat(
        model="ccq-writer",
        messages=[
            {
                "role": "user",
                "content": f"Item: {word}\nMeaning here: {in_context_definiton}\nCEFR level: {student_level}\n\nWrite the CCQs.",
            }
        ],
        format=Generated_CCQs.model_json_schema(),
    )
    return Generated_CCQs.model_validate_json(response.message.content)


def build_ccq_words(items, student_level):
    results = {}
    for item in items:
        results[item.vocab_item] = generate_CCQs(
            word=item.vocab_item,
            student_level=student_level,
            in_context_definiton=item.in_context_definiton,
        )
    return results
