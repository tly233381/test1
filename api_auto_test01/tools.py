"""
工具模块
"""
import requests

from config import HEADERS


# 封装生成验证码&登录接口函数
def get_token_func():
    """生成验证码&登录接口函数"""
    # 生成验证码接口
    # url = 'http://kdtx-test.itheima.net/api/captchaImage'
    # result = requests.get(url=url)
    # # 获取uuid
    # uuid = result.json().get('uuid')
    cap_url = "http://kdtx-test.itheima.net/api/captchaImage"
    cap_result = requests.get(url=cap_url, headers=HEADERS)
    uuid = cap_result.json().get('uuid')
    # 登录接口
    url = "http://kdtx-test.itheima.net/api/login"
    json = {
        "username": "admin",
        "password": "HM_2023_test",
        "code": "2",
        "uuid": uuid
    }

    # 关键：请求头必须带上 User-Agent（否则被 WAF 拦截返回 HTML，导致 .json() 报错）
    hea = HEADERS.copy()  # hea 现在是 {'User-Agent': 'Mozilla/5.0 ...'}
    hea['Content-Type'] = 'application/json'  # 在这个“已有的字典”上，新增一个键

    result = requests.post(json=json, headers=hea, url=url)
    return result.json().get('token')
    # url = 'http://kdtx-test.itheima.net/api/login'
    # json = {
    #     "username": "admin",
    #     "password": "HM_2023_test",
    #     "code": "2",
    #     # "uuid": "a5762bc30ec74055a58dba2c63b01087"
    #     "uuid": uuid
    # }
    # headers = {'Content-Type': 'application/json'}
    # headers = HEADERS.copy()
    #
    # result = requests.post(url=url, json=json, headers=headers)
    # return result.json().get('token')


if __name__ == '__main__':
    # 调试当前模块内代码时使用
    print(get_token_func())
