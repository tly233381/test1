"""
上传合同接口
"""
import requests

from config import BASE_URL
from tools import get_token_func

# 请求准备
# 获取登录token
token = get_token_func()

url = f'{BASE_URL}/api/common/upload'
# headers = {'Authorization': f'Bearer {token}',
#            'Content-Type': 'multipart/form-data'}
# 注意: 使用 files 参数时, requests 库会自动添加 'Content-Type': 'multipart/form-data'类型,不必再手动添加,否则会报错!
headers = {'Authorization': f'Bearer {token}'}
files = {'file': open('./demo.pdf', 'rb')}  # 说明:rb 以二进制的方式读取
# 发起请求
result = requests.post(url=url, headers=headers, files=files)
print(result.status_code)
print(result.json())
