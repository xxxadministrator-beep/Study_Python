# 异常：是一个事件，这个事件在程序执行过程中发生，影响程序的正常执行
# 异常处理目的 ：绕过异常部分，使程序正常执行
# 语法格式一：
# try:
#     可能引发异常现象的代码
# except:
#     出现异常现象的代码

# 异常处理法一：
try:
    print(a)
except:
    print("出现错误")
b = 10
print(b)

# 异常处理法二：
try:
    print(a)
except NameError as e: #name 'a' is not defined 捕获异常类型为NameError，取别名为e
    print(e)
#作用就是能能正常运行代码，并且将错误信息打印出来

# 异常处理法三：
try:
    print(中国)
except Exception as e:  #万能异常Exception，可捕获任意异常
    print(e)

# 异常处理法四：   多分支异常
try:
    dict = {'name': 'xiao xu'}
    print(dict['xiao xu'])
except IndentationError as e:
    print('没有缩进')
except NameError as e:
    print("命名处理错误")
except KeyError as e:    #dict的检验到KeyError
    print('查找错误',e)
except IndexError as e:  #IndexError只针对序列类型  如tuple、list、string
    print(e)

# 语法格式二：
# try:
#     可能引发异常的代码
# except:
#     出现异常现象的代码
# else:
#     只有在无异常时才会执行的代码

dic = {"name":"zk"}
try:
    print(dic["zk"])
except:             #except和try同时执行，但except不和else同时执行
    print("出现错误")
else:
    print("没有捕获到异常")

# 语法格式三：
# try:
#     可能引发异常现象的代码
# finally:
#     无论是否有异常都会执行的代码
dic = {"name":"zk"}
try:
    print(dic["zk"])
except KeyError:
    print('这里出现异常')
finally:
    print("报异常")

# 完整捕获异常
# try:
#     n = int(input('请输入一个小数：'))
#     print(10/n)
# except ValueError:  #检验数值类型是否正确
#     print("请输入正确的数据")
# except Exception as e:
#     print("未知错误：",e)
# else:
#     print("无异常时才会执行的代码")
# finally:
#     print("无论是否有异常都会执行的代码")


# 抛出异常 raise
# 步骤；1.创建一个Exception('xxx')对象---异常提示信息   2.raise抛出这个对象(异常对象)
# raise Exception("我抛出了一个异常")

# def funa():
#     raise Exception("这里是异常")
#     print("haha")  #执行raise语法 代码不会往下执行
# funa()

# 需求：用户输入的密码长度不足6位就报异常
# def login():
#     PIN = input("请输入您的密码:")
#     if len(PIN) >= 6:
#         return'密码长度满足六位'
#     raise Exception("密码长度不足六位，输入失败")
# try:
#     print(login())
# except Exception as e:
#     print(e)

# 模块 含义：一个py文件就是一个模块，即导入一个模块就是执行一个py文件
# 分类
# 1.内置模块(直接导入即可使用)：如random、time、os、logging
# 2.第三方模块(第三方库)
# 下载方式：cmd窗口输入pip install 模块名
# 3.自定义模块：自己在项目中定义的模块
# 注意：命名要遵循标识符规定及变量的命名规范，且不要与内置模块起冲突

#导入模块 最好在文件最开头导入
# import 模块名1,模块名2,模块名3…………
# 模块名.功能名
import pytest
print(pytest.name)
pytest.funa()

# 1.as给模块起别名
# import 模块名 as 别名
import pytest as pt
# 调用模块中的funa()
pt.funa()
# 打印模块中的name变量
print(pt.name)

# 2.as给功能起别名
from pytest import name as e
print(e)
# 注意:导入个功能时 写成:import 功能1 as 别名1,功能2,功能3,功能4 as 别名2.......的形式

# 内置全局变量 _name_
# 语法:
# if __name__ == "__main__":
# 作用: 用来控制py文件在不同的应用场景执行不同的逻辑
# __name__
# 文件在当前程序执行(即自己执行自己):__name__ == "__main__",下面的代码可以被显示
# 文件当作模块被其他文件导入时：__name__ == 模块名
#当 __name__ == "__main__" 当作模块被其他文件导入时，下面的代码不会被显示
import pytest2
pytest2.funa()






































































