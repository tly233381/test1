import requests

from api01_cap_image import result
from config import HEADERS
# 1. 先获取验证码，拿到本次请求对应的 uuid
cap_url = "http://kdtx-test.itheima.net/api/captchaImage"
cap_result = requests.get(url=cap_url, headers=HEADERS)
uuid = cap_result.json().get('uuid')
print('😊' * 50)
# 2. 登录接口
url = "http://kdtx-test.itheima.net/api/login"
json = {
    "username": "admin",
    "password": "HM_2023_test",
    "code": "2",
    "uuid": uuid
}

# 关键：请求头必须带上 User-Agent（否则被 WAF 拦截返回 HTML，导致 .json() 报错）
hea = HEADERS.copy()
result1 = requests.post(json=json, headers=hea, url=url)
token = result1.json().get('token')
print('😊' * 50)
# print(result.json())
# print(result.status_code)


#3.新增课程
url = "http://kdtx-test.itheima.net/api/clues/course"
json = {
    "name": "测试开发飞跃课01",
    "subject": "6",
    "price": 899,
    "applicablePerson": "2",
    "info": "测试开发提升课01"
}
hea = HEADERS.copy()        # hea 现在是 {'User-Agent': 'Mozilla/5.0 ...'}
hea['Authorization'] = f'Bearer {token}'
result2 = requests.post(url = url ,json = json,headers=hea)
print(result.json())
print(result.status_code)
