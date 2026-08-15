# 协程：单线程下的开发，又称为微线程 注意：线程和进程的操作是由程序触发系统接口，最后的执行者是系统，协程的操作是程序员
# 简单实现协程
# import asyncio  # Python 标准异步库，提供事件循环、协程调度等功能
# import time     # 用于计算程序运行耗时
# import greenlet
# async def fetch_data(name, delay):
#     """
#     模拟一个异步获取数据的任务
#     :param name: 任务名称，用于区分不同任务
#     :param delay: 模拟该任务需要等待的时间（秒），代表网络请求/IO耗时
#     """
#     print(f"[{name}] 开始获取数据...")  # 任务开始时打印提示
#     # await 表示在此处挂起当前协程，把控制权交还给事件循环
#     # 事件循环会趁这段等待时间去执行其他协程，而不是傻等
#     # asyncio.sleep() 是"非阻塞"的睡眠，区别于 time.sleep()（那个会卡住整个线程）
#     await asyncio.sleep(delay)
#     print(f"[{name}] 数据获取完成")  # 等待结束后，协程恢复执行，打印完成提示
#     return f"{name} 的结果"  # 返回结果，会被 gather() 收集起来
# async def main():
#     """
#     主协程：负责组织并发运行多个 fetch_data 任务
#     """
#     start = time.time()  # 记录开始时间，用于最后计算总耗时
#     # asyncio.gather() 会把传入的多个协程"同时"提交给事件循环调度
#     # 它们会并发运行（而不是一个个排队等待），
#     # gather() 会一直等到所有协程都执行完毕，再把结果按顺序打包成一个列表返回
#     results = await asyncio.gather(
#         fetch_data("任务A", 2),  # 模拟耗时2秒的任务
#         fetch_data("任务B", 1),  # 模拟耗时1秒的任务
#         fetch_data("任务C", 3),  # 模拟耗时3秒的任务
#     )
#     print("所有结果:", results)  # 打印三个任务的返回值列表
#     print(f"总耗时: {time.time() - start:.2f} 秒")  # 总耗时应约等于最长任务的耗时（3秒）
# # Python 程序的入口判断：只有直接运行该文件时才会执行以下代码
# # （如果被其他模块 import，则不会自动执行）
# if __name__ == "__main__":
#     # asyncio.run() 做了三件事：
#     # 1. 创建一个新的事件循环
#     # 2. 把 main() 这个协程提交给事件循环运行，直到它执行完毕
#     # 3. 关闭并清理事件循环
#     # 这是 Python 3.7+ 推荐的启动异步程序的标准写法
#     asyncio.run(main())



# 协程应用场景：如果一个线程里面IO操作比较多的时候，可以用协程，IO操作:input/output.常见的IO操作：文件操作、网络请求  2.适合高并发处理
# greenlet:是一个通过C语言实现的协程模块，通过设置switch()来实现任意函数之间的切换    安装pip insatll greenlet    查看已安装的模块：python -m pip list
# 注意：greenlet属于手动切换，当遇到IO操作，程序会阻塞，而不能进行自动切换
#通过greenlet()实现任务切换
# from greenlet import greenlet
# def sing():
#     print('在唱歌')
#     g2.switch()           #切换到g2中去运行
#     print('唱完歌了')
# def dance():
#     print('在跳舞')
#     print('跳完舞了')
# if __name__ == '__main__':
#     g1 = greenlet(sing)  #创建协程对象 greenlet(任务名)
#     g2 = greenlet(dance)
#     g1.switch()

# gevent:遇到IO操作时，会进行自动切换，属于主动式切换
# import gevent   #导入模块
# import time
# gevent,sleep():        #耗时操作
# gevent.spawn(函数名)：  #创建协程对象
# gevent.join():         #阻塞，等待某个协程执行结束
# gevent.joinall():      #等待所有协程对象都执行结束，参数是一个协程对象列表
# def sing():
#     print('在唱歌')
#     gevent.sleep(2)
#     print('唱完歌了')
# def dance():
#     print('在跳舞')
#     gevent.sleep(4)
#     print('跳完舞了')
# if __name__ == '__main__':
#     g1 = gevent.spawn(sing)   #创建协程对象
#     g2 = gevent.spawn(dance)
#     g1.join()   #阻塞，等待协程执行结束。等待g1对象执行结束
#     g2.join()

# def sing(name):
#     for i in range(3):
#         gevent.sleep(1)
#         print(f'{name}在唱歌，被送走的第{i}次')
# if __name__ == '__main__':
#     gevent.joinall([         #等待所有的协程都执行再退出
#         gevent.spawn(sing,'小星星'),
#         gevent.spawn(sing,'xxx')
#     ])


import time
import gevent
# monkey:补丁，拥有在模块运行时替换的功能
from gevent import monkey  #导入模块
monkey.patch_all()   #将用到的time.sleep()代码替换成gevent里面自己实现自己实现耗时操作的gevent.sleep()代码
# 注意：monkey.patch_all()必须放在被打补丁者的前面
def sing(name):
    for i in range(3):
        time.sleep(1)
        print(f'{name}在唱歌，被送走的第{i}次')
if __name__ == '__main__':
    gevent.joinall([         #等待所有的协程都执行再退出
        gevent.spawn(sing,'小星星'),
        gevent.spawn(sing,'xxx')
    ])

# 总结：线程是CPU调度的基本单位，进程是资源分配的基本单位
# 进程、线程、协程对比
# 进程：切换需要的资源最大，效率最低
# 线程：切换需要的资源一般，效率一般
# 协程：切换需要的资源最小，效率最高
# 多线程适合IO密集型操作（文件操作、爬虫），多进程适合CPU密集型操作（科学及计算、对视频进行高清解码、计算圆周率）
# 进程、线程、协程都是可以完成多任务的、根据实际开发需要选择使用

