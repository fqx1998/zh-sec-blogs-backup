---
title: 学习通粘贴的解决办法之一
author: huanghunr
blog_name: huanghunr's Blog
blog_url: https://blog.huanghunr.top/
source_url: https://blog.huanghunr.top/2024/11/08/%E5%85%B3%E4%BA%8E%E5%AD%A6%E4%B9%A0%E9%80%9A%E8%A7%A3%E9%99%A4%E5%8F%AA%E8%83%BD%E5%A4%8D%E5%88%B6
published_at: '2024-11-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 生活
- 工具
summary: 用电脑网页端解决学习通不能粘贴的问题
license: 版权归原作者所有
content_hash: sha256:07ab2542f472b1a12834d1c75d0fcf519f5e904d180c09f39b43389ff766789b
---

> **原文标题**：学习通粘贴的解决办法之一
> **作者 / 博客**：huanghunr（[huanghunr's Blog](https://blog.huanghunr.top/)）
> **原文链接**：<https://blog.huanghunr.top/2024/11/08/%E5%85%B3%E4%BA%8E%E5%AD%A6%E4%B9%A0%E9%80%9A%E8%A7%A3%E9%99%A4%E5%8F%AA%E8%83%BD%E5%A4%8D%E5%88%B6>
> **发布日期**：2024-11-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 有手就行

- 打开网页版学习通进入要解除限制的页面
- 按F12或者在浏览器右上角找到开发人员工具打开

  ![](./images/01.webp)

  1,进到源代码页面，按CTRL+F，搜索”if (parseInt(allowPaste) == 1)”,然后点击左侧②处箭头所指的位置下一个断点。
  后面点击④处寻找下一处有”if (parseInt(allowPaste) == 1)”的地方，重复②④步骤直到把找到的全部位置打上断点。
  然后刷新网页⑤，

  ![](./images/02.webp)

  然后去控制台输入“ allowPaste = “0”; ”,回车后若显示’0’,则成功，然后点击一次⑧运行。
  重复⑥⑦⑧步，直到页面正常显示就可以了。

  ![](./images/03.webp)

  ![](./images/04.webp)
