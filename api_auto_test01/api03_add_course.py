"""
新增课程接口
"""
# 1.导入库
import requests

# 生成验证码接口
url = 'http://kdtx-test.itheima.net/api/captchaImage'
result1 = requests.get(url=url)
# 获取uuid
uuid = result1.json().get('uuid')

# 登录接口
url = 'http://kdtx-test.itheima.net/api/login'
json = {
    "username": "admin",
    "password": "HM_2023_test",
    "code": "2",
    "uuid": uuid
}
# headers = {'Content-Type': 'application/json'}
# result2 = requests.post(url=url, json=json, headers=headers)
result2 = requests.post(url=url, json=json)
# print(result2.json())
# print(result2.status_code)  # 响应状态码
# 获取登录的token
token = result2.json().get('token')

# print('😊' * 50)

# 2.请求准备
url = 'http://kdtx-test.itheima.net/api/clues/course'
json = {
    "name": "测试测试测试01",
    "subject": "6",
    "price": 9999,
    "applicablePerson": "2",
    "info": "测试开发提升课01"
}
# headers = {'Authorization': f'Bearer {token}', # 通过字符串拼接传递token值
#            'Content-Type': 'application/json'}
headers = {'Authorization': f'Bearer {token}'}  # 通过字符串拼接传递token值
# 提示:如果在请求参数中使用了json数据,则requests库会自动设置headers为json类型,可以省略不写!
# 3.发起请求
result3 = requests.post(url=url, json=json, headers=headers)
# 查看响应结果
print(result3.status_code)  # 状态码
print(result3.json())  # json
