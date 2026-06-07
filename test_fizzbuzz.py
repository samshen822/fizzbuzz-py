"""
Author: @Sam
Organization: Samarion
Description: fizzbuzz.fizzbuzz() 的单元测试，覆盖 15/3/5 三种整除分支以及普通数字回退分支。
Copyright (c) Samarion
"""
import unittest

from fizzbuzz import fizzbuzz


class TestFizzBuzz(unittest.TestCase):
    """FizzBuzz 函数的分支覆盖测试集合。"""

    def test_fizzbuzz_multiple_of_15(self):
        """验证 15 的倍数返回 "FizzBuzz"（必须先于 3、5 分支命中）。"""
        self.assertEqual(fizzbuzz(15), "FizzBuzz")
        self.assertEqual(fizzbuzz(30), "FizzBuzz")

    def test_fizz_multiple_of_3(self):
        """验证仅被 3 整除（非 15 倍数）时返回 "Fizz"。"""
        self.assertEqual(fizzbuzz(3), "Fizz")
        self.assertEqual(fizzbuzz(9), "Fizz")

    def test_buzz_multiple_of_5(self):
        """验证仅被 5 整除（非 15 倍数）时返回 "Buzz"。"""
        self.assertEqual(fizzbuzz(5), "Buzz")
        self.assertEqual(fizzbuzz(20), "Buzz")

    def test_plain_number(self):
        """验证既不被 3 也不被 5 整除的普通数字返回其十进制字符串形式。"""
        self.assertEqual(fizzbuzz(1), "1")
        self.assertEqual(fizzbuzz(7), "7")


if __name__ == "__main__":
    unittest.main()
