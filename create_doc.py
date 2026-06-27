from docx import Document
from models import VocabItem

doc = Document()


def create_lesson_plan(
    items: list[VocabItem],
):
    doc.add_heading("Lesson Plan")
    ## Tables##
    table = doc.add_table(rows=1, cols=3)
    table.style = "Table Grid"

    table.cell(0, 0).text = "Word"
    table.cell(0, 1).text = "In Context Definition"
    table.cell(0, 2).text = "Definition"

    for item in items:
        row = table.add_row()
        row.cells[0].text = item.word
        row.cells[1].text = item.in_context_definiton
        row.cells[2].text = item.definiton
    doc.save("test.docx")
