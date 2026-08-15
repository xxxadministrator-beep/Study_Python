# 静态方法    使用@staticmethod来进行修饰,静态方法没有self/cls参数限制
# 静态方法与类无关,可被转换成函数使用
class Person(object):
    @staticmethod         #没有参数，与类和对象均无关
    def study(name):
        Study_rate = 'fast'  #不能访问到实例属性
        print(f'{name}会学习')
        # 静态方法既可以使用对象访问,也能使用类访问
person = Person()
person.study('人类,小孩')
#取消不必要的参数传递,有利于减少不必要的内存占用和性能消耗

# 类方法
# 使用装饰器@classmethod来标识为类方法,对于类方法,第一个参数必须是类对象,一般是以cls作为第一个参数
# class 类名:
#     @classmethod
#     def 方法名(cls,形参):
#         方法体
#类方法在内部可访问类属性,或调用其他类方法
class Person(object):
    name = '小王'     #类属性
    @classmethod     #当方法中需要使用到类(如访问里私有类属性),定义类方法,类方法一般配合类属性使用
    def sleep(cls):  #cls代表类本身,类本质上就是一个对象
        print("cls:", cls)
        print(cls.name)
        print(Person.name)
print(Person)
person = Person()
person.sleep()


class Person():
    name = '小明'       #类属性
    def __init__(self):
        self.age = 18  #实例属性
    def play(self):
        print(f'{Person.name}在玩游戏')  #实例方法  在实例方法中访问类属性
person = Person()
person.play()
print(person.age)



# __init__() 和__new__()
# __new__():object基类提供的内置的静态方法  作用：1.在内存中为对象分配空间 2.返回对象的引用
class Test():
    def __init__(self):
        print('我是__init__()')
    def __new__(cls,*args,**kwargs):
        print('我是__new__()')
        print(cls)
        return super().__new__(cls)#对父类方法进行扩展     方法重写，res保存的是实例对象的引用
#重写__new__(cls,*args,**kwargs),一定要return super().__new__(cls)，否则python得不到空间引用，就不会调用__init__()
te = Test()
print('te:',te)

# 执行步骤
# 一个对象的实例化过程：首先执行__new__(),默认调用，若没有写__new__()，则默认调用object里的__new__()，返回一个实例对象然后再去调用__init__()，对对象进行初始化
class Person(object):
    def __new__(cls, *args, **kwargs):
            print('这是new方法：', super().__new__(cls))
            return super().__new__(cls)
    def __init__(self,name):
        self.name = name  #实例属性
        print("名字是：",self.name)
pe = Person('小张')
print(pe)
# __new__()是创建对象，__init__()是初始化对象
# __new__()是返回对象引用，__init__()是定义实例属性
# __new__()是类级别的方法，__init__()是实例级别的方法

# 单例模式 可以理解成只有一个对象的特殊类
# 优点：可节省内存空间 缺点：多线程访问的时候容易引发线程安全问题
# 方式：1.通过重写__new__()实现  2.通过导入模块实现
class A(object):
    pass
a1 = A()
print(a1)  #<__main__.A object at 0x0000026DDCCF9688>   内存地址不一样，说明是不同的对象
a2 = A()
print(a2)  #<__main__.A object at 0x0000026DDCCF96C8>

class Single(object):
    obj = None
    def __new__(cls, *args, **kwargs):
        print('这是__new__()方法')
        if cls.obj == None:# 判断类属性是否为空
            cls.obj = super(). __new__(cls)
        return cls.obj
    def __init__(self):
        print('这是__init__()')
s = Single()
print('s：',s)   #<__main__.Single object at 0x000001CFF4C90610>  内存地址都一样，每次实例化对象都是同一个
s2 = Single()
print('s2',s2)  #<__main__.Single object at 0x000001CFF4C90610>

# 导入模块实现单例模式本质上就是对同一个对象起不同的别名
from pytest03 import Fu as Fu01
from pytest03 import Fu as Fu02
print('Fu01,id(Fu01),\nFu02',id(Fu02))

# 单例模式应用场景：
# 1.回收站对象   2.音乐播放器，一个音乐软件负责音乐播放的对象只有一个     3.开发游戏软件（场景管理器）  4.数据库配置，数据库连接池的设计

# 魔法方法 __xx__()
# __doc__():类/函数的描述信息
class Person(object):
    '''人类---类的描述信息'''   #只能使用多行注释
    pass
print(Person.__doc__)

# __module__()  表示当前操作对象所在的模块、
# __class__()  表示当前操作对象所在的类
import pytest03
b = pytest03.Func()
print(b)
b.func()
print(b.__module__)  #输出模块  #pytest03
print((b.__class__))  #输出类  #<class 'pytest03.Func'>

# __str__() 对象的描述信息
# 如果定义了此方法，则在打印对象时，默认输出该方法的返回值，也就是打印方法中return的数据
class C:
    def __str__(self) -> str:
        return "这是str的字符串"   ## __str__()必须返回一个字符串,且是字符串类型
c = C()
print(c)

# __del__()
# __call__() 使一个实例对象成为一个可调用对象，就像函数那样可以调用
# 可调用对象：函数、内置函数和类都是可调用对象，凡是可把一对()应用到某个对象身上都可以称之为可调用对象
def func() :
    print('hha')
func()
print(callable(func))  #True   callable():判断一个对象是否为可调用对象

class A:
    def __call__(self,*args,**kwargs) :
        print('这是__call__()')
a = A()
a() #调用一个可调用的实例对象，其实就是在调用它的__call__()方法
print(callable(a))






































