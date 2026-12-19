"""
工程配置文件的使用
"""
# 1.导入库
import requests

from config import BASE_URL

# 生成验证码接口
# url = 'http://kdtx-test.itheima.net/api/captchaImage'
url = f'{BASE_URL}/api/captchaImage'
result1 = requests.get(url=url)
uuid = result1.json().get('uuid')

# 登录接口
# url = 'http://kdtx-test.itheima.net/api/login'
url = f'{BASE_URL}/api/login'
json = {
    "username": "admin",
    "password": "HM_2023_test",
    "code": "2",
    "uuid": uuid
}
result2 = requests.post(url=url, json=json)
token = result2.json().get('token')

# 新增课程接口
# url = 'http://kdtx-test.itheima.net/api/clues/course'
url = f'{BASE_URL}/api/clues/course'
json = {
    "name": "测试测试测试01",
    "subject": "6",
    "price": 9999,
    "applicablePerson": "2",
    "info": "测试开发提升课01"
}
headers = {'Authorization': f'Bearer {token}'}
result3 = requests.post(url=url, json=json, headers=headers)
print(result3.status_code)
print(result3.json())
