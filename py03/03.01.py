# 集合(set)          基本格式：集合名 = {元素1,元素2,元素3..}
s1 = {}#定义空字典
# s2 = set()#定义空集合
s3 = {'a','b','c','d','e'}
print(s3)#集合具有无序性  字母每次运行的结果都不一样
s4 = {1,2,3,4,5,}
print(s4) #但数字的运行是运行结果是一样的
# 无序性，不能修改集合中的值
s5 = {1,2,2,4,5,5}# 唯一性，可自动去重 -----{1, 2, 3, 4, 5}

# 集合常见操作
# 1.添加元素    集合名.add() 一次只能添加一个元素（当作一个整体）
s1 = {1,2,3}
print('原集合:',s1)#原集合: {1, 2, 3}
s1.add(1)
s1.add(4)
print('新集合:',s1)#新集合: {1, 2, 3, 4}      集合的唯一性决定：若需添加的元素已在原集合中存在，则不进行任何操作

# 集合名.update()  把传入的元素拆分，一个个放进集合中
s2 = {'Map','Toy','pen'}
s2.update('enjoy') #传入元素必须是能被for循环取值的可迭代对象（字符串、元组、字典、集合、range()、列表）
print(s2)

# 删除元素  remove():选择删除的元素，若集合中有就删除，没有就报错
s3 = {1,2,2,3,4,5}
s3.remove(2)   #可删除所有相同元素  {1, 3, 4, 5}
print(s3)

# pop() 默认删除根据hash表排序后的第一个元素
s4 = {1,3,'s','bb'}
print('原集合:',s4)
s4.pop()
print('新集合:',s4)#对集合进行无序排列，然后将左边的第一个元素删除

# discard：选择要删除的元素，有就删除，没有也不发生任何改变
s5 = {1,2,3,4,5}
print('原集合:',s5)
s5.discard(1)
print('新集合:',s5)

# 交集和并集
# 交集&  含义：共有的部分
a = {1,'a','m','v',9}
b = {1,'c','g',5,8,'m'}
print(a & b)#{1, 'm'}
a = {1,3,'b','c','k'}
b = {'m','d'}
print(a & b)#set()  若没有相同的部分，就返回空集合set()

# 并集| 含义：所有的元素都放一起，重复的不算（充分体现了集合的唯一性）
a = {1,2,3,4}
b =  {4,5,6}
print(a | b)

# 类型转换：int():转换为一个整数，仅能转换由纯数字组成的字符串
a = 1.9
b = int(a)#float -> int
print(type(b))#浮点型强转整型会取出小数点后面的数，只保留整数部分
# str -> int
a = int('1999')
print(a,type(a))#如果字符串中有除数字和正负号（+/—）以外的字符就会报错
print(int)

# age = int(input("请输入您的年龄:"))
# if age <= 18:
#     print("未成年")

# float() 转换为一个小数
print(float(11)) #整型转浮点型，会自动添加一位小数————11.0
# print(float("10+")) #如果字符串中有正负号、数字和小数点以外的字符，则不支持转换（报错）

# str():转换为字符串类型，任何类型都能转换为字符串类型
print(100,type(str(100)))

num = str(10.10)
print(10.10,type(num)) #float转字符串str:取出小数点为0的部分————10.1 <class 'str'>

print('10'+'10')
print(10+10)

# eval():用来执行一个字符串表达式，并返回表达式的值
# 还可实现list\dict\tuple\str之间的转换
print(eval('10+10'))#执行运算，并返回运算值——20
st1 = "[[1,2,4,8],10]"
print(type(st1))
li = eval(st1)
print(type(li))

# str->dict
str2 = "{'name':'xiao wang','age':18}"
dict = eval(str2)
print(type(dict))
print(dict)

# list():将可迭代对象转换为列表。支持转换为list的类型：str\dict\tuple\set
# str--->list
print(list("aasdfg"))
# print(list(1234556))#不支持int型转换
print(list({'name':'小徐','identity':'student'}))#dict-->list ：取键名作为列表的值
print(list((1,2,3,5)))#tuple->list
print(list({'set', 'fix','set'}))#set->list:先去重，再转换（集合是无序的）











