#!/usr/bin/env python3
"""
Part A: 计算只使用技能1的最小操作次数 f(a)
"""

import sys

class BIT:
    """树状数组"""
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
    """计算逆序对数量 O(n log n)"""
    # 离散化
    sorted_arr = sorted(arr)
    rank = {v: i+1 for i, v in enumerate(sorted_arr)}
    
    n = len(arr)
    bit = BIT(n)
    inv = 0
    
    # 从右向左遍历
    for i in range(n-1, -1, -1):
        r = rank[arr[i]]
        inv += bit.query(r-1)  # 比arr[i]小的元素数量
        bit.update(r, 1)
    
    return inv

def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    
    result = count_inversions(arr)
    print(result)

if __name__ == "__main__":
    solve()