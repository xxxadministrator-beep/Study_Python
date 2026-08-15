# 正则表达式  字符串处理工具
# 特点：缺点：语法比较复杂，可读性较差。优点：通用性很强，适用于多种编程语言
# 步骤
# 1.导入re模块 2.使用match方法进行匹配操作，re.match()能匹配出以xxx开头的字符串，如果起始位置没有匹配成功，就返回None， 如果起始匹配成功就用函数名.group()提取数据
# re.match(pattern,string,flags)----pattern:匹配的正则表达式，string:要匹配的字符串


import re
res = re.match('冰冰','冰冰永远十八')
print(res)  #<re.Match object; span=(0, 1), match='冰'>————匹配成功，匹配的是表达式整体
print(res.group())

# 匹配单个字符
res = re.match('...','Hello')  # . 匹配任意一个字符，除\n以外
print(res)
print(res.group())

# []匹配[]中列举的一个字符
res = re.match('[Py]','Python')
print(res)
print(res.group())
# 匹配0-9中的9的写法
res = re.match('[0-9]','92222')
print(res.group())

res = re.match('[a-zA-Z][a-zA-Z]','Hello,Python')  #a-zA-Z代表列举出所有的大小写字母
print(res.group())

# \d匹配数字0-9
res = re.match('\d','444555')
print(res.group())

res = re.match('..\d','ss444555')
print(res.group())

# \D匹配非数字
res =  re.match('\D\D\D','@&ss444555')
print(res.group())

# \s匹配空白，即空格和tab键
res = re.match('\s\s....','   hello world')
print(res.group())  #一个tab键代表两个空格 即两个\s\s

# \S匹配非空白
res = re.match('\S\S','。and')
print(res.group())

# \w匹配单词字符 即a-z,A-Z,0-9,_,汉字
res = re.match('\w\w\w\w','1aA支持')
print(res.group())

# \W匹配非单词字符
res = re.match('\W\W','.。')
print(res.group())

# 匹配多个字符
# *匹配前一个字符出现0次或者无限次，即可有可无
res = re.match('\w*','Hello_Python')
print(res.group())
res = re.match('\s*','Hello_Python')
print(res)  #可以没有

# +匹配前一个字符出现1次或者无限次，即至少一次
res = re.match('\d+','Hello_Python')
print(res)  #至少要有一次

# ？匹配前一个字符出现1次或者0次
res = re.match('\d?','4')
print(res.group())

# {m}匹配前一个字符出现m次
res = re.match('\d\w{4}','123example')  #超出数字会报错  #一个\d，四个\w
print(res.group())

# {m,n}匹配前一个字符出现从m次到n次
res = re.match('\w{1,15}','Hello_Python') #即使超出数字也不会报错
print(res.group())

# 匹配开头和结尾
# ^表示以...开头，表示对字符串取反
res = re.match('^Ja','Java')
print(res.group())
# 注意：^在[]中表示不匹配以...开头的字符
res = re.match('[^p]','cpp')
print(res.group())

# $匹配以...字符串结尾
res = re.match('.{10}\w$','Hello_Hello')
print(res.group())


#导入re模块
# 匹配分组
#  | 匹配左右任意一个表达式(从左到右匹配)
res = re.match('abc|def','abc')
print(res.group())

# (ab)：将括号中的字符作为一个分组
res = re.match('(111@163.com)','111@163.com')
print(res.group())

# \num匹配分组num匹配到的字符串，经常在匹配标签时被使用
res = re.match(r"<(\w*)>\w*</\1>",'<html>login</html>')
print(res.group())

res = re.match(r"<(\w*)><(\w*)>\w*</\2></\1>",'<html><body>login</body></html>')
print(res.group())
# 注意：从外到内排序，编号从1开始

# (?P<name>)   分组起别名
#(?P=name)    引用别名为name分组匹配到的字符串
res = re.match(r"<(?P<L1>\w*)><(?P<L2>\w*)>\w*</(?P=L2)></(?P=L1)>",'<html><body>login</body></html>')
print(res.group())


# 匹配网址  前缀一般是www,后缀：com\.cn\org
li = ['www.baidu.com','www.python.org','http.jd.cn','www.py.en','www.abc.cn']
res = re.match('www.\w*.(com|cn|org)','www.baidu.com')
print(res.group())

for i in li:
    res = re.match(r'www(\.)\w*\1(com|cn|org)',i)
    try:
        print(res.group())
    except:
        print(f'{i}这个网址有错误')

# 高级用法
# search():扫描整个字符串并返回第一个成功匹配的对象，若匹配失败，则返回None
res = re.search('th','python')
print(res.group())

# findall():从头到尾匹配，找到所有匹配成功的数据，返回一个列表,没有匹配到就返回一个空列表
res = re.findall('\w','hello,python111')
print(res,type(res))

# 总结：match() 从头开始匹配，匹配成功返回match对象，通过group()进行提取，匹配失败就返回None，只匹配一次
       #search() 从头到尾匹配，匹配成功返回第一个成功匹配的对象，通过group()，匹配失败就返回None，只匹配一次
       # findall() 从头到尾匹配，匹配成功返回一个列表，匹配所有匹配成功的数据，，不需要通过group()进行提取，不能通过group()来提取

# sub(pattern,repl,string,count)
# pattern-正则表达式，代表需要被替换的，也就是字符串里面的旧内容
# repl-新内容
# string-新内容
# count-指定的替换次数
res = re.sub('python','world','hello python')
print(res)

res = re.sub('\d','2','这个月有30天',1)
print(res)



# split(pattern,string,maxsplit)
# pattern-正则表达式，代表需要被替换的，也就是字符串里面的旧内容
# string-新内容
# maxsplit-指定最大分割次数
res = re.split('ou','could you',1)     #['c', 'ldyou']  #没有设置次数就默认全部分割
print(res)

# 贪婪与非贪婪
# 贪婪匹配（默认）：在满足匹配时，匹配尽可能长的字符串
res = re.match('em*','emmmmmm')
print(res.group()) #emmmmmm
# 非贪婪匹配：在满足匹配时，匹配尽可能短的字符串，使用 ? 来表示表示非贪婪匹配
res = re.match('em*?','emmmmmm')
print(res.group()) #e

res = re.match('m*?','mmmm')
print(res.group())

# 原生字符串  正则表达式中，匹配字符串中的字符\需要\\\\,加入原生字符串,\\代表\
print(r"sixs\table")
res = re.match(r"\\\\\\",r"\\\game")
print(res.group())









