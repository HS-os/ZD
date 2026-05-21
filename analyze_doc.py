from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document('E:/福建省烟草公司漳州市公司国产雪茄培育三年行动方案2.docx')

# 分析现有结构
print('文档结构分析：')
sections = []
for i, para in enumerate(doc.paragraphs):
    text = para.text.strip()
    if text and (text.startswith('一、') or text.startswith('二、') or text.startswith('三、') or
                 text.startswith('四、') or text.startswith('五、') or text.startswith('六、') or
                 text.startswith('（一）') or text.startswith('（二）') or text.startswith('（三）') or
                 text.startswith('（四）') or text.startswith('（五）') or text.startswith('（六）')):
        sections.append((i, text))
        print(f'{i}: {text}')

print(f'\n总段落数: {len(doc.paragraphs)}')
print(f'主要章节数: {len(sections)}')