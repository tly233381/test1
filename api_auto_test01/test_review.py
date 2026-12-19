"""
pytest使用回顾
"""
import pytest


# @pytest.fixture()  # 默认为function级别,可以省略不写
# # @pytest.fixture(scope='function')
# # @pytest.fixture(scope='class')  # 设置class级别,指定scope='class'即可
# def demo_func():
#     """示例函数:前置函数"""
#     print('\n 前置操作')  # 在 yield 之前的所有代码均为前置操作
#     # return {'name': '张三', 'age': 18}
#     yield {'name': '张三', 'age': 18}  # yield: 后跟数据可以起到和return关键字一样的作用
#     # print('\n 后置操作')  # 在 yield 之前的所有代码均为后置操作


class TestDemo:
    """示例测试类"""

    def test1_demo_method(self, demo_func):
        """示例测试方法1"""
        print(f'测试方法1:姓名:{demo_func.get('name')}')

    def test2_demo_method(self, demo_func):
        """示例测试方法2"""
        print(f'测试方法2:年龄:{demo_func.get('age')}')
