# 任务1：定义 Student 类，创建对象测试
class Student:
    def __init__(self, name, sid, score):
        self.name = name
        self.sid = sid
        self.score = score

    def show_info(self):
        print(f"姓名：{self.name}，学号：{self.sid}，成绩：{self.score}")

    # 任务4：实现 __str__ 特殊方法
    def __str__(self):
        return f"Student(name={self.name}, sid={self.sid}, score={self.score})"


# 任务2、3：父类 + 子类，继承、方法重写、多态
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"我是 {self.name}")


class Teacher(Person):
    def introduce(self):
        print(f"我是老师 {self.name}")


class Doctor(Person):
    def introduce(self):
        print(f"我是医生 {self.name}")


# 多态演示：同一方法，不同子类表现不同
def show_intro(p: Person):
    p.introduce()


# 综合任务5：简单学生成绩管理
class ScoreManager:
    def __init__(self):
        self.stu_list = []

    def add_stu(self, stu: Student):
        self.stu_list.append(stu)

    def show_all(self):
        for s in self.stu_list:
            s.show_info()


if __name__ == "__main__":
    # 任务1测试
    s1 = Student("张三", "2026001", 88)
    s1.show_info()
    print(s1)  # 调用 __str__

    # 任务2、3 继承+多态测试
    p1 = Person("路人")
    t1 = Teacher("李老师")
    d1 = Doctor("王医生")
    show_intro(p1)
    show_intro(t1)
    show_intro(d1)

    # 任务5 成绩管理
    manager = ScoreManager()
    manager.add_stu(Student("李四", "2026002", 92))
    manager.add_stu(Student("王五", "2026003", 76))
    print("===== 学生成绩列表 =====")
    manager.show_all()
