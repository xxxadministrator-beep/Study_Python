import threading
import time
import multiprocessing
from threading import Thread

# 多任务
# import time
# def sing():
#     print('我在唱歌')
#     time.sleep(2)  #睡眠操作，以秒为单位
#     print('唱完歌了')
# def dance():
#     print('在跳舞')
#     time.sleep(2)
#     print('跳完舞了')
# sing()
# dance()



# 线程：是cpu调度的基本单位，每一个进程至少会有以个线程，这个线程通常就是我们所说的主线程
# 进程：是操作系统进行资源分配的基本单位，每打开一个程序至少会有一个进程
# 一个进程默认有一个线程，进程里面可以创建多个线程，线程是依附在进程里面的，没有进程就没有线程
# 多线程：同时运行多个线程
# import threading #导入线程模块
#Thread线程类参数
# targat:执行的任务名   args:以元组的形式給任务传参   kwargs：以字典的形式给任务传参





# def sing(name):
#     print(f'{name}在唱歌')
#     time.sleep(2)
#     print('唱完歌了')
# def dance(name2):
#     print(f'{name2}在跳舞')
#     time.sleep(2)
#     print('跳完舞了')
# if __name__ == '__main__':  #主程序入口
#     t1 = threading.Thread(target = sing,args=('xu1l',))  #创建子线程  以元组的形式传参
#     t2 = threading.Thread(target = dance,args=('xull',))
#     t1.daemon = True  #守护线程，必须放在start()前面：主线程执行结束，子线程也会跟着结束
#     t2.daemon =True
#     t1.start()  #开启子线程
#     t2.start()
#     # t1.join()   #阻塞主线程join():暂停的作用，等子线程执行结束后，主线程才会继续执行，必须放在start()之后
#     # t2.join()
# #     print(t1.name)  #获取线程名
# #     print(t2.name)
# #     t1.name = '子线程1'  #更改线程名
# #     t2.name = '子线程2'
#     print('完美谢幕，本次表演结束')



# # 线程之间执行是无序的 # 线程执行是根据CPU调度决定的
# def task():
#     time.sleep(2)
#     print('当前线程：',threading.current_thread().name) #显示当前线程对象名
# if __name__ == '__main__':
#     for i in range(5):
#         t = threading.Thread(target =task)  #每循环一次就创建一个子线程
#         t.start()



# 线程之间共享资源(全局变量)
# li = []  #定义全局变量
# def wdata():         #写入数据
#     for i in range(5):
#         li.append(i)  #写入数据
#         time.sleep(1)
#     print('写入的数据是:',li)  #读取数据
# def rdate():
#     print('读取的数据是：',li)
# if __name__ == '__main__':    #主程序入口
#     wd = threading.Thread(target=wdata)  #创建子线程
#     rd = threading.Thread(target=rdate)
#     wd.start() #开启子线程
#     wd.join()   #子线程
#     rd.start()
#     rd.join()

# 资源竞争
# import threading
# a = 0
# b = 1000000
# def add():
#     for i in  range(b):
#         global a
#         a += 1
#     print('第一次累加：',a)
# def add2():
#     for i in range(b):
#         global a
#         a += 1
#     print('第二次累加',a)
# if __name__ == '__main__':
#     a1 = threading.Thread(target=add)
#     a2 = threading.Thread(target=add2)
#     a1.start()
#     a2.start()

# # 线程同步 主线程和创建的子线程之间各自执行完自己的代码直至结束
# a = 0
# b = 1000000
# def add():
#     for i in  range(b):
#         global a
#         a += 1
#     print('第一次累加：',a)
# def add2():
#     for i in range(b):
#         global a
#         a += 1
#     print('第二次累加',a)
# if __name__ == '__main__':
#     a1 = threading.Thread(target=add)
#     a2 = threading.Thread(target=add2)
#     a1.start()
#     a1.join()  #等待a1执行完子线程，代码再继续往下运行，开始只写第二个a2子线程
#     a2.start()


# 互斥锁：对共享数据进行锁定，保证多个线程访问共享数据不会出现数据错误问题，保证同一时刻只能有一个线程去操作
# 导入模块
# import threading
# from threading import Lock
# lock = Lock()  #创建全局互斥锁
# a = 0
# b = 1000000
# def add():
#     lock.acquire()  #上锁
#     for i in  range(b):
#         global a
#         a += 1
#     print('第一次累加：',a)
#     lock.release()  #解锁
# def add2():
#     lock.acquire()  # 上锁
#     for i in range(b):
#         global a
#         a += 1
#     print('第二次累加',a)
#     lock.release()  # 解锁
# if __name__ == '__main__':
#     a1 = threading.Thread(target=add)
#     a2 = threading.Thread(target=add2)
#     a1.start()
#     a2.start()

# 互斥锁的作用：保证同一个时刻只有一个线程去操作共享数据，保证共享数据不会出现问题
# 上锁和解锁必须成对出现，否则对出现一直等待对方释放锁的情况（死锁），会造成应用程序停止响应，不能再处理其他任务
# 互斥锁的缺点：会影响代码的执行效率

# 进程：操作系统进行资源分配和调度的基本单位，是操作系统结构的基础,一个正在运行的程序或者软件就是一个进程
# 程序跑起来就成了进程
# 注意；进程里面可以创建多个线程，多进程也可以完成多任务
# 进程的状态
# 1.就绪状态：运行的条件都已经满足，正在等待CPU执行
# 2.执行状态：CPU正在执行其功能
# 3.等待（阻塞）状态：等待某些条件满足，例如一个程序sleep了，此时就处于等待状态
# import time
# print('我是小徐')         #程序开始，处于执行状态
# sex = input('输入性别:')  #光标闪动，等待用户输入，处于等待状态
# print(sex)              #执行状态
# time.sleep(1)           #延时1秒，等待状态

