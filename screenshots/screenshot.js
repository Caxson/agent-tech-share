
const puppeteer = require('puppeteer');
const fs = require('fs');

(async () => {
  const browser = await puppeteer.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  try {
    const page = await browser.newPage();

    // 设置视口大小（确保与显示一致）
    await page.setViewport({
      width: 1600,
      height: 900,
      deviceScaleFactor: 1
    });

    // 加载HTML
    await page.goto('file:///Users/myth/PycharmProjects/callcenter-intent-flow/knowledge/tech_share/presentation.html', { waitUntil: 'networkidle2', timeout: 60000 });

    // 等待JavaScript初始化
    await page.waitForFunction(() => {
      const controller = window.presentationController || window.controller;
      return controller !== undefined;
    }, { timeout: 5000 }).catch(() => {});

    // 获取幻灯片总数
    const slideCount = await page.evaluate(() => {
      const slides = document.querySelectorAll('.slide');
      return slides.length;
    });

    console.log(`总幻灯片数: ${slideCount}`);

    // 逐页截图
    for (let i = 0; i < slideCount; i++) {
      // 调用JavaScript的showSlide函数
      await page.evaluate((index) => {
        if (window.presentationController) {
          window.presentationController.showSlide(index);
        } else {
          // 备选：直接修改DOM
          const slides = document.querySelectorAll('.slide');
          slides.forEach((slide, idx) => {
            if (idx === index) {
              slide.classList.add('active');
            } else {
              slide.classList.remove('active');
            }
          });
        }
      }, i);

      // 等待CSS动画完成（增加等待时间以确保过渡完成）
      await new Promise(resolve => setTimeout(resolve, 800));

      // 验证幻灯片是否正确切换
      const isActive = await page.evaluate((index) => {
        const slides = document.querySelectorAll('.slide');
        if (slides[index]) {
          return slides[index].classList.contains('active');
        }
        return false;
      }, i);

      if (!isActive) {
        console.warn(`⚠ 警告: 第 ${i + 1} 页可能未正确激活`);
      }

      // 截图
      const filename = `screenshots/slide_${String(i).padStart(4, '0')}.png`;
      await page.screenshot({ path: filename, fullPage: false });

      console.log(`✓ 截图第 ${i + 1}/${slideCount} 页: ${filename}`);
    }

    console.log('所有截图完成！');
  } catch (error) {
    console.error('错误:', error);
    process.exit(1);
  } finally {
    await browser.close();
  }
})();
