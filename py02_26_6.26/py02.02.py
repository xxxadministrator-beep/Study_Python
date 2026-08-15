# 包(Python Package)：就是项目文件夹/目录 与普通文件夹的区别：包含__init__.py的文件夹
# 作用：将有联系的模块放到同一个文件夹下，有效避免模块名称冲突问题，使结构更清晰
# import pack01 #在导入包的时候首先会执行_init_.py  自动调用函数
from pack01 import register
register.reg()
# __all__ = ['函数名']  #本质上是个列表，列表里面的函数代表要导入的模块  作用：控制要导入的东西
from pack01 import *
register.reg()
login.log()
#包的本质依然是模块，包又可以包含包


# 递归函数 含义：如果一个函数在内部不调用其他条件，而是调用它本身的话，这个函数就是递归函数
# 条件：1.必须有一个明确的结束条件----递归出口
#      2.没进行更深一层的递归，问题规模相比上一层的递归都要有所减少
#      3.相邻两层重复之间有紧密的联系

#实现100+99+98...+1之和
def add(n):            #n初始值为100
    if n == 1:         #若n等于1，就返回  相当于递归出口
        return 1
    return n + add(n-1)#若n不等于1，就重复执行并返回结果
print(add(100))

# 表示斐波那契数列
# 1，1，2，3，5，8，13...  n = (n-2) + (n-1)
def fun1(n):
    if n <= 1:
        return n
    return fun1(n-1) + fun1(n-2)
    #fun1(4)+fun1(3)---fun1(3)+fun1(2)+fun1(2)+fun1(1)--fun1(2)+fun1(1)+2*(fun1(1)fun1(0))+fun1(1)---2*fun1(1)+3*(fun1(1)+fun1(0))--2*1+3*1=5
print(fun1(5))
# 优点：简洁、逻辑清晰、解题更有思路
# 缺点：占内存、效率低

# 闭包 条件：1.嵌套函数 2.内层函数使用外层函数的局部变量 3.外层函数的返回值使用内层函数的函数名
def outer_functon(m):
    n = 10
    print(n,m)
    def inner_function(j):
        print(n)
    return inner_function
outer_functon(20)
ot = outer_functon(100)
ot(22)

def outer(m):              #m是形参，也是外部函数的局部变量
    n = 10
    def inner(o):          #在定义inner函数的同时，也把outer函数的两个函数记录下来---闭包。不让这两个变量随外层函数调用完后而销毁，在下一层函数接着用
        print(m+n+o)
    return inner           #返回inner，而不是返回inner(),因为要把 inner 这个函数原样返回出去，留到外面再决定什么时候、用什么参数去调用它。
ot = outer(20)             #调用函数，让ot不再是一个简单的标识符，它是一个带有m、n的inner函数
ot(20)                     #通过引用调用函数，相当于调用内函数inner

# id():判断两个值是否是同一个值的引用
a = 1#a只不过是一个变量名，存的是这个值所在的地址，就是a里面存了数值1的引用
print(id(1))
print(id(a))
a = 2
print(id(2))
print(id(a))  #数值发生变化，内存地址也会发生变化

# 每次开启内函数都在使用同一份闭包变量
def outer(m):             #形参m属于临时变量
    print('outer()函数的值:',m)
    def inner(n):  #定义函数inner()，但不执行，同时将m闭包
        print('inner()函数中的值:',n)
        return m+n
    return inner
ot = outer(80)   #调用外函数，给inner()传值,n是固定变量，m是动态变量
# 第一次调用内函数，给inner()传值
print(ot(40))    #调用内函数，给inner()传值
# 第二次调用内函数，
print(ot(50))

# 装饰器 ：本质上就是一个闭包函数，在不改变原有代码的基础下添加新的功能
# 条件：1.不修改源程序或函数的代码  2.不改变函数或程序的调用方法
# 标准版装饰器
def send():
    print("发送消息")
def send2():    # 装饰器的原理：将原有的函数名重新定义为以原函数为参数的闭包
    print("hahha")
def outer(fn):
    def inner():
        print("登录")
        fn()   #执行被装饰的函数
    return inner
print(outer(send2))
ot = outer(send2)
ot()
outer(send2)()

# 语法糖,装饰器的简写方式，省去了赋值 ot = outer(send)
# 格式：@装饰器名称   写在被装饰的函数上面
def outer(fn):
    def inner():
        print("登录...")
        fn()
    return inner
# 注意：装饰器名称后不要加(),前者是立马执行，后者是调用调用函数，返回该函数要返回的值
@outer
def send():
    print("发送消息:笑死我了")
@outer
def send2():
    print("哈哈哈")
send2()

# 被装饰的函数有参数
def outer(fn):
    def inner(name):  #内函数，name是内函数的参数
        print(f'{name}是inner函数中的参数')
        fn(name)
    return inner
@outer
def func(name):
    print('这是被装饰的函数')
ot = outer(func) #ot = inner
ot('xiao wang')  #调用内函数


# 被装饰的函数有可变参数*args,**kwargs
def func(*args, **kwargs):  ## 被装饰的函数
    print(args)
    print(kwargs)
func('name','xiao wang')
func(name = 'xiao wang')

# 装饰器函数
def outer(fn):    #闭包条件1：函数嵌套
    def inner():
        print(fn) #闭包条件2：内函数使用外函数的局部变量
    return inner  #闭包条件3：返回内函数的函数名
print(outer('test'))

def outer(fn):
    def inner(*args, **kwargs):
        print('登录')
        fn(*args, **kwargs)
    return inner
print(outer(func))
ot = outer(func)
ot('age','sex',name = 'xiao wang')  #可变参数是元组的形式，关键字参数是字典形式

# 多个装饰器
# 第一个装饰器
def deco1(fn):
    def inner():
        return 'haha'+fn()+'hehehe'
    return inner
# 第二个装饰器
def deco2(fn):
    def inner():
        return 'nice'+fn()+'非常优秀'
    return inner
# 被装饰的函数一
@deco2
@deco1
def test1():
    return '我在学习Python'
print(test1())  #hahanice我在学习Python非常优秀hehehe  多个装饰器的装饰过程，(@离被装饰函数)最近的装饰器先装饰，然后外面的装饰器再进行装饰，由内到外的过程,一层接着一层的装饰





