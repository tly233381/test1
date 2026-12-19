"""
pytest测试配置文件:文件名是固定写法
"""
import pytest


@pytest.fixture(scope='class')  # 设置class级别,指定scope='class'即可
def demo_func():
    """示例函数:前置函数"""
    print('\n 前置操作')  # 在 yield 之前的所有代码均为前置操作
    # return {'name': '张三', 'age': 18}
    yield {'name': '张三', 'age': 18}  # yield: 后跟数据可以起到和return关键字一样的作用
    print('\n 后置操作')  # 在 yield 之前的所有代码均为后置操作
