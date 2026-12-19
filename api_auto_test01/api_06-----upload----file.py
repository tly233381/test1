import requests

from config import BASE_URL, HEADERS
from tools import get_token_func

token = get_token_func()

url = f'{BASE_URL}/api/common/upload'

hea =HEADERS.copy()
hea['Authorization'] = f'Bearer {token}'
# hea['Content-Type'] = 'multipart/form-data'
files= {'file': open('./demo.PDF','rb')}

result = requests.post(url=url,files=files,headers=hea)

print(result.status_code)
print(result.json())