import os
import argparse
EXTENSIONS=[".py", ".md", ".txt", ".java", ".c", ".cpp", ".h", ".js", ".html", ".css"]
EXCLUDE_DIRS=[".git",".venv", "venv", "__pycache__", "node_modules", ".idea"]
parser=argparse.ArgumentParser()
parser.add_argument("root", nargs="?", default=".")
path=parser.parse_args().root
mydic={}
print("-"*36)
print(f"{'Ext':<7}{'Total':<7}{'Blank':<7}{'Comment':<9}{'Code':<6}")
for root, dirs, files in os.walk(path):
    dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
    for x in files:
        full = os.path.join(root, x)
        ext=os.path.splitext(x)[1]
        if ext not in EXTENSIONS:
            continue
        if ext not in mydic:
            mydic[ext]=[0,0,0,0]
        try:
            file = open(full, "r", encoding="utf-8")
            count_lines = 0
            count_white_lines = 0
            count_nomeaning_lines = 0
            count_meaning_lines = 0
            for line in file:
                count_lines += 1
                if line.strip() == "":
                    count_white_lines += 1
                elif line.lstrip().startswith("#"):
                    count_nomeaning_lines += 1
            count_meaning_lines = count_lines - count_white_lines - count_nomeaning_lines
            mydic[ext][0] += count_lines
            mydic[ext][1] += count_white_lines
            mydic[ext][2] += count_nomeaning_lines
            mydic[ext][3] += count_meaning_lines
            file.close()
        except UnicodeDecodeError:
            print(f"跳过{full},编码不是 utf-8")
            continue
sum_count_lines=0
sum_count_white_lines=0
sum_count_nomeaning_lines=0
sum_count_meaning_lines=0
for x in mydic:
    sum_count_lines+=mydic[x][0]
    sum_count_white_lines+=mydic[x][1]
    sum_count_nomeaning_lines+=mydic[x][2]
    sum_count_meaning_lines+=mydic[x][3]
    print(f"{x:<7}{mydic[x][0]:<7}{mydic[x][1]:<7}{mydic[x][2]:<9}{mydic[x][3]:<6}")
print("-"*36)
print(f"{'TOTAL':<7}{sum_count_lines:<7}{sum_count_white_lines:<7}{sum_count_nomeaning_lines:<9}{sum_count_meaning_lines:<6}")
