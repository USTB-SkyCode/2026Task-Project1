# Object Oriented Programming
from typing import Generic, TypeVar

T = TypeVar("T")  # 类型变量，常用于泛型


class Animnal(Generic[T]):
    def __init__(self):
        print("Animal 构造完毕")

    def sleep(self):
        print("正在睡觉")

    def love(self, object: T):
        print("喜欢", object)


class Person(Animnal[int]):  # 括号内是要继承的父类
    count = 0  # 类成员变量：其值在所有对象中共享

    def __init__(self, name):
        super().__init__()
        self.first_name = name[0]  # 公共对象成员变量，其值在每个对象中独立
        self.__name = name  # 私有对象成员变量：其值在每个对象中独立，且不能从类外访问
        Person.count += 1
        print("当前地球上人类总数为", Person.count)
        print("Person 构造完毕，当前名字是", name)

    def speak(self):
        print(self.__name, "说：我的名字是", self.__name, "，我姓", self.first_name)

    # override（对父类方法的覆写）
    def sleep(self):
        super().sleep()  # 可以借用父类的方法
        print("正在像人一样睡觉")


# 初始化（实例化）一个对象
x = Person("小明")

# 调用对象的方法
x.speak()
x.sleep()

# 调用对象的含泛型签名的方法
x.love(325)  # 正常
x.love(
    "abc"
)  # 类型检查报警告：因为 Person 继承自 Animnal[int] 所以 Person 只能喜欢整数

# 初始化另一个对象
y = Person("小红")
