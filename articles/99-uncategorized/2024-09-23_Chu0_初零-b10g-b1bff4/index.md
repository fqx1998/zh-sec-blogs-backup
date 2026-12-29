---
title: 初零·b10g~🥝
author: Chu0
blog_name: 初零·b10g
blog_url: https://bowuchuling.github.io/
source_url: https://bowuchuling.github.io/%E7%AC%94%E8%AE%B0%E5%9B%BE/SSTI%20Test.html
published_at: '2024-09-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: '初零·b10g~🥝 | 初零·b10g~🥝 const GLOBAL_CONFIG = { root: ''/'', algolia: undefined, localSearch: {"path":"/search.xml","preload":true,"languages":{"hits_empty":"找不到您查询...'
license: 版权归原作者所有
content_hash: sha256:f7b5ccb9de13fee1e0a0de3dd0c2434dc3377b9d16e4d12122d4d6eaa00bc5bc
---

> **原文标题**：初零·b10g~🥝
> **作者 / 博客**：Chu0（[初零·b10g](https://bowuchuling.github.io/)）
> **原文链接**：<https://bowuchuling.github.io/%E7%AC%94%E8%AE%B0%E5%9B%BE/SSTI%20Test.html>
> **发布日期**：2024-09-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

初零·b10g~🥝 | 初零·b10g~🥝

[文章

31](/archives/)[标签

6](/tags/)[分类

8](/categories/)

---

[首页](/)

[文章](javascript:void(0);)

- [归档](/archives/)
- [标签](/tags/)
- [分类](/categories/)

[休闲](javascript:void(0);)

- [八音盒](/life/music/)
- [影院](/life/movies/)
- [游戏](/life/games/)

[社交](javascript:void(0);)

- [留言板](/comments/)
- [友人帐](/social/link/)

[网站](javascript:void(0);)

- [文章统计](/site/echarts/)
- [旧时光](/site/time/)

[个人](javascript:void(0);)

- [唠叨](/personal/bb/)
- [恋爱小屋](/personal/love/)
- [关于](/personal/about/)

[初零·b10g~🥝](/)

[首页](/)

[文章](javascript:void(0);)

- [归档](/archives/)
- [标签](/tags/)
- [分类](/categories/)

[休闲](javascript:void(0);)

- [八音盒](/life/music/)
- [影院](/life/movies/)
- [游戏](/life/games/)

[社交](javascript:void(0);)

- [留言板](/comments/)
- [友人帐](/social/link/)

[网站](javascript:void(0);)

- [文章统计](/site/echarts/)
- [旧时光](/site/time/)

[个人](javascript:void(0);)

- [唠叨](/personal/bb/)
- [恋爱小屋](/personal/love/)
- [关于](/personal/about/)

[PAGE_NAME](javascript:scrollToTop())

搜索

# SSTI Test

测试代码

```python
from flask import Flask,request,render_template_string

app = Flask(__name__)

@app.route("/")
def test():
    code1 = request.args.get('id','Guest')
    return render_template_string(code1)

app.run()
```

object类的常见公共属性

| 属性名 | 效果 |
| --- | --- |
| _*dict*_ | 该对象的属性和方法的字典(获取实例属性) |
| _*doc*_ | 该对象的文档字符串 |
| _*module*_ | 该对象所在的模块名称 |
| _*name*_ | 该对象的名称 |
| _*class*_ | 该对象的类 |
| _*bases*_ | 该对象的基类 |
| _*mro*_ | 该对象的方法解析顺序 |
| _*init*_ | 构造函数，用于创建新对象 |
| _*del*_ | 析构函数，用于销毁对象 |
| _*str*_ | 将对象转换为字符串 |
| _*len*_ | 获取对象的长度 |
| _*repr*_ | 获取对象的可读性较强的表示形式 |
| _*getitem*_ | 通过索引获取对象的元素 |
| _*setitem*_ | 通过索引设置对象的元素 |
| _*delitem*_ | 通过索引删除对象的元素 |
| _*iter*_ | 用于迭代对象 |
| _*contains*_ | 判断对象是否包含某个元素 |

---

评论

🐟认真摸鱼中

**Chu0🥝**

Future is now 🍭🍭🍭

[文章

31](/archives/)[标签

6](/tags/)[分类

8](/categories/)

[前往小窝](https://github.com/bowuchuling "前往作者的Github")

通讯录

推荐友人🍔1[晨曦

诶嘿嘿嘿，web佬喔，good brother！](https://chenxi9981.github.io/ "晨曦")

最新文章

[春秋云境 Flarum](/posts/chunqiu_Flarum.html "春秋云境 Flarum")2024-09-23

[春秋云境 Privilege](/posts/chunqiu_Privilege.html "春秋云境 Privilege")2024-09-22

[春秋云境 Delivery](/posts/chunqiu_Delivery.html "春秋云境 Delivery")2024-09-22

小站资讯

文章数目 :

31

本站总字数 :

6.1w

本站访客数 :

本站总访问量 :

最后更新时间 :

格言🧬

再看看那个光点，它就在这里，这是家园，这是我们 —— 你所爱的每一个人，你认识的一个人，你听说过的每一个人，曾经有过的每一个人，都在它上面度过他们的一生✨

[点击开启星辰之旅](https://stellarium.org/)

猜你想看💡

- [魔改指南](/posts/eec9786.html)[网址导航](/box/nav/)
- [我的朋友](/social/link/)[留点什么](/comments/)
- [关于作者](/personal/about/)[文章归档](/archives/)
- [文章分类](/categories/)[文章标签](/tags/)
- [我的画廊](/box/Gallery/)[我的唠叨](/personal/bb/)
- [建设进程](/site/time/)[网站统计](/site/census/)

推荐友链⌛

**©2022-2024****By Chu0🥝**

0%

搜索

数据库加载中

---

[复制](javascript:rmf.copySelect();)[百度搜索](javascript:window.open("https://www.baidu.com/s?wd="+window.getSelection().toString());window.location.reload();)

[转到链接](javascript:window.open(window.getSelection().toString());window.location.reload();)

[粘贴](javascript:rmf.paste())

[空降评论](#post-comment)[复制本文地址](javascript:rmf.copyWordsLink())

[新窗口打开](javascript:rmf.openWithNewTab())[转到链接](javascript:rmf.open())[复制链接](javascript:rmf.copyLink())

[保存图片](javascript:rmf.saveAs())[在新窗口打开](javascript:rmf.openWithNewTab())[复制图片链接](javascript:rmf.copyLink())

[随便逛逛](javascript:randomPost())[昼夜切换](javascript:switchNightMode();)[关于博客](/personal/about/)[美化设置](javascript:toggleWinbox();)[切换全屏](javascript:rmf.fullScreen();)[打印页面](javascript:window.print();)
