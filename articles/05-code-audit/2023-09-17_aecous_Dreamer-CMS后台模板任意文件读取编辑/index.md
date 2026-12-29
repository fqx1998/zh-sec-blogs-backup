---
title: Dreamer-CMS后台模板任意文件读取编辑
author: aecous
blog_name: Prove yourself
blog_url: https://aecous.github.io/
source_url: https://aecous.github.io/2023/09/17/Text
published_at: '2023-09-17'
archived_at: '2026-12-29'
category: 05-code-audit
tags: []
summary: <https://gitee.com/iteachyou/dreamercms> <http://cms.iteachyou.cc/> 模板管理 template management 观察源码可知，会对访问的目录或文件进行一个判断，要求必须从themeDir的绝对路径开始，否则抛出异常
  Observing the s...
license: 版权归原作者所有
content_hash: sha256:347c6716dd18e9882debb5d51f3edf51ca350c677d52a78eab730f7e26c3e1f8
---

> **原文标题**：Dreamer-CMS后台模板任意文件读取编辑
> **作者 / 博客**：aecous（[Prove yourself](https://aecous.github.io/)）
> **原文链接**：<https://aecous.github.io/2023/09/17/Text>
> **发布日期**：2023-09-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

<https://gitee.com/iteachyou/dreamer_cms>
<http://cms.iteachyou.cc/>

模板管理
template management

![image.png](./images/01.webp)

![image.png](./images/02.webp)

观察源码可知，会对访问的目录或文件进行一个判断，要求必须从themeDir的绝对路径开始，否则抛出异常
Observing the source code, it can be seen that a judgment is made on the directory or file being accessed, requiring that it must start from the absolute path of themeDir, otherwise an exception will be thrown

![image.png](./images/03.webp)

themeDir来源于themePath，themePath由多个参数拼接，其中有一个参数为currentThemePath.getThemePath()
The themeDir comes from the themePath, which is composed of multiple parameters, including one parameter called currentThemePath.getThemePath().

![image.png](./images/04.webp)

currentThemePath.getThemePath()发现来源于theme的设置
currentThemePath.getThemePath() finds settings that originate from theme

![image.png](./images/05.webp)

模板默认值为default_v2
The default value of the template is default_ v2

![image.png](./images/06.webp)

风格管理功能，其后端处理实现是ThemesController
The backend implementation for the style management feature is ThemesController.

![image.png](./images/07.webp)

观察ThemesController，我可以通过上传一个新的模板，并设置其themePath的值
In the ThemesController，I can upload a new theme pack to set up themepath

![image.png](./images/08.webp)

![image.png](./images/09.webp)

![image.png](./images/10.webp)

使用新的主题包
use new theme pack

![image.png](./images/11.webp)

回到模板管理，我就可以看见自己D盘目录下的所有内容，并且可以编辑
Returning to template management, I can see all the content in my D drive directory and edit it

![image.png](./images/12.webp)

![image.png](./images/13.webp)

观察源码，可以发现themePath进行了拼接
Observing the source code, it can be observed that the themePath has been concatenated

![image.png](./images/14.webp)
