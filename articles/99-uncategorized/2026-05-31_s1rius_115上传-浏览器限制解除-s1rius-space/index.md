---
title: 115上传 浏览器限制解除 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2025/12/115%E4%B8%8A%E4%BC%A0-%E6%B5%8F%E8%A7%88%E5%99%A8%E9%99%90%E5%88%B6%E8%A7%A3%E9%99%A4
published_at: '2026-05-31'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: 115上传 浏览器限制解除
license: 版权归原作者所有
content_hash: sha256:2ef27c07cf15736d94e9ead62ee5f72e1323ee3c5f0ec7bd4927bc1d12658b1e
---

> **原文标题**：115上传 浏览器限制解除 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2025/12/115%E4%B8%8A%E4%BC%A0-%E6%B5%8F%E8%A7%88%E5%99%A8%E9%99%90%E5%88%B6%E8%A7%A3%E9%99%A4>
> **发布日期**：2026-05-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了如何绕过115网盘网页版对浏览器上传文件大小限制的方法。作者指出115网页版通常限制上传文件大小为200MB，需要115浏览器才能上传更大文件。文章详细说明了解除限制的步骤：切换到新版115网页端，找到相关JavaScript代码，将特定数值从0xc80000修改为0x1cc0000000，并在网络设置中禁用缓存后刷新页面，即可实现上传超过200MB的文件。

115上传 浏览器限制解除

> 本方法貌似已失效！

由于115网页版对浏览器限制了200MB文件上传大小

必须要使用115浏览器，这是115美中不足的一点

下面方法可以绕过

> 这篇文章是写给115用户的，所以比较详细
>
> 刚才尝试了下油猴脚本，但是根本无法做到，遇到好多玄学bug，其实是根本没做好，小丑了

115网页端切换到新版

然后搜索“请使用115浏览器上传”

唯一一个js

![image-20251227235442203](https://blog.s1rius.space/img/image-20251227235442203.png)

找到他的上一行有个`e.size > 0xc80000`
把`0xc80000`改成`0x1cc0000000`

然后去网络里面禁用缓存

![image-20251227235821615](https://blog.s1rius.space/img/image-20251227235821615.png)

开着网络界面刷新网页，就能上传超200MB的文件了

[#115网盘](/tags/115%E7%BD%91%E7%9B%98/) [#JS逆向](/tags/JS%E9%80%86%E5%90%91/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2025/12/115%E4%B8%8A%E4%BC%A0-%E6%B5%8F%E8%A7%88%E5%99%A8%E9%99%90%E5%88%B6%E8%A7%A3%E9%99%A4/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
