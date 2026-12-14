# Class 6: Software Engineering

掌握基于 Python 的现代化软件工程相关通识、Git 和 GitHub 的简要介绍及使用方法。

## 课程教案

### 多文件编程（15 分钟）

- 导入（import）驱动的多文件编程
- 不同文件模块中的变量作用域

### 依赖管理（20 分钟）

- 认识依赖
  - \* 依赖的安装位置与检索原理
  - 使用 requirements.txt 简单记录依赖项
  - Python 环境及其隔离、Python 虚拟环境
- 现代化 Python 项目
  - 使用 pyproject.toml 现代化地管理 Python 项目的依赖项
  - 使用 uv 来辅助依赖安装和虚拟环境的管理

```pwsh
# uv 在 Windows 的安装命令
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 代码质量（15 分钟）

- 测试的基本概念
  - 单元测试、集成测试和端到端测试
  - \* 使用 pytest 编写执行代码测试
- 代码格式化及类型检查
  - 使用 ruff 进行代码样式检查和修复

### 版本控制（40 分钟）

- 认识版本控制
  - 为什么需要有版本控制？
  - 学习 Git 基础（Git 是一种常见的版本控制系统）
    - 基础：仓库的初始化、分支和提交的基本操作
    - \** 进阶：重置（reset）、储藏（stash）、变基（rebase）、优选（cherry-pick）
- 认识代码托管平台
  - 为什么需要有代码托管平台？
  - 学习 GitHub 使用（GitHub 是一种常见的代码托管平台）

## 相关资料

- [Learning Git Branching 可视化教程](https://learngitbranching.js.org/?locale=zh_CN)
