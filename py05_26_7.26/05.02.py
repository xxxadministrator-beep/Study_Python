# 可迭代对象(iterable)：数据类型（str\list\dict\set）
# 遍历（迭代）：一次从对象中把一个个元素取出来的过程
# 可迭代对象的条件：1.对象实现了__iter__()方法 2.__iter__()方法返回了迭代器对象
# for 循环工作原理: 1.先通过__iter__()获取可迭代对象的迭代器2.对获取到的迭代器不断调用__next__()方法来获取下一个值并将其赋值给临时变量i
# isinstance()：判断一个对象是否是可迭代对象或者是否是一个已知的数据类型
# 导入模块
# from collections.abc import Iterable, generator

# isinstance(o,t)     o：对象，t：类型，可以是直接或间接类名、基本类型或者元组
# print(isinstance(123,Iterable))  #False

# 迭代器(Iterator)是一个可以记住遍历位置的对象，在上次停留的位置继续去做一些事情
li = [1,2,3,4,5]
for i in li:
    print(i)
li2 = iter(li)  # iter():获取到可迭代对象的对象
print(li2)      # next():一个个地取元素，取完元素会引发StopIteration异常
# 获取下一条数据
print(next(li2))
print(next(li2))
print(next(li2))
print(next(li2))
print(next(li2))
# print(next(li2))  #取完元素后，再使用next()会引发StopIteration异常

# 步骤：
# 1.iter()调用对象的__iter__()，并把__iter__()方法的结果作为自己的返回值
# 2.next调用对象的__next__()，一个个取元素
# 3.所有元素都去取完了，在使用next()会引发StopIteration

# 可迭代对象iterable和迭代器的区别
# 凡是作用于for循环的都是属于可迭代对象
# 凡是作用于next()的都是迭代器

from _collections_abc import Iterable,Iterator
name = 'bingbing'
print(isinstance(name,Iterable))
# 可迭代对象不一定是迭代器对象
name = iter(name)
print(isinstance(name,Iterable)) #迭代器对象一定是可迭代对象
# 可迭代对象可以通过__iter__()转换成迭代器对象
# 如果一个对象拥有__iter__(),是可迭代对象，如果一个对象拥有__next__()和__next__()，是迭代器对象
print(dir()) #dir()查看对象中的属性和方法

# 迭代器协议 ：对象必须提供一个next方法，执行该方法要么返回迭代中的下一项，要么就引发StopIteration来终止迭代

# 自定义迭代器类
# 特性；__iter__()和__next__()
class A(object):
    def __init__(self):
        self.sum = 1
    def __add__(self):
        print(self.sum)
        self.sum += 1
a = A()
print(a)
a.__add__()
for i in range(0,6):
    print(i)

class MyIterator(object):
    def __init__(self):
        self.num = 1
    def __iter__(self):
        return self  #返回的是当前迭代器类的实例对象
    def __next__(self):
        self.num = 1
        if self.num == 10:
            raise StopIteration('终止迭代，数据已被取完')
        self.num += 1
        return self.num
mi = MyIterator()
mi.__next__()
print(mi)




# 生成器（generator）：Python中一边循环一边计算的机制
li =  [i*5 for i in range(1,6)]
gen = (i*5 for i in range(1,6)) #生成器表达式:1.列表推导式的[]改成()就成了生成器表达式
print(li)
print(gen)
print(next(gen))
print(next(gen))

# 生成器表达式；2.python中使用yield关键字的函数称之为生成器函数
# yield的作用：1.类似return,将指定值或者多个值返回给调用者 2.yield语句一次返回一个结果，在每个结果中间，挂起函数，执行__next__()，再重新从挂起点继续往下执行，
# 使函数中断，并保持中断状态
li = []
def test():
    li.append('a')
    li.append('a')
    li.append('a')
    print(li)
test()

# 生成器函数
def Gen():
    print('这是gen')
    yield 'a'  #返回一个'a'，暂停函数，在此处挂起，下一次再恢复函数运行
    yield 'a'
    yield 'a'
print(next(Gen()))   #加括号是调用函数
gen = Gen()          #
print(next(gen))    # 从对象中取值

# li = []
# def Gen2(n):
#     a = 0
#     while a < n:
#         li.append(a)
#         yield a
#         a += 1
#     print('li',li)
# for i in Gen2(6):
#     print(i)

# 三者关系：可迭代对象>迭代器>生成器
# 可迭代对象指实现了python迭代协议，可通过for...in...循环遍历的对象，如list\dict\str...迭代器、生成器
# 迭代器：可记住自己遍历位置的对象，直观体现就是可使用next()函数返回值，迭代器只能往前，不能往后，遍历完毕后，next()会抛出异常
# 生成器：本质上就是迭代器，它是[ython中提供的借助简便的方法写出迭代器的一种手段



