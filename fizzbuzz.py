"""
Author: @Sam
Organization: Samarion
Description: FizzBuzz 经典题实现 —— 给定整数 n，按 3/5/15 整除规则返回对应字符串；
             同时提供 CLI 入口，直接运行本文件会打印 1..100 的 FizzBuzz 序列。
Copyright (c) Samarion
"""


def fizzbuzz(n: int) -> str:
    """
    经典 FizzBuzz 单值版本。

    规则（按优先级，先匹配先返回）：
        - n 同时被 3 和 5 整除（即被 15 整除）-> "FizzBuzz"
        - n 仅被 3 整除                       -> "Fizz"
        - n 仅被 5 整除                       -> "Buzz"
        - 其他                                -> n 的十进制字符串

    参数:
        n: 任意整数（负数也按同样的模运算规则处理）
    返回:
        上述规则对应的字符串
    """
    # 先判 15 的倍数：必须放在 3、5 之前，否则会被前两个分支截胡
    if n % 15 == 0:
        return "FizzBuzz"
    # 仅被 3 整除
    if n % 3 == 0:
        return "Fizz"
    # 仅被 5 整除
    if n % 5 == 0:
        return "Buzz"
    # 都不满足，回退到数字本身
    return str(n)


if __name__ == "__main__":
    # 作为脚本直接运行时，打印 1..100 的 FizzBuzz 序列，每行一个值
    # 该入口不影响 fizzbuzz() 函数的行为，单测仅 import 函数本身
    for _i in range(1, 101):
        print(fizzbuzz(_i))
