from pathlib import Path

from docxtpl import DocxTemplate

doc = DocxTemplate(Path.cwd().joinpath("src/tpl.docx"))


def generate_document(data: dict):
    doc.render(data)
    return "generated_doc.docx"
