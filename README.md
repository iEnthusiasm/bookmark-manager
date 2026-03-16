# 个人书签管理器

一个简洁美观的个人书签管理器 Web 应用，使用 Python + Flask 构建。

## 功能特性

- 📚 **书签管理** - 添加、删除书签
- 🏷️ **标签分类** - 为书签添加多个标签
- 🔍 **快速搜索** - 支持按标题和标签搜索
- 📊 **访问统计** - 自动记录书签访问次数
- 🎨 **精美界面** - 现代化的 UI 设计，流畅的交互动画
- 💾 **本地存储** - 使用 JSON 文件存储数据，无需数据库

## 技术栈

- **后端**: Python 3 + Flask
- **前端**: 原生 HTML + CSS + JavaScript
- **数据存储**: JSON 文件

## 快速开始

### 环境要求

- Python 3.7+

### 安装与运行

1. 克隆或下载本项目

```bash
cd bookmark-manager
```

2. 安装依赖

```bash
pip install -r requirements.txt
```

3. 运行应用

```bash
python app.py
```

4. 打开浏览器访问 `http://localhost:5000`

## 使用说明

### 添加书签

1. 在页面顶部的表单中填写：
   - **标题**: 书签的名称
   - **URL**: 网站地址（自动添加 https:// 前缀）
   - **标签**: 多个标签用逗号分隔

2. 点击「添加书签」按钮

### 搜索书签

在搜索框中输入关键词，可同时搜索标题和标签（不区分大小写）。

### 删除书签

点击书签卡片右上角的「删除」按钮。

## 项目结构

```
bookmark-manager/
├── app.py              # Flask 主应用入口
├── test_app.py         # 单元测试文件
├── requirements.txt    # Python 依赖
├── .gitignore        # Git 忽略文件
├── bookmarks.json      # 数据存储文件（自动生成）
├── templates/
│   └── index.html      # 前端 HTML 模板
└── static/
    └── style.css       # 样式文件
```

## 运行测试

```bash
# 运行所有测试
python -m unittest test_app.py -v

# 运行单个测试
python -m unittest test_app.TestBookmarkApp.test_add_bookmark_success
```

## 截图

（可在此处添加应用截图）

## 许可证

MIT License