# 进程语法结构
# mutliprocessing模块提供了Process类代表进程对象
# Process类参数
# Target：执行的目标任务名，即子进程要执行的任务
# 方法：1.start()开启子进程 2.is_alive():判断子进程，存货返回True，死亡返回False 3.join():主进程等待子进程结束
# 常用的属性 name():当前进程的别名 默认Process pid:当前进程的编号
# from multiprocessing import Process
# import threading
# import os
# def sing():
#     print(f'sing子进程编号:{os.getpid()},父进程id:,{os.getppid()}') #os.getpid()获取当前进程的编号  #os.getppid() 获取当前父进程编号  父进程的pid就是py文件主进程的pid
#     print('唱歌')
# def dance():
#     print(f'dance子进程编号:{os.getpid()},父进程id:,{os.getppid()}')  #os.getpid()获取当前进程的编号  #os.getppid() 获取当前父进程编号  父进程的pid就是py文件主进程的pid
#     print('跳舞')
# if __name__ == '__main__':
#     p1 = Process(target=sing,name = '子进程1')   #创建子进程  #创建子进程名的第一种方式
#     p2 = Process(target=dance,name = '子进程2')
#     p1.start()
#     p2.start()
#     p1.name = '子进程1'  #创建子进程名的第二种方式
#     p2.name = '子进程2'
#     print(p1.pid)  #查看子进程的进程编号
#     print(p2.pid)
#     print(f'主进程pid:f{os.getpid()},主进程的父进程pid:{os.getppid()}')  #cmd命令提示符窗口输入tasklist可查看进程的命令，Ctrl+Shift+F查找，pycharm64软件进程的编号就是主进程的父进程编号
#     print("p1:",p1.name)  #访问name属性
#     print("p2:", p2.name)


# from multiprocessing import Process
# def eat(name):
#     print(f"{name}在干饭")
# def sleep(name):
#     print(f"{name}在睡觉")
# if __name__ == '__main__':
#     p1 = Process(target=eat,args=('小王',))
#     p2 = Process(target=sleep,args=('xiao wang',))
#     p1.start()
#     p1.join() #主进程处于等待状态，P1是运行状态
#     p2.start()
#     p2.join()
#     print('p1存活状态:',p1.is_alive())
#     print('p2存活状态:',p2.is_alive())
# #写在主进程中判断存货状态需要加入join阻塞一下


# 进程间不共享全局变量
# import time
# li = []
# def wdata():
#     for i in range(5):
#         li.append(i)
#         time.sleep(0.2)
#     print('写入数据的是：',li)
# #读取数据
# def rdata():
#     print('读取的数据是：',li)
# if __name__ == '__main__':  #1.防止别人导入文件的时候执行main里面的方法 2.防止Windows系统递归创建子进程
#     p1 = Process(target=wdata)
#     p2 = Process(target=rdata)
#     p1.start()  #读取的数据是： []  ------读取一直是空的，进程不共享全局变量
#     p1.join()
#     p2.start()

# 进程间的通信
# from queue import Queue    #导入模块
# # q.put():放入数据  q.get():取出数据 q.empty():判断队列是否为空  q.qsize():返回当前队列包含的消息数量  q.full():判断队列是否满了
# q = Queue(3)    # 初始化一个队列队形  #最多可以接受三条消息，没写或者是负值就代表没有上限，直到内存的尽头
# q.put('今天很凉快')
# q.put('很难不爱')
# q.put('今天很热')
# print(q.get())  #获取队列的一条消息，然后将其从队列中移除
# print(q.get())
# print(q.get())
# print(q.empty())  #数据全部取完，返回True ，反之返回False
# print(q.full())
# print(q.qsize())

# 进程操作队列
# import time
# from multiprocessing import Process, Queue
# li = ['张三','李思','王五','赵六']
# def wdata(q1):
#     for i in range(5):
#         print(f'{i}已经被放入')
#         q1.put(i)
#         time.sleep(0.2)
#     print('写入数据的是：',li)
# #读取数据
# def rdata(q2):
#     while True:
#         if q2.empty():  #判断是否为空，队列为空就退出循环
#             break
#         else:
#             print('取出数据:',q2.get())
#     print('读取的数据是：',li)
# if __name__ == '__main__':  #1.防止别人导入文件的时候执行main里面的方法 2.防止Windows系统递归创建子进程
#     q = Queue()   #创建队列对象
#     p1 = Process(target=wdata, args=(q,))
#     p2 = Process(target=rdata, args=(q,))
#     p1.start()
#     p1.join()   #等待队列中的数据放入完成
#     p2.start()



# 多进程Process(multiprocessing)  适用于CPU密集型计算
# 优点：可利用多核CPU进行并行运算 | 缺点：占用资源最多，可启动数目比线程少
# 多线程Thread(threading)   使用于IO密集型计算、同时运行的任务数目要求不多
# 优点：相比进程，更轻量级、占用资源少 | 缺点：相比进程，多线程只能进行并发执行，不能利用多CPU（GIL） 相比协程：启动数目有限制，占用内存资源，有线程切换开销
# 多协程Coroutine(asyncio) 适用于IO密集型计算、需要超多任务运行，但有现成库支持的场景
# 优点：内存开销最小，启动协程数量最多  缺点：支持的库有限制、代码复杂


li = []
def wdata():
    for i in range(5):
        li.append(i)
        time.sleep(1)
    print("写入的数据是：",li)
def rdata():
    print("读取的数据是：",li)
if __name__ == '__main__':
    th1 = Thread(target = rdata)
    th2 = Thread(target = wdata)

    th1.start()
    th1.join()
    th2.start()
    # th2.join()

















