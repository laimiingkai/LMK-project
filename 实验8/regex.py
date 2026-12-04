import re
import csv

# 任务1：01_待验证清单.csv 手机号、邮箱、身份证校验
print("===== 任务1：待验证清单校验 =====")
def check_phone(s):
    s_clean = re.sub(r'[-\s]', '', s.strip())
    return bool(re.fullmatch(r'1[3-9]\d{9}', s_clean))

def check_email(s):
    s_clean = s.strip()
    return bool(re.fullmatch(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', s_clean))

def check_idcard(s):
    s_clean = re.sub(r'[-\s]', '', s.strip())
    return bool(re.fullmatch(r'[1-9]\d{5}(19|20)\d{2}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\d{3}[\dXx]', s_clean))

with open("01_待验证清单.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        typ = row["类型"].strip()
        val = row["取值"].strip()
        if typ == "手机号":
            res = check_phone(val)
            print(f"手机号：{val}  → {res}")
        elif typ == "邮箱":
            res = check_email(val)
            print(f"邮箱：{val}  → {res}")
        elif typ == "身份证":
            res = check_idcard(val)
            print(f"身份证：{val}  → {res}")

# 任务2：02_混合文本.txt 提取数字、英文单词、日期
print("\n===== 任务2：混合文本提取 =====")
with open("02_混合文本.txt", "r", encoding="utf-8") as f:
    text2 = f.read()
nums = re.findall(r'\d+', text2)
words = re.findall(r'[a-zA-Z]+', text2)
dates = re.findall(r'\d{4}-\d{2}-\d{2}', text2)
print("提取数字：", nums)
print("英文单词：", words)
print("日期：", dates)

# 任务3：03_违规留言.txt 敏感词替换 + 压缩空白
print("\n===== 任务3：违规留言处理 =====")
with open("03_违规留言.txt", "r", encoding="utf-8") as f:
    text3 = f.read()
# 根据你文件里广告内容，屏蔽 abc12345
censored = re.sub(r"abc12345", "***", text3)
no_space = re.sub(r'\s+', ' ', censored)
print("屏蔽敏感词+压缩空白结果：\n", no_space)

# 任务4：04_访问日志.txt 分组提取 URL、日期
print("\n===== 任务4：访问日志分组提取 =====")
with open("04_访问日志.txt", "r", encoding="utf-8") as f:
    for line in f:
        m_url = re.search(r'(https?://[\w./-]+)', line)
        m_date = re.search(r'(\d{4})-(\d{2})-(\d{2})', line)
        if m_url:
            print("URL：", m_url.group(1))
        if m_date:
            print(f"日期：年={m_date.group(1)} 月={m_date.group(2)} 日={m_date.group(3)}")

# 任务5：05_课程评论.txt 统计关键词（这里默认统计 good，大小写不区分）
print("\n===== 任务5：课程评论统计 =====")
with open("05_课程评论.txt", "r", encoding="utf-8") as f:
    text5 = f.read()
res = re.findall(r"good", text5, flags=re.IGNORECASE)
count = len(res)
print(f"匹配关键词数量：{count}，匹配列表：{res}")
