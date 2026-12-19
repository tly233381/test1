"""
cookie的处理
"""
import requests

# 获取图片验证码
# 请求准备
url = 'http://121.43.169.97:8081/common/public/verifycode1/0.123456'
# 发起请求
result1 = requests.get(url=url)
print(result1.status_code)
# print(result1.json()) # 提示: 如果响应结果提示为 JSONDecodeError, 表示该请求的响应结果非JSON格式!
# 实际响应结果为图片
# print(result1.content) # content: 内容,可以用于显示图片类型数据
# 获取图片验证码cookie信息
# print(result1.cookies)
cookie = result1.cookies
# 获取图片验证码图片
# with open('./code.png', 'wb') as f:
#     f.write(result1.content)

# 获取短信验证码
# 请求准备
url = 'http://121.43.169.97:8081/member/public/sendSms'
# headers = {'Content-Type': 'application/x-www-form-urlencoded'} # 如果使用data传值,该请求头类型也可以省略
data = {
    'phone': '13812344321',
    'imgVerifyCode': '8888',
    'type': 'reg'
}
# 发起请求
# result2 = requests.post(url=url, headers=headers, data=data)
result2 = requests.post(url=url, data=data, cookies=cookie)
print(result2.status_code)
print(result2.json())
 
