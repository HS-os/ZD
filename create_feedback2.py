import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side

wb = openpyxl.Workbook()
ws = wb.active
ws.title = '0513'

# 标题
ws.merge_cells('A1:B1')
ws['A1'] = '云霄策略反馈'
ws['A1'].font = Font(size=16, bold=True)
ws['A1'].alignment = Alignment(horizontal='center')

ws.merge_cells('A2:B2')
ws['A2'] = '反馈周期：2026年5月11日-2026年5月15日'
ws['A2'].alignment = Alignment(horizontal='center')

# 表头
headers = ['项目', '反馈内容']
for i, h in enumerate(headers, 1):
    cell = ws.cell(row=4, column=i)
    cell.value = h
    cell.font = Font(bold=True)
    cell.border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

# 内容数据
data = [
    ('市场异动情况反馈', '''1. 本周高档烟市场价格出现分化态势。利群（阳光尊中支）市场价格持续走低至280元/条，环比上周下跌8元；钻石（细支荷花）价格也出现松动，报价330元/条，环比跌15元。但与此同时，七匹狼（古田金中支）市场价格保持坚挺，需求稳定。

2. 主流普一类烟动销加快。五一假期结束后，消费者库存消化明显，七匹狼（蓝）、七匹狼（软红）、利群（新版）等品规出现阶段性补货需求，部分零售户反映库存偏紧。

3. 细支烟消费趋势上升。从市场监测来看，消费者对细支烟的接受度持续提升，特别是云霄市场，黄山（黑马细支）、七匹狼（银细支）等新品动销较好。'''),

    ('上次策略执行反馈', '''1. 关于上周提出的"高价位烟品规轮投"建议已被采纳。本周高价位投放品规有所调整，减少了部分上周品规的投放量，开始轮换其他品规。但整体投放量仍保持相对稳定，建议继续保持轮投节奏。

2. 关于芙蓉王（硬）T+X差异化增投建议已落地实施。从本周数据看，芙蓉王（硬）投放档位已扩展至16-30档，云霄地区增投效果明显，订足率高于全市平均水平。建议下周继续维持增量投放。

3. 关于雪茄货源建议，部分被采纳。本周长城系列雪茄有所增加，但仍以常规品规为主，中高端品规偏少。建议下阶段持续优化。'''),

    ('下次策略投放建议1', '''1. 针对本周新纳入T+kX策略的黄山（黑马细支），建议云霄市场密切关注其市场表现。该品规本周首次在南靖试点，云霄暂无覆盖。考虑到云霄市场细支烟消费趋势上升，建议将黄山（黑马细支）纳入云霄T+kX投放范围，优先针对20档以上客户试投放。

2. 七匹狼（银细支）本周纳入T+kX策略但未限定区域。建议明确其投放区域，结合云霄市场实际情况，可考虑在云霄城区及重点乡镇进行差异化投放。'''),

    ('下次策略投放建议2', '''3. 针对七匹狼（软灰）高订足率品规，本周在云霄、诏安、东山三地实施"订足率>90%加量"策略。建议云霄市场密切关注该品规的订足率变化，若持续高于90%，可考虑适当扩大投放范围至平和、南靖等相邻市场，进一步消化库存。

4. 七匹狼（锋芒）本周同样实施高订足率增量策略（>90%加量）。从五一假期销售情况看，该品规在城区市场表现良好，建议关注云霄城区的销售数据，若订足率达标，可适度扩大增量。'''),

    ('下次策略投放建议3', '''5. 芙蓉王（硬）增投策略效果初显，建议继续维持。下周可将增投范围适度扩大至14-30档客户，进一步释放需求。同时关注芙蓉王（硬细支）的市场反馈，必要时纳入增投范围。

6. 鉴于七匹狼（红）本周新纳入T+kX策略，且覆盖云霄等6个市场，该品规作为普一类主打品规，建议云霄市场给予关注。根据本周市场反馈，若动销良好，可考虑下周适度增量。'''),

    ('下次策略投放建议4', '''7. 雪茄市场方面，上周反馈"雪茄品种不够丰富"的问题仍未有效解决。建议在下周货源投放中，多关注国产高端雪茄的引进，特别是长城（益川老坊3）、长城（维佳金字塔）等品规，满足本地高端消费者需求。

8. 结合近期市场消费结构下移的特点，建议关注普一类品规的货源储备。七匹狼（纯境）、七匹狼（纯雅）等品规近期动销加快，可考虑适当增加投放量。'''),
]

# 写入数据
for i, (item, content) in enumerate(data, 5):
    ws.cell(row=i, column=1, value=item)
    ws.cell(row=i, column=2, value=content)
    ws.cell(row=i, column=1).font = Font(bold=True)
    # 设置单元格边框
    for col in [1, 2]:
        ws.cell(row=i, column=col).border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
    # 设置列宽
    ws.column_dimensions['A'].width = 20
    ws.column_dimensions['B'].width = 80
    # 设置内容换行
    ws.cell(row=i, column=2).alignment = Alignment(wrap_text=True)

# 保存
wb.save('C:/Users/CH/Desktop/云霄策略反馈0513.xlsx')
print('OK')
