#任务一
# 1.求最大值
def get_max(*num):
    return max(num)

# 2.素数判断
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# 3.阶乘
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# 4.斐波那契数列，返回前n项
def fib(n):
    res = []
    a, b = 0, 1
    for _ in range(n):
        res.append(a)
        a, b = b, a + b
    return res


# 测试
if __name__ == "__main__":
    print("最大值：", get_max(2, 9, 5, 13))
    print("11是素数吗：", is_prime(11))
    print("6的阶乘：", factorial(6))
    print("斐波那契前10项：", fib(10))


#任务三
# 递归阶乘
def factorial(n):
    # 终止条件
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# 递归汉诺塔
def hanoi(n, start, end, temp):
    if n == 1:
        print(f"移动盘子：{start} → {end}")
        return
    # 把 n-1 个从 start 移到 temp，借助 end
    hanoi(n - 1, start, temp, end)
    # 把最底下一个盘子移到目标
    print(f"移动盘子：{start} → {end}")
    # 把 n-1 个从 temp 移到 end，借助 start
    hanoi(n - 1, temp, end, start)


if __name__ == "__main__":
    print("5 的阶乘：", factorial(5))
    print("===== 汉诺塔（3 个盘子）=====")
    hanoi(3, "A", "C", "B")


#任务二
def test_param(a, b=20, *args, **kwargs):
    # a：位置参数；b：默认参数
    print(f"位置参数 a = {a}")
    print(f"默认参数 b = {b}")
    print(f"可变位置参数 args = {args}")
    print(f"可变关键字参数 kwargs = {kwargs}")


if __name__ == "__main__":
    # 位置传参 + 使用默认b
    test_param(10)
    print("-" * 30)
    # 关键字传参，覆盖默认值
    test_param(10, b=80)
    print("-" * 30)
    # *args 接收多个额外位置值，**kwargs接收额外键值对
    test_param(1, 2, 3, 4, name="小红", age=19)

