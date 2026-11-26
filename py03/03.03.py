#作用域  含义：指变量生效的范围，有全局变量和局部变量
# 全局变量：由函数外部定义的变量，在整个文件中均有效
a = 100   #全局变量
def test1():
    print("这是test1中a的值:",a)
def test2():
    a = 120  #局部变量
    print("这是test2中a的值:",a)
print("调用函数前a的值:",a)  #调用函数前打印全局 a = 100
test1()#没有对a赋值，直接使用全局变量
test2()#调用函数后销毁局部变量a=120
print("调用函数后a的值:",a)#局部变量被销毁，因此继续使用全局变量a=100

# 局部变量
#函数内部定义的变量，从定义位置开始到函数定义结束位置有效
def fun1():   #作用：在函数内部，临时保存数据，即当函数调用完成之后，局部变量就会被销毁
    name  = 10  #局部变量
    print('name',name)
fun1()
# print('name',name)   #报错 无全局变量，而局部变量只能在被定义的函数中使用，函数外部不能使用

#当全局变量名和局部变量名相同时，在函数内部修改全局变量的值，应使用global关键字，可将局部变量声明为全局变量
# 格式：global 变量名1,变量名2....
def fun1():
    global b,c
    c = 500
    b = 100
    a = 200
    print("a的值",a)
fun1()
def fun2():
    print("a的值",a)  #调用的是全局变量  a = 100
fun2()
print(b,c)

#关键字nonlocal 作用：用来声明外层的局部变量，只在嵌套函数中使用，在外部函数先进行声明，内部函数进行nonlocal声明
# 只对上一层函数进行修改，使上一层函数与该层函数一致
a = 25
def outer():
    a = 100
    def inner1():
        a = 50
        def inner2():
            nonlocal a
            a = 80
            print(f"inner2函数中{a}的值")
        inner2()
        print(f"inner1函数中{a}的值")
    inner1()
    print("outer函数中a的值",a)
outer()

#普通函数
def func1():
    a = 1
    b = 2
    return a+b
print(func1())

def func1(a,b):
    print(a+b)
func1(1,2)
# 匿名函数
# 基本语法
# 函数名 = lambda 形参 ：返回值(表达式)    lambda不需要写return来返回值，表达式本身结果就是返回值
# 调用：结果 = print(函数名(实参))
add = lambda a,b:a+b
print(add(1,2))

# 默认参数 默认参数c也可更改 默认参数必须写在非默认参数后
func = lambda a,b,c=10 : (a+b)*c
print(func(1,9))

# 无参数
func = lambda : "吃饭"
print(func())

# 一个参数
func = lambda name : name
print(func("小瓦"))

# 关键字参数 **kwargs 真正起作用的是** 会将关键字参数打包成字典
func = lambda **kwargs : kwargs
print(func(name = "小王",age = 20))

# lambda结合if判断
a = 10
b = 9
# 真结果 if条件 else 假结果   #条件为真返回真结果 条件为假返回假结果
print("a比b大") if a>b else print("a比b小")

comp = lambda a,b : "a比b大" if a>b else "a比b小"  #a/b是形参，用于比较大小  10/9是实参
print(comp(10,9))
# 特点：lambda只能实现简单的逻辑，如果逻辑复杂且代码量大，不建议使用lambda，会降低代码的可读性，为后期代码维护增加困难

# 内置函数： python解释器中自带的、无需导入模块的函数
# 查看所有的内置函数
import builtins
print(dir(builtins)) # 大写字母开头一般是内置常量名，小写字母开头一般是内置常量名

#内置函数1 abs():返回绝对值
print(abs(-20))
print(sum((2.9,3,4))) #可以和浮点数相加  #sum()要放可迭代对象

print(min(-2,-1,key=abs))  #key传入求绝对值函数，则min函数先求两者的绝对值，再求较小值

# 内置函数2 zip()将可迭代对象作为参数，将对象中的元素打包成一个个元组
li1 = [1,3,4]
li2 = [2,346,5]  #li1和li2的各个位置的值相对应
zip(li1,li2)
for i in zip(li1,li2):
    print(i)
#转换成列表打印
li1 = [1,3,4]
li2 = [2,346,5]
print(list(zip(li1,li2)))  #必须是可迭代对象

#内置函数3 map()：   可对可迭代对象中的每一个元素进行映射，分别去执行
# map(func,iter1):func---自定义函数  iter1---要放进去的可迭代对象
li = [1,2,3]
def funa(x):
    return x * 9
mp = map(funa,li)
# for i in mp:
# (1, 2)
# (3, 346)
# (4, 5)
#     print(i)
print(list(mp))  #  [(1, 2), (3, 346), (4, 5)]

li = [1,2,3,4,5]
funa = lambda x:x * 9
mp = map(funa,li)
# print(list(mp))
for i in mp:
    print(i)

# 内置函数4 reduce(): 先把对象中的两个元素取出，计算出一个值然后保存着，再将这个值跟第三个元素计算
from functools import reduce   #需要先导包 # reduce(functon,sequence)  #function--函数：必须有两个参数  sequence--序列：可迭代对象
li2 = [1,9,3,4]
def add(x,y):
    return x+y
res = reduce(add,li2)
print(res)

# 拆包：对于函数中的多个返回数据，去掉元组、列表、字典，直接获取里面数据的过程
tup = (1,2,3,4)
a,b,c,d = tup#法一
print("a =",a,"b =",b,"c =",c,"d =",d)
# 要求元组内的个数与接收的变量个数相同
a,*b = tup#法二  #*将数据以元组的形式表示
print(a,b) # 一般在函数调用时使用       1 [2, 3, 4]
c,*d = b
print(c,d)  # 先把单独的取完，剩余的由*以列表形式表示    2 [3, 4]

def funa(a,b,*args):
    print(a,b)
    print(*args,type(args))
funa(1,2,3,4,5,6,7)







































