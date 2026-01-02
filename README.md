# 🚀 AI 实战突围：从业务赋能到架构落地

<div align="center">

![AI Tech Share](https://img.shields.io/badge/AI-Tech%20Share-blue?style=for-the-badge&logo=openai)
![Status](https://img.shields.io/badge/Status-Ready-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-orange?style=for-the-badge)

**构建下一代智能系统：Agent、RAG 与大模型微调实战**

[快速开始](#-快速开始) • [内容概览](#-内容概览) • [技术架构](#-技术架构) • [资源下载](#-资源下载)

</div>

---

## 📖 项目介绍

**AI 实战突围** 是一个深度技术分享资料包，旨在弥合 AI Demo 与生产级应用之间的鸿沟。本项目不仅包含一份 90 分钟的完整技术演讲稿，还提供了一套基于 HTML/CSS/JS 的现代化交互式演示系统。

**核心价值：**
*   **业务赋能**：如何识别高价值场景，将非结构化数据转化为业务资产。
*   **架构落地**：深入解析 Agent 设计模式、ReAct 工作流、MCP 协议及 RAG 系统深水区。
*   **工程实战**：上下文工程（Prompt Engineering）的四大策略、模型微调（Fine-tuning）的最佳实践。

---

## ✨ 核心特性

*   **⚡️ 交互式演示系统**：
    *   纯原生 HTML/CSS/JS 构建，极速加载，零依赖（可选）。
    *   内置演讲计时器、键盘/触摸双模控制、暗色极客模式。
    *   响应式设计，完美适配投影仪与移动端。
*   **📚 完整知识体系**：
    *   覆盖从 Prompt 工程到 Transformer 原理的全栈知识。
    *   包含 50+ 页精美幻灯片内容与逐字演讲稿。
*   **🎨 视觉增强**：
    *   提供 Mermaid 流程图源码与 AI 生图提示词，轻松复刻高质量配图。

---

## 📂 目录结构

```bash
agent-tech-share/
├── 📄 README.md              # 📖 本文件
├── 📽️ presentation.html      # ⚡️ 演示系统入口
├── 🎨 presentation.css       # 💅 样式文件
├── 🧠 presentation.js        # 🕹️ 交互逻辑核心
├── 📕 讲稿详细版.md           # 📝 [缺失] 完整演讲稿与备注
├── 🖼️ 配图提示词.md           # 🎨 [缺失] AI生图/Mermaid提示词
└── 📂 images/                # 🖼️ 演示文稿图片资源（需自行生成或下载）
    ├── part1/                # 业务赋能相关图片
    ├── part2/                # 架构设计相关图片
    └── ...
```

> **注意**：部分文档（如详细讲稿）可能需要您根据分享内容自行完善或从其他来源获取。本项目主要提供演示系统的骨架与核心内容结构。

---

## 🚀 快速开始

### 方式 1：即开即用 (推荐)

直接双击打开 `presentation.html`文件即可开始演示。

```bash
# macOS
open presentation.html

# Windows
start presentation.html
```

### 方式 2：本地服务器 (最佳体验)

为了获得最佳的资源加载体验（避免浏览器跨域限制），建议使用本地服务器：

**Python**
```bash
python3 -m http.server 8000
# 访问 http://localhost:8000/presentation.html
```

**Node.js**
```bash
npx http-server -p 8000
# 访问 http://localhost:8000/presentation.html
```

---

## 🎮 演示控制

| 键位 | 功能 |
| :--- | :--- |
| `→` / `↓` / `Space` | 下一页 |
| `←` / `↑` | 上一页 |
| `F` | 全屏 / 退出 |
| `T` | 开启 / 暂停计时器 |
| `Home` | 回到首页 |
| `End` | 跳至末页 |
| `?` | 显示帮助 |

*📱 移动端支持左右滑动切换页面。*

---

## 📑 内容概览

本次技术分享时长约 **90分钟**，分为七大板块：

### 🎯 Part 1: 业务赋能 (10min)
*   **Demo vs Production**：跨越从原形到生产的鸿沟。
*   **价值矩阵**：如何寻找高价值、低风险的 AI 落地场景。

### 🏗️ Part 2: 核心架构 (30min)
*   **Agent 原理**：ReAct 模式、规划与反思。
*   **MCP 协议**：Model Context Protocol 详解。
*   **RAG 进化**：混合检索、重排（Rerank）与向量数据库实践。

### 🧩 Part 3: 上下文工程 (15min)
*   **Context Engineering**：撰写（Write）、选择（Select）、压缩（Compress）、隔离（Isolate）。

### 🤖 Part 4: 模型与 Prompt (5min)
*   **模型选型**：开源 vs 闭源，大小模型搭配策略。
*   **Prompt 进阶**：结构化 Prompt 设计模式。

### 🧠 Part 5: Transformer 原理 (5min)
*   **Attention Is All You Need**：通俗理解自注意力机制。

### 🔧 Part 6: 数据与微调 (15min)
*   **Data Centric AI**：数据清洗与合成。
*   **SFT 实战**：何时微调？如何微调？

### 📝 Part 7: 总结与展望 (5min)
*   核心回顾与 Q&A。

---

## 🛠️ 自定义指南

### 修改配色
在 `presentation.css` 中修改 CSS 变量：
```css
:root {
    --primary-color: #2f6bff;    /* 主色调 */
    --bg-dark: #0b1020;          /* 背景色 */
}
```

### 添加幻灯片
在 `presentation.html` 的 `.slides-container` 中添加：
```html
<div class="slide" data-slide="N">
    <div class="slide-content">
        <h2 class="slide-title">新标题</h2>
        <!-- 内容 -->
    </div>
</div>
```

---

## 🤝 贡献与反馈

欢迎提交 Issue 或 PR 改进本项目。

*   **Author**: Myth Camus
*   **Email**: camusmyth@gmail.com

---

<div align="center">
Made with ❤️ for the AI Community
</div>
