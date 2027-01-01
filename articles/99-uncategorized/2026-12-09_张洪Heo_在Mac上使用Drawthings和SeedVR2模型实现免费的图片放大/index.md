---
title: 在Mac上使用Drawthings和SeedVR2模型实现免费的图片放大
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/z9ar8vxs.html
published_at: '2026-12-09'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 评测
- 软件
- AI绘画
- AIGC
- Mac
summary: 平常网上下载的图片质量参差不齐，一般在做一个海报或者壁纸的时候需要高清图片再进行处理，研究了一下发现SeedVR2的效果非常不错。但是我试了一下comfyui，因为mac没有很多加速方案，所以非常吃性能。尝试了mlx-gen也是只能勉强跑。研究了很久发现了曾经吃灰的drawthings也支持SeedVR2。并且使用dr...
license: 版权归原作者所有
content_hash: sha256:f3b1fb63a757d073d11ddeadfe516be3337cda6092d1ed73dec792e8d17e191d
---

> **原文标题**：在Mac上使用Drawthings和SeedVR2模型实现免费的图片放大
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/z9ar8vxs.html>
> **发布日期**：2026-12-09 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

平常网上下载的图片质量参差不齐，一般在做一个海报或者壁纸的时候需要高清图片再进行处理，研究了一下发现SeedVR2的效果非常不错。但是我试了一下comfyui，因为mac没有很多加速方案，所以非常吃性能。尝试了mlx-gen也是只能勉强跑。研究了很久发现了曾经吃灰的drawthings也支持SeedVR2。并且使用drawthings免费的社区版算力也可以轻松将图片转高清。

我的配置方案，可以作为参考，横版16:9的放大：

```json
{"preserveOriginalAfterInpaint":true,"guidanceScale":1,"maskBlurOutset":0,"batchCount":1,"model":"seedvr2_7b_q6p.ckpt","controls":[],"height":2112,"refinerModel":"","tiledDecoding":false,"maskBlur":2.5,"steps":1,"width":3840,"loras":[],"tiledDiffusion":false,"cfgZeroStar":false,"upscaler":"","sampler":10,"sharpness":0,"strength":1,"faceRestoration":"","seedMode":2,"colorCalibration":"lab","hiresFix":false,"seed":1346259840,"shift":1}
```

你可以在drawthings中选择免费算力。

![免费算力](./images/01.webp)

SeedVR2的效果非常不错。而且因为是用的云端算力，你也无需下载模型。

![最顶级的开源的图片与视频高清放大软件SeedVR2 | aibyte](./images/02.webp)

[效果图来源](https://www.aileading.cn/docs/comfyui/plugin-seedvr2_5)

如果你也想生成富有细节的放大图，那赶紧试试吧～
