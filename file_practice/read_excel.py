# W14周二：openpyxl 踩点 —— 读一个 Excel 并逐行打印
from openpyxl import load_workbook

path = "C:/Users/sjsis/Desktop/test1.xlsx"   # 正斜杠，跟 pathlib 一样
wb = load_workbook(path)      # 1. 打开整个工作簿
ws = wb.active             # 2. 选中当前工作表
print("表名：", ws.title)

for row in ws.iter_rows(values_only=True):   # 3. 逐行读
    print(row)
count = 0                      # 清零（Day 8 累加器第一步）
for row in ws.iter_rows(values_only=True):
    print(row)
    count += 1                 # 每打一行，计数 +1
    if count == 3:             # 够 3 行
        break                  # 跳出循环，后面不读了
for row in ws.iter_rows(values_only=True):
    print(row[0])              # 每行是元组，[0] 是 A 列姓名，[1] 才是分数
total = 0                      # 清零
n = 0                          # 行数也清零
for row in ws.iter_rows(values_only=True):
    total += row[1]            # B 列分数累加
    n += 1

print(f"总分：{total}，平均分：{total / n:.1f}")   # :.1f 是 W12 BMI 里学的保留一位小数