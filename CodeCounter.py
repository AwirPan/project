import os
EXTENSIONS=[".py", ".md", ".txt", ".java", ".c", ".cpp", ".h", ".js", ".html", ".css"]
path=r"C:\Users\Lenovo\Desktop\project"
data=os.listdir(path)
mydic={}
for x in data:
    full = os.path.join(path, x)
    ext=os.path.splitext(x)[1]
    if ext not in EXTENSIONS:
        continue
    if ext not in mydic:
        mydic[ext]=[0,0,0,0]
    file=open(full,"r",encoding="utf-8")
    count_lines=0
    count_white_lines=0
    count_nomeaning_lines=0
    count_meaning_lines=0
    for line in file:
        count_lines+=1
        if line.strip()=="":
            count_white_lines+=1
        elif line.lstrip().startswith("#"):
            count_nomeaning_lines+=1
    count_meaning_lines=count_lines-count_white_lines-count_nomeaning_lines
    mydic[ext][0]+=count_lines
    mydic[ext][1]+=count_white_lines
    mydic[ext][2]+=count_nomeaning_lines
    mydic[ext][3]+=count_meaning_lines
    file.close()
sum_count_lines=0
sum_count_white_lines=0
sum_count_nomeaning_lines=0
sum_count_meaning_lines=0
for x in mydic:
    sum_count_lines+=mydic[x][0]
    sum_count_white_lines+=mydic[x][1]
    sum_count_nomeaning_lines+=mydic[x][2]
    sum_count_meaning_lines+=mydic[x][3]
    print(f"{x}文件的总行数为:{mydic[x][0]},空行数为:{mydic[x][1]},注释行数为:{mydic[x][2]},代码行数为:{mydic[x][3]}")
print(f"文件的总行数为:{sum_count_lines},空行数为:{sum_count_white_lines},注释行数为:{sum_count_nomeaning_lines},代码行数为:{sum_count_meaning_lines}")

# 第 5 步：递归扫子文件夹 + 跳过不该进的目录
#
# 1. 循环外定义 EXCLUDE_DIRS，放要跳过的目录名
#    .git / .venv / venv / __pycache__ / node_modules / .idea
# 2. 把 os.listdir(path) 换成 os.walk(path)
#    它每轮给你三样：当前文件夹路径、这一层的子文件夹名单、这一层的文件名单
# 3. 拿到子文件夹名单后，先把 EXCLUDE_DIRS 里的名字从这份名单里删掉
#    —— 是改这份名单本身，不是存进新变量；os.walk 会按改后的名单决定下一层往哪钻
# 4. 遍历这一层的文件名单，后面 ext / 门槛 / 建格 / 统计 / 累加 整块照旧，不动
# 5. 拼完整路径时，用 os.walk 给的「当前文件夹路径」，别再用最外层那个 path

