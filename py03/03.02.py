# 深浅拷贝  只针对可变对象,不可变对象没有拷贝说法
# 赋值：等于共享资源，一个值的改变会完全被另一个值共享
li1 = [1,2,3,4]
li2 = [1,7,0]
li2 = li1 #将li1和li2联系起来 ，将li1的值赋给li2
print('li1',li1)
print('li2',li2)
li1.append(9)
print('新的列表li1',li1)
print('新的列表li2',li2)
print(id(li1))
print(id(li2))#赋值后的内存地址相同

# 浅拷贝（数据半共享） ；会创建新的对象，拷贝第一层的数据，嵌套层依然共用同一个内存地址
import copy #导入copy模块
li1 = [1,3,4,[2,6,10]] #定义一个嵌套列表
li2 = copy.copy(li1) #拷贝list1到list2
print('li1',li1)
print('li2',li2)
#查看内存地址 id()
print('li1的内存地址:',id(li1))
print('li2的内存地址:',id(li2))
# 内存地址不一样，说明不是同一个对象
li1[3].append(3)
print("li1",li1)
print("li2",li2)
print('li1[3]内存地址:',id(li1[3]))
print('li2[3]内存地址:',id(li2[3]))
# 外层地址不同，但内层的内存地址相同
# 浅拷贝优点：拷贝速度快，占用空间少，拷贝效率高

# 深拷贝（数据完全不共享）
# 外层的对象和内部的元素都拷贝了一遍
import copy #导入copy模块
li1 = [1,3,4,[2,6,10]]
li2 = copy.deepcopy(li1)#深拷贝
print('li1',li1,id(li1))
print('li2',li2,id(li2))
li1.append(8)
print(li1)
print(li2)
# 在嵌套列表添加元素
li1[3].append(7)
print(li1,id(li1))
print(li2,id(li2))#从最外层容器到每一嵌套层子对象，都会开辟新内存地址，新旧数据完全独立，互不影响。
# 深拷贝数据变化只会影响自己，跟原来对象没有关联

# 可变对象 含义：变量对应的值可修改，但内存地址不发生改变  常见的可变类型：list、dict、set
list = [1,2,3,4,5]
print("list的原内存地址:",id(list))
list.append(6)
print(list)
print("list的现内存地址：",id(list))

dict = {"name":"administrator","age":18}
print("dict的原内存地址:",id(dict))
dict["name"] = "小徐"
print(dict,id(dict))

set = {1,2,3,4,5}
print("old_set",id(set))
set.discard(2)#指定删除元素2
print("new_set",id(set))

# 不可变对象  含义:变量对应的值不能被修改,若修改就会生成一个新的值从而分配新的内存空间
n = 10#整型
print("original_address",id(n))
n = 15
print("modified_address",id(n))
#内存地址不一样:修改n的值就会生成新的值,重新赋值给变量n

str = 'Hello'#字符串
print("str_Hello",id(str))
str = 'hello'
print("str_hello",id(str))

tuple = (1,2,3,4)
print(tuple,id(tuple))#元组不支持增删该的操作,只能查询
tuple = (1,0)
print(tuple,id(tuple))

# 函数的含义：将独立的代码块组织成一个整体，使其具有特殊功能的代码集，在需要的时候再去调用即可
# 作用：提高代码的重用性，使整体代码看上去更加简练
# 基本格式
# 1.定义函数
# def 函数名():
#     函数体
# 2.调用函数
# 函数名()
def login():
    print("这是登陆函数")
    print('hhh')
login()
login()
login()
# 调用几次,函数里的代码就会执行几次,每次调用的时候,函数都会从头开始执行

# 编写一个打招呼的函数并调用它
def say_hello():
    print("hello")
    print("Adinmistrator")
say_hello()#调用函数前必须保证函数已经存在

# 返回值
# 函数执行结束后,最后给调用者一个结果
# 作用:return
def buy():
    return"a_apple"
print(buy())

def buy():
    return "a_apple","twenty yuan","flash" #('a_apple', 'twenty yuan', 'flash') 以元组的形式返回,可返回多个值
    return "twenty yuan"  ##函数中遇到return,表示此函数已经结束,不继续执行
print(buy())

# 返回值的三种情况
# 1.无返回值,则返回None
# 2.一个返回值,将以值形式返回
# 3.多个返回值,则以元组形式返回
def add():
    a = 1
    b = 5
    print(a+b)#已经把结果打印出来了  直接调用函数即可
add()

def add():
    a = 1
    b = 5
    return a+b#仅返回函数，下一步还要打印函数
print(add())

# 参数
# 形参&实参 格式定义：
# def 函数名(形参a,形参b):   #形参：定义函数时，小括号里面的变量
#     函数体
#     ...(如a=1,b=2)
# 函数名(实参1,实参2)  #此步骤为调用格式  #实参：调用函数时，小括号里面的具体值
def add(a,b):   #a,b为形参
    print(a*b)
add(5,3)        #5,3为实参
                #传参：a = 5  b = 3

# 函数参数
# 1.必备参数(位置参数) 含义：传递和定义参数的顺序及个数必须一致
def identity(name,age,sex):
    print("姓名:",name)
    print("年龄:",age)
    print("性别:",sex)
identity("小王","20","男")

# 默认参数 含义：为参数提供默认值，调用函数时可不传默认参数的值
# 注意：所有的位置参数必须出现在默认参数前，包括函数定义和调用
# 格式：def 函数名(a=12):
def age(age1,age2=20):  #位置参数：a 括号里直接写变量名 ；默认参数：后跟等号和变量名
    print(age1,age2)
age("xiao huang") #设置默认值，没有传值会根据默认值来执行代码，传了值会根据传入的值来执行代码

# 可变参数  含义：传入的值的数量可以改变，可传入多个，也可不传
# 格式：def func(*args):
def func(*args):  #可把args改成其他参数名，但args符合代码规范性
    print(args)   #以元组形式接受
func("1")

def func(*args):
    return args
print(func('jjj'))

# def make_juice(fruit):
#     result = fruit+"汁"
#     return result
# my_drink = make_juice("苹果")
# print(my_drink)

# 关键字参数  作用：可扩展函数的功能
#格式：def func(**kwargs):
def func(**kwargs):
    print(kwargs)
# func()#空字典
func(name = "xiao wang",age = 18)  #传值需以键=值的形式

def func(*args):  #*args 不是关键字参数 只起将任意参数打包成元组的作用
    print(args)
func('以元组形式表现','哈')  #('以元组形式表现', '哈')

# 函数嵌套
# 1.嵌套调用  ：在一个函数里调用另一个函数
def study():
    print("在宿舍里学习")
def course():
    study()  # 在course()里调用study()
    print("在学习python")
course()  #只有输出结果才会把调用的函数study()显示出来

#2.嵌套定义：在一个函数中定义另一个函数
def study():        #外函数
    print("晚上在学习")
    def course():   #内函数
        print("树木学")
    course()  #定义与调用必须是同级的
study()#不要在内层函数中调用外层函数




















