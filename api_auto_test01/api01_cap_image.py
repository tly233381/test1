"""
生成图片验证码接口
"""

import config
# 1.导入库
import requests

from config import HEADERS

# 2.请求准备
url = 'http://kdtx-test.itheima.net//api/captchaImage'
# 3.发起请求
result = requests.get(url=url,headers=HEADERS)
# 查看响应结果
print(result.json())  # 查看json数据
print('😊' * 50)
print(result.text)  # 查看文本格式

