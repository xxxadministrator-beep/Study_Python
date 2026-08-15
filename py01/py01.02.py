#if判断
age = 18
if age >= 18:
    print("未成年可以上网")

# score = input("请输入你的成绩:")
# if score == "100":
#     print("你真棒!")
# if score == "60":
#     print("还要继续加油呀!")
#==比较的是两个变量的值是否相等,相等即返回为真True,不相等即返回为假False
#!=比较的是两个变量的值是否相等,不相等即返回为真True,相等即返回为假False

#逻辑运算符   and左右两边均符合才为真  or左右两边仅需符合一边即为真  not表示相反的结果
a = "嘿嘿"
b = "咯咯"
if a =="嘿嘿" and b == "咯咯":
    print("a and b are crying")
a = "Iphone"
b = "Ipad"
if a =="OPPO" or b =='l':
    print("they are good")

# if——else结构 二选一
# if+条件：
#   满足条件要做的事
#else:    else后面不需加任何条件
#   不满足条件要做的事
score = 100
if score == 100:
    print("you are good")
else:
    print("you need to try it again")

# if-elif结构：（多选一）
# if+条件一：
#   满足条件一要做的事
#elif+条件二：
#   满足条件二要做的事
# .......
# elif+条件n
#   满足条件n要做的事
score = 99.7
if 90 <= score <= 100:
    print("excellent")
elif 80 <= score < 90:
    print("good")
elif 70<= score < 80:
    print("ordinary")
elif 60<= score < 70:
    print("pass")
elif 0<= score < 60:
    print("Not pass")
else:
    print("score is invalid")

# if嵌套
#if+条件一：
#   事件一：
#   if+条件二：
#       事件二：
# else：
#      不满足条件做的事情
ticket = False
temp  = 36.9
if ticket == True:
    print("检票通过，可以进站")
    if 36.3<=temp<=37.2:
        print("体温正常，可以上车")
    else:
        print("体温异常，不允上车")
else:
    print("检票不合格，不允进站")

name = "xiao wang"
time = "09:50"
if name == "xiao wang":
    print("人脸识别通过")
    if "07:30"<=time<="08:00":
        print("准时")
    else:
        print("迟到")
else:
    print("人脸识别未通过")

# while循环
# 基本语法:
# 定义初始变量
# while条件:
#     循环体
#     改变变量
i = 1#定义一个初始值，记录循环次数，i=1表示从第一次开始
while i <= 5:
    print("好好学习，天天向上")
    i+=2 #每执行一次i的值就加1
# 注意：若没改变变量，条件一直满足就会一直执行下去

# 死循环
# 基本格式：
# while True:   #条件只写True，说明一直为真，就会一直执行，从而形成一个死循环
#     print("永远十八")
# while False:  #条件只写False，说明一直为假，不会执行
#     print("永远十八")

# while循环应用：计算1+2+3+.....100的和
i = 1
j = 0
while i <=100:
    j+= i    #j的每次计算结果和i相加
    i +=1     #每循环一次，i的值加1
#   print("计算结果：",j)
print("计算结果:",j)

# # while循环嵌套
# # 基本格式：
# while 条件1：
#     循环体1
#     while 条件2：
#         循环体2
#         改变变量2
#     改变变量1


i = 1
while i <= 3:  #外循环
    print(f"这是第{i}次外循环")
    j = 1 #定义一个初始值记录内循环的次数
    while j <= 5:   #内循环
        print(f"内循环{j}次")
        j += 1
    i += 1





