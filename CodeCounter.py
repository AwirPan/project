import os
EXTENSIONS=[".py", ".md", ".txt", ".java", ".c", ".cpp", ".h", ".js", ".html", ".css"]
path=r"C:\Users\Lenovo\Desktop\project"
data=os.listdir(path)
mydic={}
for x in data:
    full = os.path.join(path, x)
    temp=os.path.splitext(x)[1]
    if temp not in EXTENSIONS:
        mydic[temp]=[0,0,0,0]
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
    mydic[temp][0]+=count_lines
    mydic[temp][1]+=count_white_lines
    mydic[temp][2]+=count_nomeaning_lines
    mydic[temp][3]+=count_meaning_lines
    file.close()
print(f".py文件的总行数为:{mydic['.py'][0]},空行数为:{mydic['.py'][1]},注释行数为:{mydic['.py'][2]},代码行数为:{mydic['.py'][3]}")

# 第 4 步：按真实扩展名分组
#
# 1. 循环外定义一个常量列表 EXTENSIONS，放要统计的后缀
#    [".py", ".md", ".txt", ".java", ".c", ".cpp", ".h", ".js", ".html", ".css"]
# 2. 把 temp=x[-1:-4:-1] 和 temp=="yp." 换成：从 x 里取出真实后缀，存进 ext
# 3. 判断条件改成：ext 在 EXTENSIONS 里
# 4. mydic={} 改回空字典，不再预先写死 ".py" 那一格
#    遇到某个后缀第一次出现时，才放一个全 0 的列表进去
#    —— 这就是前面说的「键不在就先建」，现在用得上了
# 5. 四行累加里的 ".py" 全换成 ext，其余不动
# 6. 循环结束后：把原来写死的那行 print 换成遍历字典，每个后缀打一行
# 7. 再打一行总计 = 字典里所有格对应位置相加（现在终于有意义了）
