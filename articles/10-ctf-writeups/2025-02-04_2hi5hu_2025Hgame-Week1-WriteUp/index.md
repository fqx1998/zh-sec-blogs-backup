---
title: 2025Hgame- Week1 - WriteUp
author: 2hi5hu
blog_name: 2hi5hu's Blog
blog_url: https://2hi5hu.cn/
source_url: https://2hi5hu.cn/posts/hgame-2025-week1
published_at: '2025-02-04'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: misc Hakuya Want A Girl Friend 知识点省流 本题考查文件十六进制数据翻转 png图片宽高隐写 WP 下载附件打开可以注意到是zip压缩包的十六进制数据，丢到010里保存一下后 然后根据010的模板，可以发现后面跟了一堆其他的数据，而且不难看出是将数据翻转后的png图片，所以后面的数据单独提...
license: 版权归原作者所有
content_hash: sha256:1b248965e2db94d3fa8fe563759b61729c138f956a9e22862e61c7f6900a4a5e
---

> **原文标题**：2025Hgame- Week1 - WriteUp
> **作者 / 博客**：2hi5hu（[2hi5hu's Blog](https://2hi5hu.cn/)）
> **原文链接**：<https://2hi5hu.cn/posts/hgame-2025-week1>
> **发布日期**：2025-02-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## misc

### Hakuya Want A Girl Friend

#### 知识点省流

本题考查文件十六进制数据翻转 png图片宽高隐写

#### WP

下载附件打开可以注意到是zip压缩包的十六进制数据，丢到010里保存一下后

![image-20250204114547534](./images/01.webp)

然后根据010的模板，可以发现后面跟了一堆其他的数据，而且不难看出是将数据翻转后的png图片，所以后面的数据单独提取保存，再进行处理

![image-20250204114754199](./images/02.png)

这边用github上找到的一个脚本进行翻转处理，最后成功还原图片

![image-20250204114933649](./images/03.webp)

打开图片没有任何内容，猜测有隐写，丢给随波逐流梭哈一下，发现宽高被修改了，最后解出了压缩包的密码，解压后得到flag

![image-20250204115056766](./images/04.webp)

### Level 314 线性走廊中的双生实体

#### 知识点省流

本题考查pytorch中的TorchScript（焯）

#### WP

下载附件得到一个entity,pt文件，本质上是pytorch所保存的torchscript模型权重文件，将文件丢到010里可以发现它本质上是个zip文件

![image-20250207195822785](./images/05.webp)

所以修改文件后缀将文件解压出来后，把文件丢给deepseek分析，然后写个脚本解密就出了（本人实在是不懂深度学习）

![image-20250207195905816](./images/06.webp)

### Computer cleanner

#### 知识点省流

本题考查linux分析（不知道咋形容）

#### WP

先根据指示进入虚拟机，题目的内容如下，一开始没看懂是什么意思（后面发现就是将flag拆成了三段，要照着下面三点去分析）

![image-20250204115609658](./images/07.webp)

首先第一个webshell连接密码，一般来说会通过php等文件实现webshell，所以先查找一下有没有比较可疑的php文件，可以发现有一个shell.php,cat一下即可找到第一段flag

![image-20250204120000056](./images/08.webp)

然后我们简单看看这个目录下还有什么内容，可以看到在html目录下有一个日志文档，查看一下可以发现它的上传流量信息

![image-20250204120101542](./images/09.webp)

第二部分需要我们进行简单溯源，不难看到日志中有攻击者的源IP，直接访问这个ip看看，然后就找到了第二段flag

![image-20250204120252594](./images/10.webp)

而第三部分需要我们排查攻击者的目的，因此我们分析流量日志，在最后一段流量可以发现攻击者访问了`~/Documents/flag_part3`文件，因此我们查看一下这个文件内容，然后就可以得到第三段flag

![image-20250204120453757](./images/11.webp)

## WEB

### Pacman

#### 知识点省流

本题考查js分析

#### WP

进入容器后，发现是个吃豆人小游戏，打开开发者工具查看一下他的js源码，虽然说乍一看都被混淆加密了，但是在index.js里还是找到了隐藏信息

![image-20250204113625312](./images/12.webp)

在末尾可以发现有这么一串base64字符串，丢给厨子，显然还有一层加密

![image-20250204113750076](./images/13.png)

![image-20250204113834291](./images/14.webp)

丢给随波逐流梭哈，最终解出如下flag，但提交的时候发现这并不是正解，那我们就再分析一下

![image-20250204113906766](./images/15.png)

然后我在开头发现了一长串内容，简单看了看发现还有一串base64编码字符串

![image-20250204113958394](./images/16.png)

再次处理，又得到了一个新的flag，提交后发现这个flag是正确的

![image-20250204114042444](./images/17.webp)

![image-20250204114054641](./images/18.png)
