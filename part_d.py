#!/usr/bin/env python3
"""
Part D: 处理多个子数组查询
判断每个子数组是否满足 f(subarray) = g(subarray)
"""

import sys

# ---------- 线段树维护区间最大值 ----------
class SegTree:
    def __init__(self, data):
        self.n = len(data)
        self.tree = [0] * (4 * self.n)
        if self.n > 0:
            self._build(1, 0, self.n-1, data)
    
    def _build(self, node, l, r, data):
        if l == r:
            self.tree[node] = data[l]
            return
        mid = (l + r) // 2
        self._build(node*2, l, mid, data)
        self._build(node*2+1, mid+1, r, data)
        self.tree[node] = max(self.tree[node*2], self.tree[node*2+1])
    
    def query(self, ql, qr):
        if ql > qr:
            return 0
        return self._query(1, 0, self.n-1, ql, qr)
    
    def _query(self, node, l, r, ql, qr):
        if ql > r or qr < l:
            return 0
        if ql <= l and r <= qr:
            return self.tree[node]
        mid = (l + r) // 2
        left = self._query(node*2, l, mid, ql, qr)
        right = self._query(node*2+1, mid+1, r, ql, qr)
        return max(left, right)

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
    
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    q = int(next(it))
    
    queries = [(int(next(it)), int(next(it))) for _ in range(q)]
    
    # ---------- 预处理 ----------
    # 计算每个位置的delta值
    deltas = [0] * max(0, n-2)
    for i in range(n-2):
        deltas[i] = calculate_delta(arr, i)
    
    # 构建线段树
    st = SegTree(deltas)
    
    # ---------- 处理查询 ----------
    out_lines = []
    for l, r in queries:
        # 转换为0-based索引
        l0, r0 = l-1, r-1
        
        # 查询区间 [l0, r0-2] 的最大delta值
        start = l0
        end = min(r0-2, n-3)  # 确保不越界
        
        max_delta = 0
        if start <= end:
            max_delta = st.query(start, end)
        
        # 判断技能2是否有用
        # max_delta > 1 表示技能2有用，即 f ≠ g
        result = "Yes" if max_delta <= 1 else "No"
        out_lines.append(result)
    
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()