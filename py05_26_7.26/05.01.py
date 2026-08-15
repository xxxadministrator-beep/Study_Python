# 文件：存储是某种长期储存设备的一组数据
# 文件操作：打开文件->读写文件->关闭文件

# 文件对象的方法
# 1.open()创建一个file对象，默认是以只读对象打开
# 2.read(n) n表示从文件中读取的数据长度，没传n值就默认一次性读取文件的所有内容
# 3.write() 将指定内容写入文件
# 4.close()关闭文件

# 属性
# 文件名.name 返回要打开的文件名，可包含文件的具体路径
# 文件名.mode 返回文件的访问模式
# 文件名.closed 检测文件是否关闭,关闭返回true,没关闭返回false
f = open('test.txt')
print(f.name)
print(f.mode)  #r是只读
f.close()
print(f.closed)

# 读写操作
# f = open(r'C:\Users\xulel\Desktop\test.txt')
# print(f.name)
# print(f.read())
# print(f.mode)
# f.close()
# print(f.closed)

# readline():一次只读取一行内容,方法执行完,会把指针移到下一行,准备再次读取
# f = open('test.txt')
# print(f.readline())
# print(f.readline())
# print(f.readline())
# f.close()

# f = open('test.txt')
# while True:
#     line = f.readline()
#     if not line:
#         break
#     print (line,end='')
# f.close()

# readlines():按照行的方式把文件内容一次性读取,返回的是一个列表,每一行的数据就是列表中的一个元素
# f = open('test.txt')
# text = f.readlines()
# print(text)
# f.close()

# r:只读模式(默认模式),文件必须存在,不存在就会报错
# w:只写文件模式,文件存在就会先清空文件内容,再写入新内容,不存在就创建文件
file = open('test.txt','w')
file.write('sad')  #重新编辑文件内容,原有内容会被覆盖
file.close()


# r+:可读写文件,文件不存在就会报错
# w+:先写再读,会覆盖原文件,文件存在就重新编辑文件,不存在就创建文件
file = open('test.txt','w+')
file.write('sad')
print(file.read())
file.close()

# a:追加模式,不存在就创建新文件进行写入,存在则在原有内容上追加新内容
file = open('test.txt','a')
file.write('\ntest is being written')
file.close()
#文件指针:标记从哪个位置开始读取


# 文件定位操作
# tell()和seek()
# tell():显示文件当前位置，即文件指针当前位置
# seek(offset,whence):移动文件读取指针到指定位置    offset:偏移量，表示要移动的字节数  whence:起始位置，默认是0，0代表文件开头作为参考位置，1代表当前位置作为参考位置，2代为文件结尾作为参考位置
# seek(0,0)就会把文件指针移到文件开头
file = open('test.txt','w+')
file.write("hello python!")
pos = file.tell()
print("表示当前文件指针所在的位置：",pos)  #pos--文件内容长度
file.seek(0,0)
pos2 = file.tell()
print("移动后所在位置:",pos2)
print(file.read())
file.close()


# with open 作用：代码执行完，系统会自动调用f.close(),可省略文件格式关闭步骤
with open('test.txt','r') as f:
    print(f.read())

# with open('test.txt','w',encoding="utf-8") as f:
#     f.write('中国牛逼')  #若要写入中文，要加encoding="utf-8"

# 案例：图片复制  ‘rb’
# 读取图片 图片是二进制文件，想要写入必须先拿到
# 写入图片

with open(r"C:\Users\xulel\Desktop\屏幕截图 2026-07-23 174122.png",'rb') as f:
    img = f.read()
    print(img)
with open(r'D:\Python\py02\图片.png','wb') as file:  #将获取到的图片写入到python中
    file.write(img)

# 目录常见操作
# 导入模块
import os
# 文件重命名 os.rename(旧名字，新名字)
# os.rename('test02.txt','haha.txt’)
# 删除文件  os.remove()
# 创建新文件夹  os.mkdir()
# 删除文件夹 os.rmdir()
# os.rmdir('test02.txt')
# 获取当前目录  os.getcwd()
print(os.getcwd())
# 获取目录列表 os.listdir()
print(os.listdir())
print(os.listdir('../'))  #获取上一级目录列表