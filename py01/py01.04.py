# 列表 基本格式：
# 列表名 = [元素1，元素2，元素3....]
# 所有元素放在[]内，用,隔开    元素之间的数据类型可互不相同
li =  [1,'a',2,'b',3,'c']
for k in li:
    print(k)
# 列表常见操作：
# 1.添加元素
ak = ["one","two","three"]
# ak.append("four")————['one', 'two', 'three', 'four'] 整体添加
# ak.extend("four")————['one', 'two', 'three', 'four', 'f', 'o', 'u', 'r']  分散添加
ak.insert(3,"four")#在指定位置插入元素  若指定位置有元素，则原有元素往后移
print(ak)

# 2.修改元素
# 直接通过下标就可以修改
ak = [1,2,3,4]
ak[2] = "a" #这里的 2 是列表中从0开始的
print(ak)

# 3.查找元素
# 与字符串查找一样  in：如果指定元素在列表中，就返回True，不存在就返回False
# not in:如果指定元素不在列表中，就返回True，不存在就返回False
ak = ["apple","orange","water"]
print("apple" not in ak)


# 用户输入昵称，昵称重复则不能使用    定义一个列表，保存已经存在的昵称
# name_list = ["小明","小王","小张"]
# while True:
#     name = input("请输入您的昵称:")
#     if name in name_list:       #判断昵称是否存在
#         print(f"您输入的昵称{name}已经存在了哦")
#     else:
#         print({f"昵称{name}已经被您使用"})
#         name_list.append(name)  #把昵称新增到列表
#         print(name_list)
#         break
# index:如果查找的数据在列表中，就返回该数据的下标，不在就报错
# count:统计指定数据在列表中出现的次数 没有就返回0
ak = ["Google","Arcgis","Map","Facebook","Map"]
print(ak.index("Google"))
print(ak.count("Map")) #list.count()不支持指定范围

# 4.删除元素
mn = ["a","b","c","d"]
# del mn  删除列表mn
# print(mn)
del mn[1]#根据下标删除
print(mn)

# pop():删除指定下标的数据
mn = ["a","s","d","f"]
mn.pop(2)#不能直接写元素，只能写下标
print(mn)

mn = ['a','a','b','c','d','e']
mn.remove('a')#默认删除最开始出现的元素
print(mn)

# 5.排序
# sort:将列表按特定顺序重新排列，默认从小到大
# reverse:倒序，将列表倒置过来
ak = [1,3,2,8,6]
ak.sort()   #[1, 2, 3, 6, 8]
ak.reverse()
print(ak)#两种方式结合即可从大到小排序

ak = [-1,-4,-5,-3]
ak.sort()
ak.reverse()
print(ak)#两种方式结合即可从大到小排序 （负数也同样使用）

# 列表推导式
# 格式一：[表达式 for 变量 in 列表]
# 注意：in后面不仅可以放列表，还可以放range()、可迭代对象
# li = [1,2,3,4,5,6,7,8]
# [print(i) for i in li] #第一个i是表达式，第二个i是临时变量

# li = []
# for i in range(1,6):
#     print(i)
#     li.append(i)
# print(li)
li = []  #更简洁的写法
[li.append(i) for i in range(1,6)]
print(li)

# 格式二：[表达式 for 变量 in 列表 if 条件]
# 把奇数放进列表里面
# li = []
# for i in range(1,11):
#     if i%2 == 1:
#         li.append(i)
# print(li)
li = []
[li.append(i) for i in range(1,11) if i%2 == 1 ]
print(li) #更简洁的写法

# 6.列表嵌套 含义：一个列表里面又有列表
li = [1,2,[3,4,5],6,7]  #[3,4,5]是里面的列表
print(li[2])  #取出里面整体列表[3, 4, 5]
print(li[2][0])#取出里面列表下标为0的元素[3]

# 元组（tuple）
# 基本格式：元组名 = （元素1,元素2,元素3,元素4......）
# 所有元素包含在小括号内，元素与元素之间用小括号隔开，不同元素之间也可以是不同元素类型
# tup = (1,2,3,"a","ss")
# print(type(tup))

