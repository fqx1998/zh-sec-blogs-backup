---
title: AutoIt笔录1 hello word
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/AutoIt1.html
published_at: '2019-02-21'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags:
- AutoIt
summary: 1.简介我尝试着实用小众化语言，并尝试着使用这几天我学习到的东西，做成自己的笔录来激发你们的兴趣爱好。更好的去合理化使用它。当然想做点其他有意思的事情，到时候另说。 AutoIt 目前最新是v3版本，这是一个使用类似BASIC脚本语言的免费软件,它设计用于Windows
  GUI(图形用户界面)中进行自动化操作。它利用模...
license: 版权归原作者所有
content_hash: sha256:cf53311c7495fae145fcc7e89bd41a5636982bf587bafda0f6c5c861287a51b0
---

> **原文标题**：AutoIt笔录1 hello word
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/AutoIt1.html>
> **发布日期**：2019-02-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1.简介

我尝试着实用小众化语言，并尝试着使用这几天我学习到的东西，做成自己的笔录来激发你们的兴趣爱好。更好的去合理化使用它。当然想做点其他有意思的事情，到时候另说。

AutoIt 目前最新是v3版本，这是一个使用类似BASIC脚本语言的免费软件,它设计用于Windows GUI(图形用户界面)中进行自动化操作。它利用模拟键盘按键，鼠标移动和窗口/控件的组合来实现自动化任务。而这是其它语言不可能做到或无可靠方法实现的(例如VBScript和SendKeys).

## 2.hello word

万物都逃不过 hello word 的真香定律

1. 首先我们需要学习的是第一个函数是msgbox

   ```vbscript
   MsgBox ( 标志, "标题", "文本" [, 超时时间] )
   MsgBox ( flag, "title", "text" [, timeout = 0 [, hwnd]] )
   ```
2. 我们右键新建一个au3，并右键选择编辑它

   ![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550713802195.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550713873518.jpg)

3. 打上我们的第一个函数msgbox,这时候我们可以使用在函数上按下F1(查看使用的帮助参数)

   ![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550713915110.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550713985070.jpg)

4. 我们首先可以使用很简单的例子，使用0 这个标志,然后后面跟上我们的标题和文字就行了。
   函数的表达式

```vbscript
MsgBox ( 标志, "标题", "文本" [, 超时时间] )
```

具体可以参考这份中文文档的函数参数
<http://www.autoitx.com/Doc/>

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550714205504.jpg)

5.我们写上相关的代码 并保存按下F5 运行就可以了，或者按下F7 编译成exe。
我们可以看到他的单引号 和双引号实际上是不区分的，都可以使用它

```stylus
MsgBox(0,'Demon',"www.ggsec.cn")
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550714349890.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550714509481.jpg)

6.我们 换个标志换上3 看看是什么效果。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550714589289.jpg)

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1550714633126.jpg)

感觉是不是非常有意思呢！
