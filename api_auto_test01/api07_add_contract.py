"""
新增合同接口
"""
import requests
from random import randint
from config import BASE_URL
from tools import get_token_func

# 上传合同接口
token = get_token_func()
url = f'{BASE_URL}/api/common/upload'
headers = {'Authorization': f'Bearer {token}'}
files = {'file': open('./demo.pdf', 'rb')}
result1 = requests.post(url=url, headers=headers, files=files)
# 获取上传后的合同文件名称
file_name = result1.json().get('fileName')

# 请求准备
url = f'{BASE_URL}/api/contract'
headers = {'Authorization': f'Bearer {token}'}
json = {
    "name": "测试888",
    "phone": "13612341888",
    # "contractNo": "HT10012004",
    "contractNo": f"HT10{randint(100000, 999999)}",  # 通过随机数自动生成不同的合同编号
    "subject": "6",
    "courseId": 99,
    "channel": "0",
    "activityId": 77,
    # "fileName": "/profile/upload/2023/01/05/86e5a3b8-b08c-470c-a17d-71375c3a8b9f.pdf"
    "fileName": file_name
}
# 发起请求
result2 = requests.post(url=url, headers=headers, json=json)
print(result2.status_code)
print(result2.json())
