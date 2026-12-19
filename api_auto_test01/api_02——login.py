import requests

from api01_cap_image import result
from config import HEADERS

# url = "http://kdtx-test.itheima.net/api/login"
# result = requests.get(url = url ,headers = HEADERS)
# json= {
#     "username": "manager",
#     "password": "123456",
#     "code": "2",
#     "uuid": "a5762bc30ec74055a58dba2c63b01087"
# }
# hea = {'Content-Type':'application/json'}
#
# result = requests.post(json = json ,headers = hea ,url = url )
# print(result.json())
# print(result.status_code)



# 1. 先获取验证码，拿到本次请求对应的 uuid
cap_url = "http://kdtx-test.itheima.net/api/captchaImage"
cap_result = requests.get(url=cap_url, headers=HEADERS)
uuid = cap_result.json().get('uuid')

# 2. 登录接口
url = "http://kdtx-test.itheima.net/api/login"
json = {
    "username": "admin",
    "password": "HM_2023_test",
    "code": "2",
    "uuid": uuid
}

# 关键：请求头必须带上 User-Agent（否则被 WAF 拦截返回 HTML，导致 .json() 报错）
hea = HEADERS.copy()          # hea 现在是 {'User-Agent': 'Mozilla/5.0 ...'}
hea['Content-Type'] = 'application/json'   # 在这个“已有的字典”上，新增一个键

result = requests.post(json=json, headers=hea, url=url)

print(result.json())
print(result.status_code)


