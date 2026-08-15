# 面向过程（手洗）：把问题拆解成一个个步骤/函数，按顺序执行，"做什么就写什么函数"。
# 面向对象（机洗）：把数据和操作数据的方法打包成一个"对象"，"是什么就用什么类去描述"。

# 类：对一系列具有相同属性和行为的统称，不是真实存在的事物
# 对象是类的具体实现，是类创建出来的具体存在的事物，面向对象思想核心
# 在开发中，先有类，再有对象
# 类的三要素
# 1.类名：描述对象的数据特征
# 2.属性：对象的特征描述，用来说明是什么样子的
# 3.方法：对象具有的功能（行为），用来说明能做什么

# 定义类 基本格式
# class 类名:
#      代码块              #类名必须符合标识符规定和大驼峰命名法，见名知义
class Washer:
    height = 888    #类属性就是类所拥有的属性
# 查看类属性：类名.属性名
print(Washer.height)
# 新增类属性:类名.属性名 = 值
Washer.width = 450
print(Washer.width)
# 创建对象
# 创建对象的过程也叫实例化对象
# 实例化对象的基本格式:对象名 = 类名()
wa = Washer()
print(wa)  #显示对象wa在内存中的地址
wa2 = Washer()
print(wa2) #显示对象wa2在内存中的地址

# 实例方法和实例属性
# 实例方法 由对象调用,至少有一个self参数,执行实例方法的时候,自动将调用该方法的对象赋值给self
class Washer:
    height = 800
    def wash(self):     #self参数是类中的实例方法必须具备的  ，self代表对象本身
        print("wash中的self:",self)  #self表示当前调用该方法的对象 当对象调用实例方法时,python会自动将对象本身的引用作为参数,传递到实例方法的第一个参数self里面
        print("洗了一件衣服")
wa = Washer()
wa.wash()  #调用类中的方法
print(wa)

class Person:
    name = '小王'  #类属性
    def run(self):
        print('run方法中的self:',self)
        print('人类会跑步')
pe = Person()
print(pe)
pe.run()

# 实例属性
# 实例属性 格式：self.属性名
class Person:
    name = 'xiao zhang' #类属性
    def introduce(self):   #对象方法
        print('我是实例方法')
        print(f'{self.name}的年龄:{self.age}')
pe = Person()
pe.age = 18
print(pe.age)
pe.sex = '女'
# print(Person.sex)   #类Person访问，报错
pe.introduce()
# 实例属性和类属性的区别：类属性属于类，是公共的，大家都能访问到   实例属性属于对象，只能由对象名访问，不能由类访问

# 构造函数__init__()
# 作用：通常用来做属性初始化或赋值操作  注意：在类实例化对象时，会被自动调用
class Test:
    def __init__(self):
        print("这是__init__()函数")
te  = Test()

class Person:
    def __init__(self,name,age,height):
        self.name = name
        self.age = age
        self.height = height
    def play(self):
        print(f'{self.name}打乒乓球')
    def introduce(self):
        print(f"{self.name}的年龄是{self.age},身高是{self.height}cm")
pe = Person('小王',20,188)
pe.play()
pe.introduce()
pe2 = Person('小张',24,170)
pe2.play()
pe2.introduce()

# 析构函数   __del__()
# 删除对象的时候，解释器会默认调用__del__()方法
# class Person:
#     def __init__(self):
#         print("我是__init__()")
#     def __del__(self):    #正常运行时不会调用del(),执行结束后系统会自动调用__del__()
#         print("被销毁了")    #__del__()主要表示该程序快或函数全部执行结束
#         print('hahh1')
# p = Person()
# print("这是最后一行代码")

# 面向对象的三大特性:封装\继承\多态
# 封装指隐藏对象中不希望被外部所访问到的属性或方法
class Person:
    name = 'xiao zhang1'
pe = Person()
print(pe.name)
# 隐藏属性(私有权限),只允许在类的内部使用,无法通过对象访问
# 在属性名或方法名前面加上两个下划线
class Person:
    __name = 'lili'  #隐藏属性
    __age = 28       #隐藏属性
    def introduce(self):
        print(f"{Person.__name}的年龄是{Person.__age}")  #1.在实例方法中访问隐藏属性
pe = Person()
# print(pe.name)
pe.introduce()
# print(pe._Person__age) #       #2.隐藏属性实际上是将类名修改为_类名__属性名
# _Person__age = 10
# print(_Person__age)
# print(pe.__age)

