#!/usr/bin/env python3
"""
Part C: 计算使用两种技能的最小操作次数 g(a)
"""

import sys

class BIT:
    """树状数组（用于计算逆序对）"""
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)
    
    def update(self, i, delta):
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i
    
    def query(self, i):
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s

def count_inversions(arr):
    """计算逆序对数量"""
    # 离散化
    sorted_arr = sorted(arr)
    rank = {v: i+1 for i, v in enumerate(sorted_arr)}
    
    n = len(arr)
    bit = BIT(n)
    inv = 0
    
    for i in range(n-1, -1, -1):
        r = rank[arr[i]]
        inv += bit.query(r-1)
        bit.update(r, 1)
    
    return inv

def calculate_delta(arr, i):
    """计算交换arr[i]和arr[i+2]减少的逆序对数量"""
    if i + 2 >= len(arr):
        return 0
    
    x, y, z = arr[i], arr[i+1], arr[i+2]
    before = (x > y) + (x > z) + (y > z)
    after = (z > y) + (z > x) + (y > x)
    return before - after

def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    # 计算 f(a)
    f_a = count_inversions(arr)
    
    # 计算最大delta值
    max_delta = 0
    for i in range(n - 2):
        delta = calculate_delta(arr, i)
        if delta > max_delta:
            max_delta = delta
    
    # 计算 g(a) = f(a) - max(0, max_delta - 1)
    reduction = max(0, max_delta - 1)
    g_a = f_a - reduction
    
    print(g_a)

if __name__ == "__main__":
    solve()