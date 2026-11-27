
#任务一
# 初始化计数
you = 0
liang = 0
zhong = 0
jige = 0
bujige = 0
count = 0

while count < 10:
    score = int(input("请输入成绩，输入-1结束："))
    if score == -1:
        break
    if 0 <= score <= 100:
        count += 1
        if score >= 90:
            you += 1
        elif score >= 80:
            liang += 1
        elif score >= 70:
            zhong += 1
        elif score >= 60:
            jige += 1
        else:
            bujige += 1
    else:
        print("成绩非法，请输入0-100之间数字")

print(f"优：{you} 人")
print(f"良：{liang} 人")
print(f"中：{zhong} 人")
print(f"及格：{jige} 人")
print(f"不及格：{bujige} 人")


#任务二
print("10000以内的水仙花数：")
for num in range(1, 10000):
    s = str(num)
    n = len(s)
    total = 0
    for ch in s:
        digit = int(ch)
        total += digit ** n
    if total == num:
        print(num)


#任务三
import random

# 生成1~100随机数，最多猜5次
secret = random.randint(1, 100)
max_times = 5

for i in range(max_times):
    try:
        guess = int(input(f"第{i+1}次猜测，请输入数字(1-100)："))
    except ValueError:
        print("输入不是有效数字！")
        continue
    if guess == secret:
        print("恭喜你，猜对了！")
        break
    elif guess > secret:
        print("太大了")
    else:
        print("太小了")
else:
    # for循环正常走完（没有break）才执行else
    print(f"次数用完，游戏结束，正确答案是：{secret}")
