from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document('C:/Users/CH/Desktop/烟草敏感数据分级加密与密钥全生命周期管理技术研究_学术版.docx')

# Find position to insert new section 0 (before 1. Introduction)
insert_pos = 20
for i, para in enumerate(doc.paragraphs):
    if '1. Introduction' in para.text:
        insert_pos = i
        break

print('Insert position:', insert_pos)

# Text content
bg_text = '随着烟草行业信息化建设的深入推进，企业内部积累了海量的敏感数据资产，涵盖销售数据、品牌数据、客户数据、订单数据等商业核心机密。《全国烟草行业信息化工作管理办法》（国烟法[2003]457号）明确要求行业各单位建立完善的数据安全保护机制。然而，现有方案存在分级标准模糊、加密模式单一、密钥管理粗放等问题，亟需一套科学的数据分级与密钥管理方案。'

sig_text = '研究意义方面，本方案从理论和实践两个维度出发：理论层面提出"数据分级-密钥分层"创新架构，为行业数据安全保护提供研究范式；实践层面采用国密算法，符合国家密码管理局合规性要求，可直接应用于实际工作。'

innov_text = '本文创新点主要包括：（1）构建省市级烟草营销数据五级分类体系，建立定量化的六因子分级评估模型；（2）设计基于TEE的多层密钥保护架构，实现密钥安全存储与高效调用；（3）构建六阶段密钥全生命周期管理框架，覆盖密钥完整生命周期。'

# Insert in reverse order
p = doc.paragraphs[insert_pos].insert_paragraph_before('')
p = doc.paragraphs[insert_pos].insert_paragraph_before(innov_text)
p = doc.paragraphs[insert_pos].insert_paragraph_before(sig_text)
p = doc.paragraphs[insert_pos].insert_paragraph_before(bg_text)
p = doc.paragraphs[insert_pos].insert_paragraph_before('')

title_p = doc.paragraphs[insert_pos].insert_paragraph_before('0. 引言')
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in title_p.runs:
    run.font.size = Pt(14)
    run.bold = True

doc.save('C:/Users/CH/Desktop/烟草敏感数据分级加密与密钥全生命周期管理技术研究_学术版.docx')
print('Done - added section 0')