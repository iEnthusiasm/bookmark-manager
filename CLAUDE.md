# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

这是一个基于 Flask 的个人书签管理器 Web 应用。

## Tech Stack

- 后端: Python + Flask
- 数据存储: 本地 JSON 文件 (bookmarks.json)
- 前端: 原生 HTML + CSS + JavaScript (无框架)
- 测试: Python unittest 框架

## Project Structure

```
bookmark-manager/
├── app.py              # Flask 主应用入口
├── test_app.py         # 单元测试文件
├── requirements.txt    # Python 依赖
├── bookmarks.json      # 数据存储文件（自动生成）
├── templates/
│   └── index.html      # 前端 HTML 模板
└── static/
    └── style.css       # 样式文件
```

## Setup & Development

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行应用

```bash
python app.py
```

应用会在 `http://localhost:5000` 启动。

### 运行测试

```bash
# 运行所有测试
python -m unittest test_app.py -v

# 运行单个测试
python -m unittest test_app.TestBookmarkApp.test_add_bookmark_success
```

## Features

1. 展示所有书签（标题、URL、标签、添加时间、访问次数）
2. 添加新书签（标题、URL、标签支持多个用逗号分隔，自动添加 https 前缀）
3. 删除书签
4. 关键词搜索（支持搜索标题和标签，不区分大小写）
5. 访问次数统计（每次点击书签链接自动 +1）
