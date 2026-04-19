# 搬砖排序算法解决方案 🧱

[![Python](https://img.shields.io/badge/Python-3.6%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-Repository-black)](https://github.com/你的用户名/熬测修改)
![GitHub last commit](https://img.shields.io/github/last-commit/你的用户名/熬测修改)
![GitHub repo size](https://img.shields.io/github/repo-size/你的用户名/熬测修改)

一个高效的算法竞赛解决方案，用于解决"搬砖排序"问题。包含完整的算法分析、代码实现和测试用例。

## 📋 问题描述

给定一个长度为 n 的数组 a，有两种操作：
1. **技能1**：交换相邻两个元素
2. **技能2**：交换相隔一个位置的元素 a[i] 和 a[i+2]

定义：
- `f(a)` = 只使用技能1将数组排序所需的最小操作次数
- `g(a)` = 可以使用两种技能将数组排序所需的最小操作次数

需要解决四个问题：
1. **Part A**: 计算 `f(a)`
2. **Part B**: 判断 `f(a) = g(a)` 是否成立
3. **Part C**: 计算 `g(a)`
4. **Part D**: 对于多个查询 `[l, r]`，判断子数组 `a[l..r]` 是否满足 `f = g`

## 🎯 算法核心

### 关键洞察
1. **技能1对应逆序对数量**：`f(a) = 逆序对数量`
2. **技能2的效果**：交换 `a[i]` 和 `a[i+2]` 最多减少3个逆序对
3. **技能2有效条件**：当且仅当存在完全逆序三元组 `a[i] > a[i+1] > a[i+2]`
4. **最优策略**：最多使用一次技能2，选择能减少最多逆序对的位置

### 数学公式
- `Δ(i) = 交换 a[i] 和 a[i+2] 减少的逆序对数量`
- `g(a) = f(a) - max(0, max_Δ - 1)`

## 📁 项目结构

```
搬砖排序_完整解决方案/
├── part_a.py              # Part A: 计算逆序对数量
├── part_b.py              # Part B: 判断技能2是否有用
├── part_c.py              # Part C: 计算最小操作次数
├── part_d.py              # Part D: 处理子数组查询
├── simple_test.py         # 自动化测试脚本
├── README.md              # 本文件
├── 搬砖排序_完整代码文档.md  # 完整代码文档
└── 使用说明.txt           # 快速使用指南
```

## 🚀 快速开始

### 环境要求
- Python 3.6+

### 安装与运行
```bash
# 克隆仓库
git clone https://github.com/<your-username>/熬测修改.git
cd 熬测修改

# 运行测试
python simple_test.py

# 单独运行各部分
python part_a.py
python part_b.py
python part_c.py
python part_d.py
```

### 输入输出示例

#### Part A
```bash
输入：
5
4 2 3 1 5

输出：
5
```

#### Part B
```bash
输入：
5
4 2 3 1 5

输出：
Yes
```

#### Part C
```bash
输入：
5
4 2 3 1 5

输出：
5
```

#### Part D
```bash
输入：
5
4 2 3 1 5
3
2 4
1 4
1 5

输出：
Yes
Yes
Yes
```

## 📊 算法复杂度

| 部分 | 时间复杂度 | 空间复杂度 | 核心算法 |
|------|------------|------------|----------|
| Part A | O(n log n) | O(n) | 树状数组 |
| Part B | O(n) | O(1) | 线性扫描 |
| Part C | O(n log n) | O(n) | 树状数组 |
| Part D | O(n + q log n) | O(n) | 线段树 |

## 🧪 测试验证

运行完整的测试套件：
```bash
python simple_test.py
```

测试输出示例：
```
搬砖排序算法测试
==================================================

1. 测试 Part A (计算逆序对):
  测试 1: PASS (期望: 5, 实际: 5)
  测试 2: PASS (期望: 0, 实际: 0)
  ...

2. 测试 Part B (判断技能2是否有用):
  测试 1: PASS (期望: Yes, 实际: Yes)
  测试 2: PASS (期望: No, 实际: No)
  ...

3. 测试 Part C (计算最小操作次数):
  测试 1: PASS (期望: 5, 实际: 5)
  测试 2: PASS (期望: 1, 实际: 1)
  ...

4. 测试 Part D (子数组查询):
  测试 1: PASS
  测试 2: PASS
  ...

测试完成!
```

## 🔧 代码详解

### Part A: 计算逆序对
```python
# 使用树状数组高效计算逆序对
def count_inversions(arr):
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
```

### Part B: 判断技能2有效性
```python
def calculate_delta(arr, i):
    x, y, z = arr[i], arr[i+1], arr[i+2]
    before = (x > y) + (x > z) + (y > z)
    after = (z > y) + (z > x) + (y > x)
    return before - after
```

### Part D: 线段树查询
```python
class SegTree:
    def __init__(self, data):
        self.n = len(data)
        self.tree = [0] * (4 * self.n)
        self._build(1, 0, self.n-1, data)
    
    def query(self, ql, qr):
        return self._query(1, 0, self.n-1, ql, qr)
```

## 📈 性能特点

1. **高效性**：所有算法都在合理的时间复杂度内
2. **可扩展性**：支持大数据量（n ≤ 10^5）
3. **鲁棒性**：处理各种边界情况
4. **模块化**：各部分独立，便于维护和扩展

## 🎓 学习价值

1. **算法设计**：如何将实际问题转化为数学模型
2. **数据结构应用**：树状数组和线段树的实战应用
3. **优化技巧**：从暴力解法到高效算法的优化过程
4. **测试驱动**：完整的测试用例和验证方法

## 🤝 贡献指南

欢迎贡献代码、报告问题或提出改进建议！

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- 感谢算法竞赛社区提供的灵感
- 感谢所有贡献者的支持

## 📞 联系方式

如有问题或建议，请通过 GitHub Issues 提交。

---
**小龙虾助手 🦞** - 让算法学习更有趣！