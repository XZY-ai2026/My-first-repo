# W13周六：文件读写入门 —— 读 demo.txt
from pathlib import Path

folder = Path("C:/Users/sjsis/Desktop/file_practice")   # 正斜杠，跟 W12 一样
file = folder / "demo.txt"                              # / 拼路径

f = open(file, "r", encoding="utf-8")   # r = 只读；utf-8 防中文乱码
for line in f:
    line = line.strip()                 # 去掉行尾的换行符 \n
    parts = line.split(",")     
    # 按逗号拆成列表
    name = parts[0]                     # "张三"
    score = int(parts[1])               # "90" → 90，字符串要转数字
    print(name, "的分数是", score)
f.close()
