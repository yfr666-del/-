#!/usr/bin/env python3
"""
搬砖排序算法解决方案 - 安装脚本
"""

from setuptools import setup, find_packages

with open("README_github.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="brick-sort-solution",
    version="1.0.0",
    author="小龙虾助手",
    author_email="",
    description="高效的搬砖排序算法竞赛解决方案",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/<your-username>/熬测修改",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Education",
        "Intended Audience :: Education",
        "Intended Audience :: Developers",
    ],
    python_requires=">=3.6",
    entry_points={
        "console_scripts": [
            "brick-sort-a=part_a:main",
            "brick-sort-b=part_b:main",
            "brick-sort-c=part_c:main",
            "brick-sort-d=part_d:main",
            "brick-sort-test=simple_test:main",
        ],
    },
)