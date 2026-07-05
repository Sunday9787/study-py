from datetime import datetime
from pathlib import Path

from docx.shared import Mm

from docxtpl import DocxTemplate, InlineImage

doc = DocxTemplate(Path.cwd().joinpath("src/tpl.docx"))


def main():
    context = {
        "contract_no": "HT-2023-001",
        "party_a": "苹果公司",
        "party_b": "华为技术有限公司",
        "amount": "1,000,000",
        # docxtpl 支持使用过滤器，这里我们格式化一下日期
        "sign_date": datetime(2024, 5, 20).strftime("%Y年%m月%d日"),
        "logo": InlineImage(
            doc, str(Path.cwd().joinpath("public/image/ht9aLtovtSo.jpg")), width=Mm(50)
        ),
    }

    print("Generating document...")

    for key, value in context.items():
        print(f"{key}: {value}")

    doc.render(context)
    doc.save("generated_doc.docx")


if __name__ == "__main__":
    main()
