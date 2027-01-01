---
title: 字体反爬对抗
author: s1nk
blog_name: s1nk != sink
blog_url: https://blog.gaoyucan.site/
source_url: https://blog.gaoyucan.site/posts/%E5%AD%97%E4%BD%93%E5%8F%8D%E7%88%AC%E5%AF%B9%E6%8A%97
published_at: '2024-10-31'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 爬虫
summary: 界面上显示明明是这个，复制下来却是 “微北班略声讲哪取，随土便常师想纪撰还，提述融售母酒纪个？” 简单分析后发现这些文字都使用了特殊的反爬字体，其实就是经过了置换处理。 对于这种字体反爬场景可以，使用通过 OCR 识别拉表对抗，下面是通过
  paddle 的 OCR 模型的一种实现。 import jsonimport...
license: 版权归原作者所有
content_hash: sha256:009b1744e4546a4b153aea38f0f316f04a10654d8f13b327095cf1e2ed1f44c6
---

> **原文标题**：字体反爬对抗
> **作者 / 博客**：s1nk（[s1nk != sink](https://blog.gaoyucan.site/)）
> **原文链接**：<https://blog.gaoyucan.site/posts/%E5%AD%97%E4%BD%93%E5%8F%8D%E7%88%AC%E5%AF%B9%E6%8A%97>
> **发布日期**：2024-10-31 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

界面上显示明明是这个，复制下来却是 “*微北班略声讲哪取，随土便常师想纪撰还，提述融售母酒纪个？*” 简单分析后发现这些文字都使用了特殊的反爬字体，其实就是经过了置换处理。

![image.png](./images/01.webp)

对于这种字体反爬场景可以，使用通过 `OCR` 识别拉表对抗，下面是通过 paddle 的 OCR 模型的一种实现。

```python
import json
import os.path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from paddleocr import PaddleOCR

def get_character_image(unicode_char, size=120, color=(0, 0, 0), background=(255, 255, 255)) -> Image:
    # 使用 Pillow 创建图像
    img = Image.new('RGB', (size, size), background)
    draw = ImageDraw.Draw(img)

    # 加载字体
    font = ImageFont.truetype('exam_font_75f40cd3f2514aae89c62ff49d571f02.ttf', 100)

    # 获取文本的宽度和高度
    _, _, text_width, text_height = font.getbbox(unicode_char)

    # 在图像中央绘制文本
    x = (size - text_width) / 2
    y = (size - text_height) / 2
    draw.text((x, y), unicode_char, font=font, fill=color, stroke_width=1.0)

    return img

def main():
    exam_font = TTFont('./exam_font_75f40cd3f2514aae89c62ff49d571f02.ttf')
    ocr = PaddleOCR(lang='ch')
    rec_result = dict()
    for table in exam_font['cmap'].tables:
        if table.isUnicode():
            for k in table.cmap.keys():
                if chr(k) in rec_result:
                    continue
                img_path = f'./images/{k}.png'
                if not os.path.exists(img_path):
                    get_character_image(chr(k)).save(img_path)
                text, _  = ocr.ocr(img_path, det=False, cls=False)[0][0]
                print(f'{img_path}: {chr(k)} -> {text}')
                rec_result[chr(k)] = text
    with open('rec_result.json', 'w') as f:
        rec_map_json = json.dumps(rec_result)
        f.write(rec_map_json)

if __name__ == '__main__':
    main()
```
