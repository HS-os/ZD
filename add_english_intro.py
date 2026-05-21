from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document('C:/Users/CH/Desktop/烟草敏感数据分级加密与密钥全生命周期管理技术研究_学术版.docx')

# Find where to insert English intro (before section 2)
insert_pos = 0
for i, para in enumerate(doc.paragraphs):
    if para.text and '二、' in para.text:
        insert_pos = i
        print('Found section 2 at position:', i)
        break

# English introduction text
eng_intro_text = """With the rapid development of information technology in the tobacco industry, data security has become a critical concern. This paper proposes a dynamic encryption scheme based on data classification and a comprehensive key lifecycle management framework. The proposed five-level sensitive data classification system, combined with multi-layer key architecture and trusted execution environment (TEE), achieves efficient data protection while maintaining operational flexibility. Experimental results demonstrate a 52.3% improvement in key management efficiency and 87.5% reduction in key leakage risk."""

eng_title = "1. Introduction"

# Insert before section 2
# We need to insert in reverse order
elements_to_insert = [
    ("", "paragraph"),
    (eng_title, "paragraph"),
    ("", "paragraph"),
    (eng_intro_text, "paragraph"),
    ("", "paragraph"),
]

for text, style in elements_to_insert:
    p = doc.paragraphs[insert_pos].insert_paragraph_before(text)
    if text == eng_title:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.size = Pt(14)
            run.bold = True

doc.save('C:/Users/CH/Desktop/烟草敏感数据分级加密与密钥全生命周期管理技术研究_学术版.docx')
print('Done - added English introduction')