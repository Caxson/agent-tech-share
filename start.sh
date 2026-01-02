#!/bin/bash

# AI实战突围技术分享 - 启动脚本

echo "🚀 启动AI实战突围技术分享演示系统..."
echo ""

# 检查Python是否安装
if command -v python3 &> /dev/null; then
    echo "✅ 检测到Python3"
    PORT=8000
    echo "📡 启动HTTP服务器在端口 $PORT..."
    echo ""
    echo "🌐 请在浏览器中访问:"
    echo "   http://localhost:$PORT/presentation.html"
    echo ""
    echo "💡 提示:"
    echo "   - 使用方向键或空格键翻页"
    echo "   - 按 F 键进入全屏"
    echo "   - 按 T 键开始计时"
    echo "   - 按 ? 查看所有快捷键"
    echo ""
    echo "📝 演讲稿请查看: 讲稿详细版.md"
    echo "🎨 配图指南请查看: 配图提示词.md"
    echo ""
    echo "按 Ctrl+C 停止服务器"
    echo "─────────────────────────────────────"
    echo ""

    python3 -m http.server $PORT
else
    echo "❌ 未检测到Python3"
    echo ""
    echo "请安装Python3,或者直接双击打开 presentation.html"
    echo ""
    echo "macOS: brew install python3"
    echo "Ubuntu: sudo apt install python3"
    echo "Windows: 访问 https://www.python.org/downloads/"
fi
