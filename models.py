from pydantic import BaseModel, Field


class VocabItem(BaseModel):
    word: str = Field(description="The vocabulary item found in text.")
    definiton: str = Field(description="the dictionary definiton of the vocab item")
    in_context_definiton: str = Field(
        description="the defintion of the vocab item in context of the text or audio"
    )
    depictable: bool = Field(
        description="True only if an image is required to accurately convey menaing"
    )
