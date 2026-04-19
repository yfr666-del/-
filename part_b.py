#!/usr/bin/env python3
"""
Part B: 判断 f(a) = g(a) 是否成立
即判断使用技能2能否减少操作次数
"""

import sys

def calculate_delta(arr, i):
    """计算交换arr[i]和arr[i+2]减少的逆序对数量"""
    if i + 2 >= len(arr):
        return 0
    
    x, y, z = arr[i], arr[i+1], arr[i+2]
    
    # 原始逆序对
    before = (x > y) + (x > z) + (y > z)
    
    # 交换后逆序对
    after = (z > y) + (z > x) + (y > x)
    
    return before - after

def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    # 计算最大delta值
    max_delta = 0
    for i in range(n - 2):
        delta = calculate_delta(arr, i)
        if delta > max_delta:
            max_delta = delta
    
    # 技能2有用条件：max_delta > 1
    # 因为技能2本身算一次操作，净减少 = delta - 1
    result = "Yes" if max_delta <= 1 else "No"
    print(result)

if __name__ == "__main__":
    solve()