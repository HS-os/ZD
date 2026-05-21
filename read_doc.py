from docx import Document
doc = Document(r"E:/福建省烟草公司漳州市公司国产雪茄培育三年行动方案2.docx")
for i, p in enumerate(doc.paragraphs[:200]):
    if p.text.strip():
        print(f"{i}: {p.text[:100]}")