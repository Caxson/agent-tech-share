# 图片文件夹说明

这个文件夹用于存放演示所需的所有图片。

## 文件夹结构

```
images/
├── part1/          # Part 1: 业务赋能
│   ├── demo_to_production.png
│   ├── customer_service_flow.png
│   └── ai_scenarios.png
│
├── part2/          # Part 2: 核心架构 (Agent/MCP/RAG)
│   ├── agent_workflow.png
│   ├── react_architecture.png
│   ├── mcp_architecture.png
│   ├── mcp_example.png
│   ├── rag_workflow.png
│   ├── vector_search.png
│   ├── rag_challenges.png
│   └── complete_architecture.png
│
├── part3/          # Part 3: 上下文工程
│   ├── context_analogy.png
│   ├── context_growth.png
│   ├── four_strategies.png
│   ├── scratchpad.png
│   ├── reranking.png
│   ├── rolling_summary.png
│   └── multi_agent.png
│
├── part4/          # Part 4: 模型与交互
│   ├── model_selection.png
│   ├── prompt_optimization.png
│   ├── model_architectures.png
│   ├── attention_mechanism.png
│   └── text_generation.png
│
├── part5/          # Part 5: 数据与微调
│   ├── data_quality.png
│   ├── data_cleaning.png
│   ├── solution_decision.png
│   ├── hyperparameters.png
│   ├── confusion_matrix.png
│   └── cost_optimization.png
│
└── diagrams/       # 通用流程图和架构图
    └── (可选: 其他辅助图表)
```

## 生成图片的三种方式

### 方式1: 使用Mermaid (推荐,快速)

1. 访问 https://mermaid.live/
2. 打开 `../配图提示词.md`
3. 复制对应的Mermaid代码
4. 粘贴到Mermaid Live Editor
5. 点击"Download PNG"或"Download SVG"
6. 保存到对应文件夹

**优点**:
- 快速,免费
- 质量高
- 可以随时修改

**适用**:
- 所有流程图
- 架构图
- 序列图
- 思维导图

### 方式2: 使用AI绘图工具

#### Midjourney
1. 打开 Discord,进入Midjourney
2. 使用命令: `/imagine prompt: [提示词]`
3. 复制 `../配图提示词.md` 中的Midjourney提示词
4. 等待生成,选择最佳结果
5. 下载并保存

#### DALL-E
1. 访问 https://openai.com/dall-e
2. 复制对应的DALL-E提示词
3. 生成图片
4. 下载并保存

**优点**:
- 视觉效果好
- 创意性强
- 专业感强

**适用**:
- 概念插图
- 对比图
- 场景示意图

### 方式3: 手绘 (最快,适合原型)

#### 使用Excalidraw
1. 访问 https://excalidraw.com/
2. 参考 `../配图提示词.md` 中的描述
3. 手绘简单图表
4. 导出PNG

#### 使用draw.io
1. 访问 https://app.diagrams.net/
2. 创建流程图/架构图
3. 导出PNG

**优点**:
- 最快
- 灵活
- 免费

**适用**:
- 快速原型
- 简单流程图
- 表格和对比图

## 没有图片怎么办?

### 方案1: 使用占位符
演示系统已经包含了图片占位符:
```
[图1: Demo到生产的差距示意图]
```

**优点**: 可以先进行演讲练习,后续补图

### 方案2: 使用表格和文字
很多内容可以用表格或结构化文字替代图片

### 方案3: 只生成核心图片
**必须要有的图** (优先级高):
1. `part2/agent_workflow.png` - Agent工作流程
2. `part2/mcp_architecture.png` - MCP架构
3. `part2/rag_workflow.png` - RAG流程
4. `part2/complete_architecture.png` - 完整架构
5. `part3/four_strategies.png` - 四大策略

其他的可以用文字或表格替代。

## 图片尺寸建议

### 横向图 (16:9)
- 推荐: 1920x1080 或 1600x900
- 最小: 1280x720

### 纵向图 (9:16,用于流程图)
- 推荐: 1080x1920 或 900x1600

### 方形图
- 推荐: 1200x1200

## 图片命名规范

- 使用小写字母
- 用下划线分隔单词
- 使用描述性名称
- 示例: `agent_workflow.png`

## 配色建议

保持与演示系统一致:
- Primary: #3b82f6 (蓝色)
- Secondary: #8b5cf6 (紫色)
- Success: #10b981 (绿色)
- Danger: #ef4444 (红色)
- Warning: #f59e0b (黄色)
- Background: #0b1020 (深色)

## 在HTML中使用图片

### 方式1: 直接引用
```html
<img src="images/part2/agent_workflow.png"
     alt="Agent工作流程图"
     style="width: 100%; max-width: 800px; margin: 2rem auto; display: block;">
```

### 方式2: 作为背景
```html
<div class="image-container"
     style="background-image: url('images/part2/agent_workflow.png')">
</div>
```

### 方式3: 使用Figure标签
```html
<figure>
    <img src="images/part2/agent_workflow.png" alt="Agent工作流程">
    <figcaption>图3: Agent工作流程图</figcaption>
</figure>
```

## 检查清单

生成图片后,检查:
- [ ] 图片清晰,分辨率足够
- [ ] 文字可读(字号不要太小)
- [ ] 配色与主题一致
- [ ] 文件大小合理(<500KB为佳)
- [ ] 保存到正确的文件夹
- [ ] 文件名符合规范

## 批量处理

### 压缩图片
```bash
# 使用ImageMagick
mogrify -resize 1920x1080 -quality 85 *.png

# 或使用在线工具
# https://tinypng.com/
```

### 批量重命名
```bash
# macOS/Linux
for file in *.png; do
    mv "$file" "$(echo $file | tr '[:upper:]' '[:lower:]')"
done
```

## 资源链接

### 工具
- Mermaid Live: https://mermaid.live/
- Excalidraw: https://excalidraw.com/
- draw.io: https://app.diagrams.net/
- TinyPNG (压缩): https://tinypng.com/

### AI绘图
- Midjourney: https://www.midjourney.com/
- DALL-E: https://openai.com/dall-e
- Stable Diffusion: https://stablediffusionweb.com/

### 免费图标
- Font Awesome: https://fontawesome.com/
- Heroicons: https://heroicons.com/

---

**提示**: 如果时间紧张,建议使用Mermaid快速生成核心流程图,其他的可以后续补充。
