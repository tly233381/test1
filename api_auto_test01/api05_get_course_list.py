"""
查询课程列表接口
"""
# 导入模块
import requests

from config import BASE_URL, HEADERS
from tools import get_token_func

# 请求准备
# 获取登录token信息
token = get_token_func()

url = f'{BASE_URL}/api/clues/course/list?name=测试开发飞跃课01'
hea = HEADERS.copy()
hea['Authorization'] = f'Bearer {token}'
# headers = {'Authorization': f'Bearer {token}'}
# 发起请求
result = requests.get(url=url, headers=hea)
print(result.json())

