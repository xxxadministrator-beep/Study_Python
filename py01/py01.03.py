# for循环
# 基本格式
# for临时变量 in 可迭代对象：
#    循环体
# 注意冒号和缩进
str = "hello python"
for i in str:
    print(i)

# range()   用来记录循环次数，相当于计数器   计算1+2+...100的值
s = 0
for i in range(1,101):    #相当于数学区间的左闭右开 【1，101）  若range()只写一个数，表示循环次数，默认从0开始
   s += i
print("结果：",s)

# break和continue都是专门在循环中使用的关键字  两个都只能放在循环内
# break作用：某一条件满足时，退出循环
i = 1
while i <= 4:
    print(f"小明在吃第{i}个苹果")
    if i == 3:
        print("小明吃饱了")
        break  #结束break所在的循环
    i += 1

# continue  作用：退出本次循环，下一次循环继续执行
i = 1
while i <= 4:
    print(f"小明在吃第{i}个苹果")
    if i == 3:
        print("吃到了一个烂苹果，不吃了")
        i += 1
        continue
    i  += 1

a = "hello"
print(a,type(a))  #str,字符串是以字符为单位进行处理
a1 = a.encode()   #编码
print(a1)
print(type(a1))   #bytes,以字节为单位进行处理的  只需知道bytes跟字符串类型的相互转换
a2 = a1.decode()
print(a2,type(a2))

a = " hello"
b = "world"
print(a+b)  # + 用于字符串时就是拼接
print(10+50)  # + 是算术运算符，整型相加

# *重复输出
print("好好学习,天天向上\t"*5)   #需要输出多少次就在*后面写多少

# 成员运算符 作用：检查字符串中是否包含了某个子字符串（即某个字符或多个字符）
# in:若包含，返回True，不包含返回False
# not in:若不包含，返回True,不包含返回False
name = "徐乐乐和徐星悦"
print("好" not in name)
print("好"in name)

# 下标  从左往右数，Python中下标从0开始  作用：通过下标能快速找到对应的数据
# 格式：字符串名【下标值】
name = "2桂林山水"
print(name[3])  #下标值为正时，从左往右数
print(name[0])
print(name[-1]) #下标值为负时，从右往左数

# 切片 含义；指对操作对象截取其中一部分的操作(从0开始) 语法：字符串名[开始位置:结束位置:补长] 遵循左闭右开原则(不包含结束位置本身)
str = "abcdefg"
print(str[0:6])  #步长；表示选取间隔。不写步长，则默认为1。绝对值大小决定切取间隔，正负号决定切取方向
print(str[-1:-5:-1])   #步长为负数，表示从右往左

# 字符串常见操作  查找
# find：检测某个子字符串是否包含在字符串中。如果在，就返回这个子字符串开始位置的下标，否则，就返回-1
#变量名.find(子字符串，开始位置下标，结束位置下标)
name =  'xiaoxu'
print(name.find('x')) #只显示0，表示第一个x的位置  # 注意：若开始位置下标和结束位置下标省略，则表示在整个字符串中查找
print(name.find("x",1,5)) #表示在1到5之间查找 左闭右开

# 变量名.index（子字符串，开始位置下标，结束位置下标）
# 与find类似。检测某个子字符串是否包含在字符串中。如果在，就返回这个子字符串开始位置的下标，否则，就报错
name = "检测是否有错"
print(name.index('是',1))   #左闭右开

# count():返回某个子字符串在某个字符串中出现的次数，没有就返回0
# 变量名.count（子字符串，开始位置下标，结束位置下标）
name = "xulele"
print(name.count("x"))  #开始和结束位置可以省略，表示在整个字符串中查找
print(name.count("l",0,2))  #左闭右开

# 判断
# startswith(子字符串，开始位置下标，结束位置下标)是否以某个子字符串开头，是的话返回True，不是的话返回False
# 如果设置开始和结束位置，则在指定范围内检查  如果子字符串是单词或是词语，则当作一个整体
str = "小许"
print(str.startswith("小",1,2))
# endswith(子字符串，开始位置下标，结束位置下标) 是否以某个子字符串结尾，是的话返回True，不是的话返回False

# isupper() 检测字符串中所有字母是否都为大写，是的话返回True，不是就返回False
str = 'xiao wang'
print(str.isupper())


# 修改元素
# replace替换  repalce(旧内容，新内容，替换次数)
# 注意；替换次数省略，默认全部替换
str = "fuck you"
print(str.replace("fuck","I",))

# split：指定分隔符来切字符串
str = "hello，python"
print(str.split("，"))  #['hello', 'python']----—以列表形式返回
print(str.split("y"))   #['hello，p', 'thon']

# capitalize():第一个字符大写，其他都小写
str = "southwest"
print(str.capitalize())
str = "APT"
print(str.lower())#lower()大写字母转为小写
str = "github"
print(str.upper())#upper()小写字母转为大写













