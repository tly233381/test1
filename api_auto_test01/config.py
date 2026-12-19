"""
工程配置文件
"""
# 项目地址URL信息(提示:根据实际情况设置多个地址,通过注释和反注释的方式快速切换不同环境)
BASE_URL = 'http://kdtx-test.itheima.net' # 测试环境
# BASE_URL = 'http://kdtx-test.itheima.net' # 生产环境
# BASE_URL = 'http://kdtx-test.itheima.net' #
# BASE_URL = 'http://kdtx-test.itheima.net' #

# 公共请求头(避免被阿里云WAF拦截)1111111111111
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                  '(KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36'
}
