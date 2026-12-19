"""
登录接口
"""
# 1.导入库
import requests

# 生成验证码
url = 'http://kdtx-test.itheima.net/api/captchaImage'
result = requests.get(url=url)
print(result.json())
# 获取uuid
uuid = result.json().get('uuid')

print('😊' * 50)

# 2.请求准备
url = 'http://kdtx-test.itheima.net/api/login'
json = {
    "username": "admin",
    "password": "HM_2023_test",
    "code": "2",
    # "uuid": "a5762bc30ec74055a58dba2c63b01087"
    "uuid": uuid
}
headers = {'Content-Type': 'application/json'}
# 3.发起请求
result = requests.post(url=url, json=json, headers=headers)
print(result.json())
print(result.status_code)  # 响应状态码
