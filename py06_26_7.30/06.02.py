# os模块 作用：用于和操作系统进行交互
# 通用操作：1.获取平台信息 2.对目录进行操作 3.判断操作
import os # 导入os模块
from multiprocessing.resource_sharer import stop

# os.name  #指示正在使用的工作平台（返回操作系统类型）
print(os.name)  #对于Windows返回nt，对于Linux返回posix
# os.getenv("path") (环境变量名称) #读取环境变量
print(os.getenv("path"))  #env--enviroment
# os.path.split()  #把目录名和文件名分离，以元组的新式接收，第一个元素是目录路径，第二个元素是文件名
print(os.path.split(r"D:\Python\py06\06.02.py"))  #在外面加 r 用原生字符串取消转义
print(type(os.path.split(r"D:\Python\py06\06.02.py")))

# o = os.path.split(r"D:\Python\py06\06.02.py")
# print(o[0])
print(os.path.dirname(r"D:\Python\py06\06.02.py"))   #显示split分割的第一个元素，即目录路径
print(os.path.basename(r"D:\Python\py06\06.02.py"))  #显示split分割的第二个元素，即文件名
# print(os.path.basename(r"D:\Python\py06\06.02/"))  #如果目录路径以/结尾返回空值，以\结尾报错

# os.path.exists() #判断路径（文件或者目录是否存在），存在返回True,不存在返回False
print(os.path.exists(r"D:\Python\py06\06.222.py"))

print(os.path.isfile(r"D:\Python\py06"))  #目录 False 判断是否存在文件,存在返回True,不存在返回False
print(os.path.isdir(r"D:\Python\py06"))   #True 判断目录是否存在，存在返回True，不存在返回False

print(os.path.abspath(r"06.222.py"))    #获取当前路径下的绝对路径
print(os.path.isfile(r"D:\Python\py06\06.02.py"))      #os.path.isabs() 判断是否是绝对路径





# sys模块   作用：负责程序跟Python解释器的交互
import sys
print(sys.getdefaultencoding())  #获取系统默认编码格式
print(sys.path)   #sys.path:获取环境变量的路径，与解释器相关       以列表的形式返回，第一项为当前所在的工作目录
print(sys.path[2])
print(sys.platform)      #获取操作系统平台名称
print(sys.version)       #获取Python解释器的版本信息



# time 模块
import time
# 三种时间表示 ：1.时间戳（timestamp） 2.格式化的时间字符串（format time） 3.时间元组（strut_time）
# time.sleep()  #延时操作，以秒为单位
time.time()     #获取到当前的时间戳，以秒为单位，从1970年1月1日00:00:00开始到现在的时间差
print(time.time())   #返回的是浮点型
print(time.localtime())      #将一个时间戳转换为当前时区的struct_time
t = time.localtime()
print(t.tm_year)
print(t[0])

t = time.localtime()
print(time.asctime(t))   #获取系统当前时间,把struct_time换成固定的字符串表达式   #不会报错
# print(time.ctime())      #获取系统当前时间，把时间戳转换成固定的字符串表达式

# t = time.localtime()
# print(time.ctime(t))    #报错

# time.strftime(格式化字符串,struct_time)  #将struct_time转换成字符串
print(time.strftime("%Y-%m-%d %H:%M:%S",time.localtime()))
t = time.strftime("%Y-%m-%d %H:%M:%S",time.localtime())
print(type(t))

# time.strptime(时间字符串,格式化字符串)
print(time.strptime("2026-08-06","%Y-%m-%d"))  #将时间字符串转化成struct_time




import logging
# logging模块
# 作用:用于记录日志信息
# 日志的作用：1.程序调试 2.了解软件情况是否正常 3.软件程序运行故障分析与问题定位
# 级别排序：从高到低  CRITICAL>ERROR>WARNING>INFO>DEBUG>NOTEST
# logging.debug("我是debug")
# logging.info('我是info')
# logging.warning('我是waring')
# logging.error('我是error')
# logging.critical('我是critical')
# logging默认的level就warning,也就是说logging只会显示级别大于等于warnging的日志信息

# logging.basicConfig(filename='log.log')  #配置root logger的参数
# logging.debug('debug')
# logging.info('info')
# logging.warning('waring')
# logging.error('error')
# logging.critical('critical')
# filename:指定日志的文件名，所有会显示的日志都会存放到这个文件中去


# filemode:文件的打开方式，默认是a
# logging.basicConfig(filename='log.log',filemode='w')  #配置root logger的参数
# logging.debug('debug')
# logging.info('info')
# logging.warning('waring')
# logging.error('error')
# logging.critical('critical')

# level:指定日志显示级别，默认是警告信息warning
# logging.basicConfig(filename='log.log',filemode='w',level=logging.NOTSET)  #配置root logger的参数
# logging.debug('debug')
# logging.info('info')
# logging.warning('waring')
# logging.error('error')
# logging.critical('critical')

# format:指定日志信息的输出格式
logging.basicConfig(filename='log.log',filemode='w',level=logging.NOTSET,format='%(levelname)s;%(asctime)s\t%(message)s')  #配置root logger的参数
logging.debug('debug')
logging.info('info')
logging.warning('waring')
logging.error('error')
logging.critical('critical')




import random
# random模块 作用：用于实现各种分布的伪随机数生成器，可根据不同的师叔分布来随机生成值
# print(random.random())               #产生大于0且小于1之的小数
# print(random.uniform(1,6))           #产生指定范围之内的随机小数
# print(random.randint(1,100))         #a产生指定范围内的整数，包括开头和结尾

# random.randrange(start,stop,step) #产生start,stop范围内的整数，包头不包尾  step指定产生随机的步长，随机选择一个数据
# print(random.randrange(1,100,2))


# a = random.randint(1,10)
# while True:
#     b = int(input('请猜：'))
#     if a == b:
#         print('恭喜答对了')
#         break
#     elif a > b:
#         print('小了')
#     elif a < b:
#         print('大了')



# def guess():
#     a = 5   # 只生成一次
#     while True:                  # 循环写在里面
#         b = int(input('请猜: '))
#         if a == b:
#             print('恭喜答对了')
#             break
#         elif a > b:
#             print('小了')
#         else:
#             print('大了')
#
# guess()   # 只调用一次，进去后自己循环到猜对为止























