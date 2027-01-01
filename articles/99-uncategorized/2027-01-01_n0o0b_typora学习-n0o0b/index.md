---
title: typora学习 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/58c9d921-2759-4bf8-80ad-1e065be0994e
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: '0 前言 typora是一款。。。markdown编辑器，支持实时预览······ 1 语法 标题 # 一级标题'
license: 版权归原作者所有
content_hash: sha256:eb018d0ff9c42a3f58db64e85b05dd0c42c50b31c6e336e2a21eb3cf4e9c35a8
---

> **原文标题**：typora学习 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/58c9d921-2759-4bf8-80ad-1e065be0994e>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 0 前言

typora是一款。。。**markdown**编辑器，支持实时预览······

# 1 语法

- ## 标题

  ```markdown
  # 一级标题
  ```

  ```markdown
  ## 二级标题
  ```

  ```markdown
  ### 三级标题
  ```
- ## 文字

  #### 加粗

  `**好粗**` ==> **好粗**

  #### 斜体

  `*变歪了*` ==> *变歪了*

  #### 删除线

  `~~被删掉惹~~` ==> ~~被删掉惹~~

  #### 高亮

  `==夜空中最亮的星==` --> 夜空中最亮的星

  ~~***以上可叠加使用***~~
- ## 公式

  #### 行内公式

  `$F=ma$` ==> F=ma

  #### 行间公式

  ```
  $$
  E=mc^2
  $$
  ```

  E=mc^2

  #### 转义

  `$\pi$` => \pi
- ## 列表

  #### 无序列表

  `- 一级列表`
- 一级列表

  - 二级列表
    - 三级列表

  #### 有序列表

  `1. 文字`

  1. 换行自动累加序号
  2. 和word一样

  #### 任务列表

  ```
  - [] task
  - [x] finished task
  ```

  - ☐ task
  - ☑ finished task
- ## 代码块

  #### 行内代码块

  ```markdown
  `rm -rf /*`
  ```

  `rm -rf /*`

  #### 行间代码块

  ````markdown
  ```python
  for i in range(10)
  	print("n0o0b")
  ```
  ````

  ```python
  for i in range(10)
  	print("n0o0b")
  ```

  代码会自动高亮显示

  #### 数学块

  ```markdown
  $x = {-b \pm \sqrt{b^2-4ac} \over 2a}$
  ```

  x = {-b \pm \sqrt{b^2-4ac} \over 2a}

  或

  ````markdown
  ```math
  x = {-b \pm \sqrt{b^2-4ac} \over 2a}
  ```
  ````

  x = {-b \pm \sqrt{b^2-4ac} \over 2a}
- ## 表格

  ```markdown
  | First Header  | Second Header |
  | ------------- | ------------- |
  | Content Cell  | Content Cell  |
  | Content Cell  | Content Cell  |
  ```

| First Header | Second Header |
| --- | --- |
| Content Cell | Content Cell |
| Content Cell | Content Cell |

- ## Emoji 表情

  ```
  :joy::joy_cat::laughing::grin::smile::angry:
  ```

  😂😹😆😁😄😠
- ## 引用

  ```markdown
  > n0o0b is noob
  ```

  > n0o0b is noob
  >
  > > `>> 两个>是嵌套引用`
  > >
  > > > `>>> 这是三个>`
  > > >
  > > > > `这是套娃> _ <`
- ## 分割线

  ```markdown
  ---
  ```

  ---
- ## 链接

  ```markdown
  这是一个链接 [Markdown语法](https://markdown.com.cn)。
  ```

  > 这是一个链接 [Markdown语法](https://markdown.com.cn)。

  - 格式化链接

  ```markdown
  	I love supporting the **[EFF](https://eff.org)**.
  	This is the *[Markdown Guide](https://www.markdownguide.org)*.
  	See the section on [`code`](#code).
  ```

  I love supporting the **[n0o0b](http://n0o0b.com)**.
  This is the *[n0o0b](http://n0o0b.com)*.
  See the section on [`code`](#code).
- ## 图片

  ```
  ![图片alt](图片链接 "图片title")
  ```

  > 对应的HTML代码：`<img src="图片链接" alt="图片alt" title="图片title">`

  ```markdown
  ![这是n0o0b](https://oss.n0o0b.com/img/202407040248065.png "n0o0b")
  ```

  ![这是n0o0b](https://oss.n0o0b.com/img/202407040248065.png)

# 2 Markdown 的工作原理

​ 在使用 Markdown 格式书写时，文本内容存储在带有 `.md` 或 `.markdown` 扩展名的纯文本文件中。那然后呢？你的 Markdown 格式的文件如何转换为 HTML 或可打印的文档呢？

​ 简单来说，你需要一个能够处理 Markdown 文件的 *Markdown 应用程序*。有许多应用程序可供选择，从简单的脚本到类似于 Microsoft Word 的桌面应用程序。尽管它们在视觉上有所不同，但所有应用程序都执行相同的操作。像 [在线 Markdown 编辑器](https://markdown.com.cn/editor/) 一样，它们都是将 Markdown 格式的文本转换为 HTML，以便可以在 Web 浏览器中显示。

​ Markdown 应用程序使用一种称为 *Markdown 处理器*（也通常称为“解析器”或“实现”）的东西将获取到的 Markdown 格式的文本输出为 HTML 格式。此时，可以在 Web 浏览器中查看你的文档，或者将其与样式表组合并打印。你可以在下图看到此过程的直观表示。

![n0o0b](https://oss.n0o0b.com/img/202407040251405.png)

最令人困惑的地方是：实际上每个 Markdown 应用程序都实现了稍有不同的 Markdown 语法。Markdown 的这些变体通常被称为 *flavors（方言）*。

> ps.现在用的博客系统和typora语法上就有很多不同。。。
