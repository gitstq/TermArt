<div align="center">

# 🎨 TermArt

**A Powerful Terminal ASCII Art Generator with TUI Interface**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/gitstq/TermArt?style=social)](https://github.com/gitstq/TermArt)

**[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)**

Convert text and images to beautiful ASCII art with multiple styles, colors, and an interactive TUI interface.

</div>

---

<a name="english"></a>
## 📖 English

### 🎉 Introduction

**TermArt** is a powerful command-line tool that converts text and images into stunning ASCII art. Whether you're creating terminal banners, documentation headers, or just having fun with ASCII art, TermArt provides an intuitive interface with multiple styles and customization options.

**Key Highlights:**
- 🚀 **Fast & Lightweight** - Pure Python implementation with minimal dependencies
- 🎨 **Multiple Styles** - 10+ predefined ASCII art styles
- 🖼️ **Image Support** - Convert images to ASCII art with color support
- 🌈 **Color Output** - ANSI color support for vibrant results
- 💻 **Interactive TUI** - Beautiful terminal user interface for real-time preview
- 📋 **Clipboard Support** - Copy results directly to clipboard

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| **Text to ASCII** | Convert any text to large ASCII art letters |
| **Image to ASCII** | Transform images into character-based art |
| **Banner Generator** | Create eye-catching terminal banners |
| **Box Drawing** | Wrap text in decorative boxes |
| **Rainbow Text** | Add gradient colors to your output |
| **Multiple Styles** | Block, Shadow, Outline, Dots, Gradient, and more |

### 🚀 Quick Start

#### Requirements
- Python 3.8 or higher
- pip package manager

#### Installation

```bash
# Install from PyPI (recommended)
pip install termart

# Or install from source
git clone https://github.com/gitstq/TermArt.git
cd TermArt
pip install -e .
```

#### Basic Usage

```bash
# Convert text to ASCII art
termart text "Hello World"

# Use a specific style
termart text "Hello" --style block

# Add color
termart text "Welcome" --color cyan

# Convert an image
termart image photo.png --width 80

# Create a banner
termart banner "Welcome" --char "#"

# Create a box
termart box "Important Message" --style double

# Rainbow text
termart rainbow "Amazing!"

# List available styles
termart styles

# List available colors
termart colors
```

### 📖 Detailed Usage Guide

#### Text Styles

| Style | Description | Best For |
|-------|-------------|----------|
| `standard` | Classic ASCII characters | General use |
| `block` | Bold block characters | High visibility |
| `shadow` | Shadow effect characters | Artistic output |
| `outline` | Border-style characters | Clean outlines |
| `dots` | Dot-matrix style | Subtle effects |
| `gradient` | Smooth gradient | Image conversion |
| `minimal` | Minimal characters | Clean output |
| `binary` | 0s and 1s | Tech themes |

#### Image Conversion

```bash
# Basic image conversion
termart image photo.png

# Custom width
termart image photo.png --width 120

# Colored output
termart image photo.png --colored

# Invert for light backgrounds
termart image photo.png --invert

# Save to file
termart image photo.png --output art.txt
```

#### Interactive TUI Mode

```bash
# Launch the interactive TUI
termart tui
```

The TUI provides:
- Real-time preview
- Style selection
- Color picker
- Copy to clipboard
- Save to file

### 💡 Design Philosophy

TermArt was designed with these principles:

1. **Simplicity First** - Easy to use with sensible defaults
2. **Extensibility** - Modular architecture for adding new styles
3. **Performance** - Fast processing even for large images
4. **Cross-Platform** - Works on Windows, macOS, and Linux

### 📦 Packaging & Deployment

#### Build the package

```bash
# Install build tools
pip install build

# Build the package
python -m build
```

#### Distribution files

- `dist/termart-1.0.0-py3-none-any.whl` - Wheel package
- `dist/termart-1.0.0.tar.gz` - Source distribution

### 🤝 Contributing

We welcome contributions! Here's how to get started:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

**Coding Standards:**
- Follow PEP 8 style guidelines
- Add tests for new features
- Update documentation

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
## 📖 简体中文

### 🎉 项目介绍

**TermArt** 是一款强大的命令行工具，可以将文本和图片转换为精美的ASCII艺术。无论您是创建终端横幅、文档标题，还是单纯享受ASCII艺术的乐趣，TermArt都能提供直观的界面和多种风格选择。

**核心亮点：**
- 🚀 **快速轻量** - 纯Python实现，依赖极少
- 🎨 **多种风格** - 10+种预定义ASCII艺术风格
- 🖼️ **图片支持** - 将图片转换为ASCII艺术，支持彩色
- 🌈 **彩色输出** - ANSI颜色支持，输出更加生动
- 💻 **交互式TUI** - 美观的终端用户界面，实时预览
- 📋 **剪贴板支持** - 直接复制结果到剪贴板

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| **文本转ASCII** | 将任意文本转换为大型ASCII艺术字母 |
| **图片转ASCII** | 将图片转换为字符艺术 |
| **横幅生成器** | 创建引人注目的终端横幅 |
| **方框绘制** | 用装饰性方框包裹文本 |
| **彩虹文本** | 为输出添加渐变颜色 |
| **多种风格** | Block、Shadow、Outline、Dots、Gradient等 |

### 🚀 快速开始

#### 环境要求
- Python 3.8 或更高版本
- pip 包管理器

#### 安装方法

```bash
# 从PyPI安装（推荐）
pip install termart

# 或从源码安装
git clone https://github.com/gitstq/TermArt.git
cd TermArt
pip install -e .
```

#### 基本用法

```bash
# 将文本转换为ASCII艺术
termart text "你好世界"

# 使用特定风格
termart text "你好" --style block

# 添加颜色
termart text "欢迎" --color cyan

# 转换图片
termart image photo.png --width 80

# 创建横幅
termart banner "欢迎" --char "#"

# 创建方框
termart box "重要消息" --style double

# 彩虹文本
termart rainbow "太棒了！"

# 列出可用风格
termart styles

# 列出可用颜色
termart colors
```

### 📖 详细使用指南

#### 文本风格

| 风格 | 描述 | 适用场景 |
|------|------|----------|
| `standard` | 经典ASCII字符 | 通用 |
| `block` | 粗体方块字符 | 高可见度 |
| `shadow` | 阴影效果字符 | 艺术输出 |
| `outline` | 边框风格字符 | 清晰轮廓 |
| `dots` | 点阵风格 | 细腻效果 |
| `gradient` | 平滑渐变 | 图片转换 |
| `minimal` | 极简字符 | 简洁输出 |
| `binary` | 0和1字符 | 科技主题 |

#### 图片转换

```bash
# 基本图片转换
termart image photo.png

# 自定义宽度
termart image photo.png --width 120

# 彩色输出
termart image photo.png --colored

# 反转（适用于浅色背景）
termart image photo.png --invert

# 保存到文件
termart image photo.png --output art.txt
```

#### 交互式TUI模式

```bash
# 启动交互式TUI
termart tui
```

TUI提供：
- 实时预览
- 风格选择
- 颜色选择器
- 复制到剪贴板
- 保存到文件

### 💡 设计思路

TermArt的设计遵循以下原则：

1. **简约优先** - 易于使用，默认配置合理
2. **可扩展性** - 模块化架构，便于添加新风格
3. **高性能** - 即使处理大型图片也快速高效
4. **跨平台** - 支持Windows、macOS和Linux

### 📦 打包与部署

#### 构建包

```bash
# 安装构建工具
pip install build

# 构建包
python -m build
```

#### 分发文件

- `dist/termart-1.0.0-py3-none-any.whl` - Wheel包
- `dist/termart-1.0.0.tar.gz` - 源码分发包

### 🤝 贡献指南

欢迎贡献！以下是开始步骤：

1. Fork本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 开启Pull Request

**编码规范：**
- 遵循PEP 8风格指南
- 为新功能添加测试
- 更新文档

### 📄 开源协议

本项目采用MIT协议开源 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 📖 繁體中文

### 🎉 專案介紹

**TermArt** 是一款強大的命令列工具，可以將文字和圖片轉換為精美的ASCII藝術。無論您是建立終端機橫幅、文件標題，還是單純享受ASCII藝術的樂趣，TermArt都能提供直觀的介面和多種風格選擇。

**核心亮點：**
- 🚀 **快速輕量** - 純Python實現，依賴極少
- 🎨 **多種風格** - 10+種預定義ASCII藝術風格
- 🖼️ **圖片支援** - 將圖片轉換為ASCII藝術，支援彩色
- 🌈 **彩色輸出** - ANSI顏色支援，輸出更加生動
- 💻 **互動式TUI** - 美觀的終端機使用者介面，即時預覽
- 📋 **剪貼簿支援** - 直接複製結果到剪貼簿

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| **文字轉ASCII** | 將任意文字轉換為大型ASCII藝術字母 |
| **圖片轉ASCII** | 將圖片轉換為字元藝術 |
| **橫幅產生器** | 建立引人注目的終端機橫幅 |
| **方框繪製** | 用裝飾性方框包裹文字 |
| **彩虹文字** | 為輸出添加漸層顏色 |
| **多種風格** | Block、Shadow、Outline、Dots、Gradient等 |

### 🚀 快速開始

#### 環境要求
- Python 3.8 或更高版本
- pip 套件管理器

#### 安裝方法

```bash
# 從PyPI安裝（推薦）
pip install termart

# 或從原始碼安裝
git clone https://github.com/gitstq/TermArt.git
cd TermArt
pip install -e .
```

#### 基本用法

```bash
# 將文字轉換為ASCII藝術
termart text "你好世界"

# 使用特定風格
termart text "你好" --style block

# 添加顏色
termart text "歡迎" --color cyan

# 轉換圖片
termart image photo.png --width 80

# 建立橫幅
termart banner "歡迎" --char "#"

# 建立方框
termart box "重要訊息" --style double

# 彩虹文字
termart rainbow "太棒了！"

# 列出可用風格
termart styles

# 列出可用顏色
termart colors
```

### 📖 詳細使用指南

#### 文字風格

| 風格 | 描述 | 適用場景 |
|------|------|----------|
| `standard` | 經典ASCII字元 | 通用 |
| `block` | 粗體方塊字元 | 高可見度 |
| `shadow` | 陰影效果字元 | 藝術輸出 |
| `outline` | 邊框風格字元 | 清晰輪廓 |
| `dots` | 點陣風格 | 細膩效果 |
| `gradient` | 平滑漸層 | 圖片轉換 |
| `minimal` | 極簡字元 | 簡潔輸出 |
| `binary` | 0和1字元 | 科技主題 |

#### 圖片轉換

```bash
# 基本圖片轉換
termart image photo.png

# 自訂寬度
termart image photo.png --width 120

# 彩色輸出
termart image photo.png --colored

# 反轉（適用於淺色背景）
termart image photo.png --invert

# 儲存到檔案
termart image photo.png --output art.txt
```

#### 互動式TUI模式

```bash
# 啟動互動式TUI
termart tui
```

TUI提供：
- 即時預覽
- 風格選擇
- 顏色選擇器
- 複製到剪貼簿
- 儲存到檔案

### 💡 設計思路

TermArt的設計遵循以下原則：

1. **簡約優先** - 易於使用，預設配置合理
2. **可擴展性** - 模組化架構，便於添加新風格
3. **高效能** - 即使處理大型圖片也快速高效
4. **跨平台** - 支援Windows、macOS和Linux

### 📦 打包與部署

#### 建置套件

```bash
# 安裝建置工具
pip install build

# 建置套件
python -m build
```

#### 分發檔案

- `dist/termart-1.0.0-py3-none-any.whl` - Wheel套件
- `dist/termart-1.0.0.tar.gz` - 原始碼分發套件

### 🤝 貢獻指南

歡迎貢獻！以下是開始步驟：

1. Fork本儲存庫
2. 建立功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交變更 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 開啟Pull Request

**編碼規範：**
- 遵循PEP 8風格指南
- 為新功能添加測試
- 更新文件

### 📄 開源協議

本專案採用MIT協議開源 - 詳見 [LICENSE](LICENSE) 檔案。

---

<div align="center">

**Made with ❤️ by SOLO Agent**

**[⬆ Back to Top](#-termart)**

</div>
