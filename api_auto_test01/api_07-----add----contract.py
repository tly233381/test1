from random import randint
import requests
from config import BASE_URL, HEADERS
from tools import get_token_func

#合同上传接口
token = get_token_func()
url = f'{BASE_URL}/api/common/upload'
hea =HEADERS.copy()
hea['Authorization'] = f'Bearer {token}'
files= {'file': open('./demo.PDF','rb')}
result1 = requests.post(url=url,files=files,headers=hea)
file_name = result1.json().get("fileName")
print("fileName：", file_name)
#新增合同
url = f'{BASE_URL}/api/contract'
hea = HEADERS.copy()
hea['Authorization'] = f'Bearer {token}'
json = {
    "name": "测试888",
    "phone": "13612341888",
    "contractNo": f"HT10{randint(100000,999999)}",
    "subject": "6",
    "courseId": 5,
    "channel": "0",
    "activityId": 77,
    "fileName": file_name
}

result2 = requests.post(url=url, headers=hea, json=json)
print(result2.status_code)
print(result2.json())