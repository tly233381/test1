import requests

url = 'http://121.43.169.97:8081/common/public/verifycode1/0.123456'
result1 =requests.get(url = url )
print(result1.status_code)
cookie = result1.cookies

url = 'http://121.43.169.97:8081/member/public/sendSms'
data = {
    'phone':'13812344321',
    'imgVerifyCode':'8888',
    'type':'reg'
}

result2= requests.post(url = url ,data=data,cookies=cookie)
print(result2.status_code)
print(result2.json())