from pathlib import Path

folder = Path("C:/Users/sjsis/Desktop/My-first-repo")
file = folder/"scores.csv"

scores_dict = {}

f = open(file,"r",encoding="utf-8")
for line in f:
    line = line.strip()
    if line == "":
        continue
    parts = line.split(",")
    name = parts[0]
    score = int(parts[2])
    scores_dict[name] = scores_dict.get(name,[]) + [score]
f.close()

for name in scores_dict:
    scores = scores_dict[name]
    avg = sum(scores) / len(scores)
    print(f"{name}的平均分为:{avg:.1f}")

