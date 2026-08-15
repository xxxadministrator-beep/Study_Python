# 1.安装-----pip install requests

# # 2.基本使用---百度
# import requests
# # 找到目标
# url = 'https://www.baidu.com/'
# 发送请求
# response = requests.get(url)
# print(response)
# # 打印响应
# print(response.text)#响应内容有乱码，requests模块会自动寻求一种解码方式去解码
# print(response.content.decode()) #默认UTF-8解码

#使用requests库保存保存图片
# 确定url
# url = 'https://ts2.tc.mm.bing.net/th/id/OIP-C.Pa0pS0MHQNbyYYnqjsLAtAHaFi?r=0&rs=1&pid=ImgDetMain&o=7&rm=3'
# 发送请求,获取响应
# res = requests.get(url)
# print(res.content)
# with open('2,jpg','wb') as f:
#     f.write(res.content)


# 用Pil打开并显示图片
# from PIL import Image  #先装第三方库Pillow
# img = Image.open("2,jpg")
# img.show()
# print(img.size)
# print(img.format)

# 其他属性
# response.text和response.content
# response.text:str类型，requests模块自动根据http头部对响应的编码作出有根据的推测
# response.content:bytes类型，可通过decode()解码    二进制数据

# import requests
# url = 'https://jw.swfu.edu.cn/jwglxt/logo/favicon.ico?t=1784624116218‘
# res = requests.get(url)
# print(res.content)
# with open('wb') as f:
#     f.write(res.content)

