# 私有属性/方法
# xxx:普通属性/方法,如果是类中定义的,则类可以在任意地方使用
# __xxx:双下划线开头,如果定义在类中,无法在外部直接访问,子类不会继承,另一个py文件通过from xxx import *导入的时候,也无法导入
# _xxx:单下线开头,声明私有属性/方法,如果定义在类中,外部可以使用,子类也可以继承,但在另一个py文件导入时,无法导入,一般是为了避免与python冲突
class Person:
    name = '小五'
    __age = 11
    _sex = 'man'
pe = Person()
print(pe.name)
# print(pe.sex)
print(pe._Person__age)

class Person:
    def __play(self):  #隐藏属性
        print('打游戏')
    def func(self):
        print('这是实例方法')
        self.__play()   #在实例方法中调用隐藏属性
ma = Person()
ma.func()

class Boy:
    def _play(self):  #私有属性
        print('打游戏')
boy = Boy()
boy._play()

# 继承：就是让类和类之间转变为父子关系，子类默认父类的的属性和方法
# 语法
# class 子类(父类名):
#   代码块
# 单继承   子类可以继承父类的属性和方法
class Person:   #父类
    def eat(self):
        print('吃饭')
    def sleep(self):
        print('睡觉')
class Son(Person):  #子类
    pass   #占位符，代码里面类下面不写任何东西，会自动跳过，不会报错
son = Son()
son.eat()


# 继承的传递（多重继承）
# A/B/C C继承B,B继承A，C类具有A/B类的属性和方法   继承的传递性:子类拥有父类及父类的父类...的属性和方法
class Father:    #父类
    def eat(self):
        print('吃饭')
    def sleep(self):
        print('睡觉')
class Son(Father):
    pass
class Grandson(Son):
    def sing(self):
        print('唱歌')
grandson = Grandson()
grandson.sleep()
grandson.sing()

# 方法的重写 重写指在子类中定义与父类相同名称的方法
class Person:        #父类
    def money(self):
        print('有一百万需要被继承')
class Man(Person):   #子类
    def money(self):
        Person.money(self)  #对父类的方法进行扩展，继承父类的方法，子类也可以增加自己的功能
        print('挣了一千万')
man = Man()
man.money()

# super在Python中是一个特殊的类，super()是使用super类创建出来的对象，可以在子类中调用父类中的方法
class Father:
    def money(self):
        print('有一百万需要被继承')
class Man(Father):
    def money(self):
        print('hahh')
        super().money()
man = Man()
man.money()

# 新式类写法
# 派生类：有不同于父类的属性
# 新式类：继承object类或者该类的子类都是新式类  class A(object)
# object————对象，python为对象提供的基类(顶级父类)，提供了一些内置的属性和方法，可用dir()查看
# print(dir(object))  #python3中如果一个类没有继承任何类，则默认继承object类，因此python都是新式类

# 多继承：子类拥有多个父类，且具有所有父类的属性和方法   缺点：容易引发冲突，代码设计复杂度增加
class Father(object):  #父类1
    def money(self):
        print('拥有一百万财产需要被继承')
class Mother(object):  #父类2
    def apperance(self):
        print('绝世容颜需要被继承')
class Son(Father,Mother):       #实际开发时需要注意避免父类同名的情况出现，
                                # 若有同名情况，则遵循就近原则调用--优先调用离得最近的括号内的类
    pass
son = Son()
son.money()
son.apperance()

# 多态:指同一种行为具有不同的表现形式
# 多态的前提 不关注对象的类型
# 继承 与 重写
class Animal(object):
    '''父类:动物类'''
    def shout(self):
        print('动物会叫')
class Cat(Animal):
    '''子类1:猫类'''
    def shout(self):
        print('小猫喵喵喵')
class Dog(Animal):
    '''子类2:狗类'''
    def shout(self):
        print('小狗汪汪汪')
cat = Cat()
cat.shout()
dog = Dog()
dog.shout()
animal = Animal()
animal.shout()

# 多态性:一种调用方式,不同的执行结果
class Animal(object):
    def eat(self):
        print('动物要吃食物')
class Pig(Animal):
    def eat(self):
        print('猪吃猪饲料')
class Dog(Animal):
    def eat(self):
        print('狗吃狗粮')
class Cat(Animal):
    def eat(self):
        print('猫吃猫粮')
def test(obj):  #定义一个统一的接口,一个接口实现 , test函数
    obj.eat()
animal = Animal()  
cat = Cat()
test(animal)
test(cat)


