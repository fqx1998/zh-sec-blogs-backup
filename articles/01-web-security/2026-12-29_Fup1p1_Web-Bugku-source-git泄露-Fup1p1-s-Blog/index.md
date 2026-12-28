---
title: 【Web】Bugku source（git泄露）-Fup1p1 's Blog
author: Fup1p1
blog_name: Fup1p1 's Blog-null
blog_url: https://www.fup1p1.cn/
source_url: https://www.fup1p1.cn/archives/web
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Fup1p1 傅晋元
summary: site.seo.description
license: 版权归原作者所有
content_hash: sha256:4d60fd85218efb6fe770fb46a7f51e1b7d63068aa43e5d5705eeb35a7a19f63d
---

> **原文标题**：【Web】Bugku source（git泄露）-Fup1p1 's Blog
> **作者 / 博客**：Fup1p1（[Fup1p1 's Blog-null](https://www.fup1p1.cn/)）
> **原文链接**：<https://www.fup1p1.cn/archives/web>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 【Web】Bugku source

（这题真会放烟雾弹，无语子了，你是[烟妹](https://www.bilibili.com/read/cv2265609/)吗o(╥﹏╥)o）

![QQ截图20220416220145](./images/01.webp)

[题目传送门](https://ctf.bugku.com/challenges/detail/id/168.html)

## 一、初步尝试

点开网页，除了两行冰冷冷的文字，没啥线索。

![](./images/02.webp)

检查网页源代码，常规操作了属于是

![QQ截图20220416220659](./images/03.webp)

OHHHHHHHHH!
此时我的大脑飞速运转，base64解码后就是flag吗？这题这么水吗？(出题者（此时露出了邪恶且变态的笑容）:嘿嘿，Too young,too naive!Smoke out！)可惜我没有烟雾保护头盔。

base64解码:

![QQ截图20220416220913](./images/04.webp)

怎么看都不是flag!!!(〃＞皿＜)

---

## 二、~~垂死挣扎~~若有所思

![QQ截图20220417135423](./images/05.webp)

题目都这么提示你了，我们打开kali，使用工具dirsearch，开始暴力扫网站下的目录。

```
python dirsearch.py -u  http://114.67.175.224:14691/
```

![QQ截图20220417141126](./images/06.webp)

满屏的git文件，生怕你看不见。但是我却看见了倒数第四行 /flag.txt
进去看看！(〃'▽'〃)不会真的就是flag吧。

![QQ截图20220417141312](./images/07.webp)

tnn滴，玩阴的是吧！！！(•́へ•́╬)

## 三、确定方向（无路可走罢了）

这么多git文件，难道是传说中的———[git文件泄露](https://blog.csdn.net/xy_sunny/article/details/107620695)
先用linux命令wget去递归下载.git文件

```
wget -r http://114.67.175.224:14691/.git
```

然后查看git日志。（为什么不用log，而是用reflog(reference log即参考日志)，因为reflog可以查看到删除的commit，log只能显示所有提交过的版本信息，这就是为什么 reflog被称为后悔药了。）
然后得到下图

![QQ截图20220417135910](./images/08.webp)

7位字符为commit的id，我们对其一个个查看，你以为我会信你的flag is here?😡)
##四、 不断的尝试(坐牢)

```
git show +(commit id)
```

### 尝试一

![QQ截图20220417135935](./images/09.webp)

### 尝试二

![QQ截图20220417135923](./images/10.webp)

### 尝试三

![QQ截图20220417135946](./images/11.webp)

### 尝试四

![QQ截图20220417140015](./images/12.webp)

### 尝试五

![QQ截图20220417140033](./images/13.webp)

flag终于是对的了，✿✿ヽ(°▽°)ノ✿。

PS:第一次接触git相关知识，还没有完全领悟，以后会整理一篇关于git的博客。
如有错误，望指正。包容包容蒟蒻┭┮﹏┭┮。
最后吐槽bugku，我为了写题解，打开已解决的题的场景还要3金币，我真无语啦！！！日内瓦！退钱！

![QQ截图20220417140408](./images/14.webp)
