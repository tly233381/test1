"""
requests库中session的使用
"""
import requests

# 实例化会话对象
# 提示: 如果接口请求中需要手动管理cookie信息,可以考虑使用会话对象发起请求,可以自动管理cookie信息
session = requests.Session()
# 获取图片验证码
url = 'http://121.43.169.97:8081/common/public/verifycode1/0.123456'
# result1 = requests.get(url=url)
result1 = session.post(url=url)
print(result1.content)

# 获取短信验证码
url = 'http://121.43.169.97:8081/member/public/sendSms'
data = {
    'phone': '13812344321',
    'imgVerifyCode': '8888',
    'type': 'reg'
}

# result2 = requests.post(url=url, data=data, cookies=cookie)
result2 = session.post(url=url, data=data)
print(result2.status_code)
print(result2.json())
