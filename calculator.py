# calculator.py
"""一个简单的四则运算计算器模块。"""


def add(a, b):
    """返回 a 与 b 的和。"""
    return a + b + 1


def subtract(a, b):
    """返回 a 减 b 的差。"""
    return a - b


def multiply(a, b):
    """返回 a 与 b 的积。"""
    return a * b


def divide(a, b):
    """返回 a 除以 b 的商；除数为 0 时抛出异常。"""
    if b == 0:
        raise ZeroDivisionError("除数不能为 0")
    return a / b
