#!/usr/bin/env python3
"""
HTML幻灯片转PDF工具 - 通过截图方式保留所有格式
原理：用Chrome逐页渲染 -> PNG截图 -> 合并为PDF
作者: Claude Code
"""

import os
import subprocess
import time
from pathlib import Path
from PIL import Image
import sys

class HTMLToPDFConverter:
    def __init__(self, html_file, output_pdf, screenshots_dir="screenshots"):
        """
        初始化转换器
        :param html_file: HTML文件路径
        :param output_pdf: 输出PDF文件路径
        :param screenshots_dir: 临时截图存储目录
        """
        self.html_file = Path(html_file).resolve()
        self.output_pdf = Path(output_pdf).resolve()
        self.screenshots_dir = Path(screenshots_dir)

        if not self.html_file.exists():
            raise FileNotFoundError(f"HTML文件不存在: {self.html_file}")

        # 创建临时目录
        self.screenshots_dir.mkdir(exist_ok=True)

    def create_screenshot_script(self):
        """创建Puppeteer脚本来截图"""
        script_path = self.screenshots_dir / "screenshot.js"
        html_url = self.html_file.as_uri()  # 转换为file:// URL

        # Puppeteer脚本内容
        script_content = f"""
const puppeteer = require('puppeteer');
const fs = require('fs');

(async () => {{
  const browser = await puppeteer.launch({{
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  }});

  try {{
    const page = await browser.newPage();

    // 设置视口大小（确保与显示一致）
    await page.setViewport({{
      width: 1600,
      height: 900,
      deviceScaleFactor: 1
    }});

    // 加载HTML
    await page.goto('{html_url}', {{ waitUntil: 'networkidle2', timeout: 60000 }});

    // 等待JavaScript初始化
    await page.waitForFunction(() => {{
      const controller = window.presentationController || window.controller;
      return controller !== undefined;
    }}, {{ timeout: 5000 }}).catch(() => {{}});

    // 获取幻灯片总数
    const slideCount = await page.evaluate(() => {{
      const slides = document.querySelectorAll('.slide');
      return slides.length;
    }});

    console.log(`总幻灯片数: ${{slideCount}}`);

    // 逐页截图
    for (let i = 0; i < slideCount; i++) {{
      // 调用JavaScript的showSlide函数
      await page.evaluate((index) => {{
        if (window.presentationController) {{
          window.presentationController.showSlide(index);
        }} else {{
          // 备选：直接修改DOM
          const slides = document.querySelectorAll('.slide');
          slides.forEach((slide, idx) => {{
            if (idx === index) {{
              slide.classList.add('active');
            }} else {{
              slide.classList.remove('active');
            }}
          }});
        }}
      }}, i);

      // 等待CSS动画完成（增加等待时间以确保过渡完成）
      await new Promise(resolve => setTimeout(resolve, 800));

      // 验证幻灯片是否正确切换
      const isActive = await page.evaluate((index) => {{
        const slides = document.querySelectorAll('.slide');
        if (slides[index]) {{
          return slides[index].classList.contains('active');
        }}
        return false;
      }}, i);

      if (!isActive) {{
        console.warn(`⚠ 警告: 第 ${{i + 1}} 页可能未正确激活`);
      }}

      // 截图
      const filename = `{self.screenshots_dir}/slide_${{String(i).padStart(4, '0')}}.png`;
      await page.screenshot({{ path: filename, fullPage: false }});

      console.log(`✓ 截图第 ${{i + 1}}/${{slideCount}} 页: ${{filename}}`);
    }}

    console.log('所有截图完成！');
  }} catch (error) {{
    console.error('错误:', error);
    process.exit(1);
  }} finally {{
    await browser.close();
  }}
}})();
"""

        with open(script_path, 'w', encoding='utf-8') as f:
            f.write(script_content)

        return script_path

    def screenshot_with_puppeteer(self):
        """使用Puppeteer进行截图"""
        try:
            import subprocess
            # 检查Node.js和npm
            subprocess.run(['node', '--version'], check=True, capture_output=True)
            subprocess.run(['npm', '--version'], check=True, capture_output=True)
        except (FileNotFoundError, subprocess.CalledProcessError):
            print("❌ 需要安装Node.js和npm")
            print("请运行: brew install node")
            return False

        # 检查puppeteer
        try:
            subprocess.run(['npm', 'list', '-g', 'puppeteer'],
                         check=True, capture_output=True, timeout=5)
        except:
            print("📦 正在安装puppeteer...")
            subprocess.run(['npm', 'install', '-g', 'puppeteer'], check=True)

        # 创建脚本
        script_path = self.create_screenshot_script()

        # 运行脚本
        print(f"🎬 开始截图（共{self._count_slides()}页）...")
        try:
            result = subprocess.run(['node', str(script_path)],
                                  capture_output=True,
                                  text=True,
                                  timeout=300)
            print(result.stdout)
            if result.returncode != 0:
                print("❌ 截图失败:")
                print(result.stderr)
                return False
            return True
        except subprocess.TimeoutExpired:
            print("❌ 截图超时")
            return False

    def screenshot_with_chrome(self):
        """使用Chrome DevTools Protocol进行截图（备选方案）"""
        import pyppeteer
        import asyncio

        async def do_screenshot():
            browser = await pyppeteer.launch(
                headless=True,
                args=['--no-sandbox', '--disable-setuid-sandbox']
            )

            try:
                page = await browser.newPage()
                await page.setViewport({
                    'width': 1600,
                    'height': 900
                })

                await page.goto(self.html_file.as_uri(), {
                    'waitUntil': 'networkidle2',
                    'timeout': 60000
                })

                # 等待JavaScript初始化
                try:
                    await page.waitForFunction('''
                        () => window.presentationController !== undefined
                    ''', {'timeout': 5000})
                except:
                    pass

                # 获取幻灯片总数
                slide_count = await page.evaluate('''
                    () => document.querySelectorAll('.slide').length
                ''')

                print(f"总幻灯片数: {slide_count}")

                # 逐页截图
                for i in range(slide_count):
                    await page.evaluate('''
                        (index) => {
                            if (window.presentationController) {
                                window.presentationController.showSlide(index);
                            }
                        }
                    ''', i)

                    await asyncio.sleep(0.5)

                    filename = self.screenshots_dir / f"slide_{str(i).zfill(4)}.png"
                    await page.screenshot({'path': str(filename)})

                    print(f"✓ 截图第 {i+1}/{slide_count} 页")

            finally:
                await browser.close()

        asyncio.run(do_screenshot())

    def _count_slides(self):
        """读取HTML并计算幻灯片数"""
        try:
            with open(self.html_file, 'r', encoding='utf-8') as f:
                content = f.read()
                return content.count('class="slide')
        except:
            return "?"

    def merge_screenshots_to_pdf(self):
        """将截图合并为PDF"""
        # 收集所有截图
        screenshots = sorted(self.screenshots_dir.glob("slide_*.png"))

        if not screenshots:
            print("❌ 没有找到截图文件")
            return False

        print(f"📸 找到 {len(screenshots)} 张截图，正在合并为PDF...")

        try:
            # 打开所有图片
            images = []
            for screenshot in screenshots:
                try:
                    img = Image.open(screenshot)
                    # 转换为RGB（PNG可能是RGBA）
                    if img.mode != 'RGB':
                        img = img.convert('RGB')
                    images.append(img)
                    print(f"  ✓ {screenshot.name}")
                except Exception as e:
                    print(f"  ⚠ 错误: {screenshot.name} - {e}")

            if not images:
                print("❌ 没有可用的图片")
                return False

            # 保存为PDF
            print(f"💾 保存为 {self.output_pdf}...")
            images[0].save(
                self.output_pdf,
                save_all=True,
                append_images=images[1:],
                duration=0,
                loop=0
            )

            print(f"✅ 成功! PDF已保存: {self.output_pdf}")
            return True

        except Exception as e:
            print(f"❌ 合并失败: {e}")
            return False

    def cleanup(self, keep_screenshots=False):
        """清理临时文件"""
        if not keep_screenshots:
            import shutil
            try:
                shutil.rmtree(self.screenshots_dir)
                print(f"🗑 已清理临时文件: {self.screenshots_dir}")
            except:
                pass

    def convert(self, keep_screenshots=False):
        """执行完整转换流程"""
        print(f"🚀 开始转换: {self.html_file.name}")
        print(f"   输出: {self.output_pdf}")
        print()

        # 步骤1: 截图
        if not self.screenshot_with_puppeteer():
            print("\n❌ 转换失败")
            return False

        print()

        # 步骤2: 合并
        if not self.merge_screenshots_to_pdf():
            print("\n❌ 转换失败")
            return False

        # 步骤3: 清理
        self.cleanup(keep_screenshots)

        print("\n✅ 转换完成!")
        return True


if __name__ == '__main__':
    # 使用示例
    html_file = "/Users/myth/PycharmProjects/callcenter-intent-flow/knowledge/tech_share/presentation.html"
    output_pdf = "/Users/myth/PycharmProjects/callcenter-intent-flow/knowledge/tech_share/AI实战突围-截图版.pdf"

    converter = HTMLToPDFConverter(html_file, output_pdf)

    # 执行转换（keep_screenshots=True可以保留中间截图用于调试）
    success = converter.convert(keep_screenshots=True)

    sys.exit(0 if success else 1)