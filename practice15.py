from pathlib import Path

folder = Path("C:/Users/sjsis/Desktop/file_practice")
file = folder / "demo.txt"

total=0

f = open(file,"r",encoding="utf-8")
count=0
for line in f:
    line = line.strip()
    if line == "":
        continue
    parts = line.split(",")
    name = parts[0]
    score = int(parts[1])
    total +=score
    count +=1

f.close()

avg = total/count
print(f"平均分：{avg:.1f}")