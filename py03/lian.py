import copy
li1 = [1,2,3,4]
li2 = [5,6,7,8]
li2 = copy.copy(li1)
print(li1)
print(li2)

def func(*args):
    return args
print(func('jjj'))

# def fun1():
#     global b,c
#     c = 500
#     b = 100
#     a = 200
#     print("a的值",a)
# fun1()
# def fun2():
#     print("a的值",a)
# fun2()
# print(b,c)

li1 = [1,3,4]
li2 = [2,346,5]
li3 = [4,3,4,5,6]
li4 = [5,3246,5,9]
for i in zip(li1,li2,li3,li4):
    print(i)

li = [1,8,3,4,5,6]
def func(x):  #映射的体现
    return x*5
mp = map(func,li)
print(list(mp))


def outer(fn):
    def inner():
        print("登录...")
        fn()
    return inner()
# 注意：装饰器名称后不要加(),前者是立马执行，后者是调用调用函数，返回该函数要返回的值

def send():
    print("发送消息:笑死我了")
@outer
def send2():
    print("哈哈哈")




def outer(fn):
    def inner():
        print("登录")
        fn()
    return inner
def send():
    print("发送消息")
@outer
def send2():    # 装饰器的原理：将原有的函数名重新定义为以原函数为参数的闭包
    print("hahha")
send2()

def fun():
    global turn
    turn = 'ddd'
    print(turn)
fun()
print(turn)

class Student(object):
    def xulele(self):
        print('study Python')
Xu = Student()
Xu.xulele()
Xu.age = 19
print(Xu.age)


class Person(object):
    __age = 18
    __gender = 'male'
    def introduce(self):
        print(f"{self.__age}and{Person.__gender}")
pe = Person()
pe.introduce()





