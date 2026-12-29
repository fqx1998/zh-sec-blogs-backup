---
title: Cobalt strike3.8 中文支持(Update)
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/CS3_8_chinese_support.html
published_at: '2018-04-01'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- cobaltstrike
summary: 0x00 简介cobaltstrike3.10 已经出来很久了，其中最吸引人的可能就是他已经支持中文了，但是貌似很久以来都没在网上看到3.10的资源，所以就没办法，拿手上的3.8 改改将就用。 0x01 反编译首先我们要对cobaltstrike3.8进行反编译，这里可以参照之前破解的方法，戳我,使用jad进行反编译。...
license: 版权归原作者所有
content_hash: sha256:a14eae67ba699f409f71fbeda5c65ea073bd73515e82a56ff6d29d0e3dce3d5b
---

> **原文标题**：Cobalt strike3.8 中文支持(Update)
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/CS3_8_chinese_support.html>
> **发布日期**：2018-04-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 简介

cobaltstrike3.10 已经出来很久了，其中最吸引人的可能就是他已经支持中文了，但是貌似很久以来都没在网上看到3.10的资源，所以就没办法，拿手上的3.8 改改将就用。

## 0x01 反编译

首先我们要对cobaltstrike3.8进行反编译，这里可以参照之前破解的方法，[戳我](https://evi1cg.github.io/archives/CobaltStrike_3_8_Cracked-html.html),使用[jad](https://varaneckas.com/jad/)进行反编译。

![1522336230599.png](./images/01.webp)

## 0x02 修改代码

要怎么定位到要改哪里呢？
我们可以看一下CS的输出：

![1522336286954.png](./images/02.webp)

可以看到在输出之前有**`received output`**,所以我们就可以检索这个关键字，马上可以定位到`BeaconC2.class`文件，搜索“received output”一共有5个结果：

![1522336540818.png](./images/03.webp)

查看代码如下：

![1522336597408.png](./images/04.webp)

可以看到，输出的结果是由CommonUtils类的bString方法返回的，定位到CommonUtils.class文件查看代码：

![1522336678669.png](./images/05.webp)

可以看到传过来的数据使用 ISO8859-1 进行了编码。ISO8859-1属于`单字节`编码，最多能表示的字符范围是0-255，应用于英文系列。比如，字母a的编码为0x61=97。 很明显， ISO8859-1 编码表示的字符范围很窄，无法表示中文字符。这就是CS无法显示中文的原因。经过测试，使用 ISO8859-1 进行中间编码是不会导致数据丢失的。那么我们是不是可以修改代码把编码转过来来呢？当然可以 ！

但是由于自己比较菜，直接修改CommonUtils.java以后编译不过去（表示很难受，如果你会编译，还希望不吝赐教）。所以只能去修改BeaconC2.java。

经过多次测试，发现在CS上执行命令以后返回的结果编码为GBK，所以转码过程为
CommonUtils.java转码：

```clean
GBK -> ISO8859-1
```

我们要修改的BeaconC2.

```clean
ISO8859-1 -> GBK -> UTF-8
```

所以思路就很明朗了，我们只需要在传入rest之前把中文转换成UTF-8就可以了，代码也很简单，测试如下：

![1522337535419.png](./images/06.webp)

所以关键代码为：

```java
String tmp = CommonUtils.bString(CommonUtils.readAll(in));
String tmp1 = new String(tmp.getBytes("ISO8859-1"),"gbk");
String rest = new String(tmp1.getBytes(),"utf-8");
```

源代码是这样：

![1522337880400.png](./images/07.webp)

修改以后是这样：

![1522337852391.png](./images/08.webp)

所以找到所有的:

```java
String rest = CommonUtils.bString(CommonUtils.readAll(in));
```

替换即可。

## 0x03 编译替换

修改以后，需要把BeaconC2.java编译之后替换原来的BeaconC2.class。编译方法很简单，只需要把BeaconC2.java放到解压以后的CS目录，执行以下命令：

```bash
javac -classpath . BeaconC2.java -Xlint:unchecked
```

在这里，可能会碰到以下报错

![1522338365724.png](./images/09.webp)

这里可以改一下代码，将

```java
import c2profile.MalleableHook.MyHook;
import dns.DNSServer.Handler;
```

改为：

```java
import c2profile.MalleableHook;
import dns.DNSServer;
```

在进行编译即可。之后将原来的BeaconC2.class替换，我们的CS就修改完成了。

## 0x04 效果

这里录了一个DEMO:

![CS.gif](./images/10.gif)

## 0x05 纠错

经过小伙伴的反馈以及我自己的测试，发现这么粗暴的改是有问题的，如果把所有输出的编码都改了，会使得程序流程走不通，部分功能不能使用，所以还是要针对性的修改。也就是在`BeaconC2.class` 中修改想要的输出部分，首先，检索`received output`, 把其对应的

```java
String rest = CommonUtils.bString(CommonUtils.readAll(in));
```

替换，之后经过测试 `type == 22` 是回显文件列表的，所以我们只需要修改这部分就好了。如下图：

![1522599287195.png](./images/11.webp)

这样就不会造成程序其他功能上的错误了。关于上传，下载，执行等，都写在`TaskBeacon.class` 里面，可以针对性对其编码进行修改。这里就不详细说明了，有兴趣的可以自己去读一下代码，关于文件浏览，我们可以定位到
`aggressor/windows/FileBrowser.class`,其双击事件代码如下：

![1522637355520.png](./images/12.webp)

调用了`ls` 方法：

![1522637409194.png](./images/13.webp)

ls 方法调用了 `beacons.task_ls`,快速定位到`server/Beacons.class`, 由于双击事件是取得返回转码以后的文字，所以要让功能正常使用，我们需要再将编码转回去，修改如下：

![1522637549907.png](./images/14.webp)

这样就可以正常使用文件浏览功能了，以上替换的class文件已经推到了github，欢迎小伙伴一起来修改bug~

GIT : [CS_Chinese_support](https://github.com/ridter/CS_Chinese_support)
