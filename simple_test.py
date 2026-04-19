#!/usr/bin/env python3
"""
简单测试脚本，避免编码问题
"""

import subprocess
import os

def run_test(program, input_data):
    """运行程序并返回输出"""
    result = subprocess.run(
        ['python', program],
        input=input_data,
        capture_output=True,
        text=True
    )
    return result.stdout.strip()

def test_all():
    """测试所有部分"""
    print("搬砖排序算法测试")
    print("=" * 50)
    
    # 测试Part A
    print("\n1. 测试 Part A (计算逆序对):")
    test_cases_a = [
        ("5\n4 2 3 1 5\n", "5"),
        ("3\n1 2 3\n", "0"),
        ("3\n3 2 1\n", "3"),
        ("4\n2 1 4 3\n", "2"),
    ]
    
    for i, (inp, exp) in enumerate(test_cases_a, 1):
        actual = run_test('part_a.py', inp)
        status = "PASS" if actual == exp else "FAIL"
        print(f"  测试 {i}: {status} (期望: {exp}, 实际: {actual})")
    
    # 测试Part B
    print("\n2. 测试 Part B (判断技能2是否有用):")
    test_cases_b = [
        ("5\n4 2 3 1 5\n", "Yes"),
        ("3\n1 2 3\n", "Yes"),
        ("3\n3 2 1\n", "No"),
        ("4\n2 1 4 3\n", "Yes"),
        ("3\n2 3 1\n", "Yes"),
    ]
    
    for i, (inp, exp) in enumerate(test_cases_b, 1):
        actual = run_test('part_b.py', inp)
        status = "PASS" if actual == exp else "FAIL"
        print(f"  测试 {i}: {status} (期望: {exp}, 实际: {actual})")
    
    # 测试Part C
    print("\n3. 测试 Part C (计算最小操作次数):")
    test_cases_c = [
        ("5\n4 2 3 1 5\n", "5"),
        ("3\n1 2 3\n", "0"),
        ("3\n3 2 1\n", "1"),
        ("4\n2 1 4 3\n", "2"),
        ("3\n2 3 1\n", "2"),
    ]
    
    for i, (inp, exp) in enumerate(test_cases_c, 1):
        actual = run_test('part_c.py', inp)
        status = "PASS" if actual == exp else "FAIL"
        print(f"  测试 {i}: {status} (期望: {exp}, 实际: {actual})")
    
    # 测试Part D
    print("\n4. 测试 Part D (子数组查询):")
    test_cases_d = [
        (
            "5\n4 2 3 1 5\n3\n2 4\n1 4\n1 5\n",
            "Yes\nYes\nYes"
        ),
        (
            "3\n3 2 1\n2\n1 3\n1 2\n",
            "No\nYes"
        ),
        (
            "4\n1 3 2 4\n2\n1 3\n2 4\n",
            "Yes\nYes"
        ),
        (
            "5\n5 4 3 2 1\n3\n1 3\n2 4\n3 5\n",
            "No\nNo\nNo"
        ),
    ]
    
    for i, (inp, exp) in enumerate(test_cases_d, 1):
        actual = run_test('part_d.py', inp)
        status = "PASS" if actual == exp else "FAIL"
        print(f"  测试 {i}: {status}")
        if actual != exp:
            print(f"     期望: {exp}")
            print(f"     实际: {actual}")
    
    print("\n测试完成!")

if __name__ == "__main__":
    test_all()