# tup = () #定义空元组
# print(type(tun))
tup = (1)#当元组只有一个元素的时候，末尾必须加逗号。否则显示该元素的数据类型
print(type(tup))

tup = ('a','s','f','hot',"a")
print(tup[2])#元组也有下标，默认从左往右，从0开始
print(tup.index("a"))
print(tup[1:])
print(len(tup)) #len 查询长度为5

name = "小王"
age = 13
Math_score = 45.667
English_score = 60.40
print("姓名:%s,年龄:%d,数学成绩:%2f,英语成绩:%f"%(name,age,Math_score,English_score))

# 字典
#基本格式：字典名 = {键1:值1,键2:值2.....}
#键值对形式保存，键和值之间用 : 隔开，每个键值对之间用 , 隔开
dict = {"name":"Administrator","age":19}
print(type(dict))
dict1 = {"name1":"xiao zhang","name2":"xiao zhang"}   # 键具备唯一性，但值可以重复
print(dict1)
#字典常见操作  一.查看元素：
# 1.变量名[键名]
dict = {'name':'Administrator','age':'19'}
print(dict['name'],dict['age'])
print([dict[i] for i in ['name','age']]) #以键名作为关键字来查找元素————————['Administrator', '19']
# print(dic['sex'])  #查找元素不存在 报错
# 2.变量名.get(键名)
dict = {'name':'Administrator','Age':'19'}
print(dict.get('name'))
print(dict.get('sex')) #查找元素不存在 None
print(dict.get('sex','absence'))#查找元素不存在，也可返回自定义的元素 如absence

#二.1.修改元素    列表通过下标修改，字典通过键名修改
dict = {'Name':'Xiao Xu','Sex':'Man','Identity':'Student'}
dict['Name'] = 'Xiao Zhang'  #变量名['键名'] = 新的值
print(dict)
#   2.添加元素  键名存在就修改，不存在就新增
dict = {'Name':'Xiao Xu','tel':12546}
dict['Sex'] = 'Man'# 与修改元素一样，变量名['键名'] = 新的值
dict['tel'] = '15552'#修改tel
print(dict)

# 三.删除元素
# 1.del 删除整个字典   格式；del 字典名
# dict = {'name':'xiao xu','age':'19'}
# del dict
# # print(dict)   #报错  因为删除整个字典，无法找到该字典
# 2.删除指定键值对，键名不存在就会报错 格式：del 字典名[键名]
dict = {'name':'xiao xu','age':'19'}
del dict['name']
print(dict)

# 3.clear():仅清空该字典里的键值对，但保留这个字典
dict = {'name':'xiao wang','age':'20'}
dict.clear()
print(dict)

# 4.pop() 删除指定键值对，键不存在就报错
dict = {'name':'xiao wang','sex':'woman'}
dict.pop('name')
print(dict)

# 四.1.求长度 len()
dict = {'name':'xiao wang','age':19,'tel':'1512530'}
print(len(dict))  #字典中有3个键值对

# 2.keys():返回字典里面包含的所有键名
dict = {'name':'xiao wang','identity':'student'}
# print(dict.keys())#dict_keys(['name', 'identity'])
for i in dict.keys():
    print(i)   #只取出键名

# values():返回字典里面包含的所有值
dict = {'name':'小王','age':'20'}
# print(dict.values())#dict_values(['小王', '20'])
for i in dict.values():   #只取出值
    print(i)

# items(): 返回字典里面包含的所有键值对，键值对以元组形式返回
dict = {'name':'xiao wang','age':'20'}
print(dict.items()) #dict_items([('name', 'xiao wang'), ('age', '20')]) 键值对以元组形式返回
for i in dict.items():
    print(i)
# 字典应用场景
# 使用键值对，存储一个物体的相关信息

dict = {'name':'小王','age':'20'}
for key,value in dict.items():
    print(key,value)
# name 小王
# age 20
dict = {'name':'小王','age':'20'}
for key in dict:
    print(key)

dict = {'name':'xiao xu','age':'20'}
for value in dict.values():
    print(value)