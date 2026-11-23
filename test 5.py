
#任务一
from functools import reduce

# 输入集合列表
lst = eval(input("输入集合列表，例如 [{1,2},{2,3}]: "))
res = reduce(lambda x, y: x | y, lst)
print("并集：", res)



#任务二
a1 = int(input("请输入首项："))
q = int(input("请输入公比（不等于1，小于36的正整数）："))
n = int(input("请输入自然数n："))

# 计算等比数列前n项和
sum_result = a1 * (q ** n - 1) / (q - 1)
sum_int = int(sum_result)   # 题目要求关键步骤使用int()
print("等比数列前n项和：", sum_int)



# 任务三
s = input("请输入字符串：")
count_dict = {}   # 字典，用来存字符:次数

for ch in s:
    # 如果ch在字典里就+1，不在就默认0再加1
    count_dict[ch] = count_dict.get(ch, 0) + 1

# 找到次数最多的字符
max_char = max(count_dict, key=count_dict.get)
max_count = count_dict[max_char]

print(f"出现最多的字符：{max_char}，次数：{max_count}")


# 任务四
s = input("请输入任意长字符串：")
freq = {}   # 字典：键是字符，值是次数

for ch in s:
    # isalnum() 判断是不是字母或者数字
    if ch.isalnum():
        freq[ch] = freq.get(ch, 0) + 1

print("字母和数字频次字典：", freq)





