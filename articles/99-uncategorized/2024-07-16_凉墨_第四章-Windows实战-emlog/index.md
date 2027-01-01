---
title: 第四章-Windows实战-emlog
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/07/16/%E7%AC%AC%E5%9B%9B%E7%AB%A0-Windows%E5%AE%9E%E6%88%98-emlog
published_at: '2024-07-16'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 简介1234567by：https://xj.edisec.net/challenges/61服务器场景操作系统 Windows服务器账号密码 administrator xj@1234561.通过本地 PC RDP到服务器并且找到黑客植入
  shell,将黑客植入 shell 的密码 作为 FLAG 提交;2.通过本地...
license: 版权归原作者所有
content_hash: sha256:362f2b194960fd046ff06bd9e098d1516735a55e4048026536addaa2c76c604a
---

> **原文标题**：第四章-Windows实战-emlog
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/07/16/%E7%AC%AC%E5%9B%9B%E7%AB%A0-Windows%E5%AE%9E%E6%88%98-emlog>
> **发布日期**：2024-07-16 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by：https://xj.edisec.net/challenges/61
服务器场景操作系统 Windows
服务器账号密码 administrator xj@123456
1.通过本地 PC RDP到服务器并且找到黑客植入 shell,将黑客植入 shell 的密码 作为 FLAG 提交;
2.通过本地 PC RDP到服务器并且分析黑客攻击成功的 IP 为多少,将黑客 IP 作为 FLAG 提交;
3.通过本地 PC RDP到服务器并且分析黑客的隐藏账户名称,将黑客隐藏账户名称作为 FLAG 提交;
4.通过本地 PC RDP到服务器并且分析黑客的挖矿程序的矿池域名,将黑客挖矿程序的矿池域名称作为(仅域名)FLAG 提交;
```

### 1.通过本地 PC RDP到服务器并且找到黑客植入 shell,将黑客植入 shell 的密码 作为 FLAG 提交;

使用D盾扫描网站目录

![image-20240716170742295](./images/01.webp)

得到已知后门

![image-20240716170934562](./images/02.png)

```
flag{rebeyond}
```

### 2.通过本地 PC RDP到服务器并且分析黑客攻击成功的 IP 为多少,将黑客 IP 作为 FLAG 提交;

![image-20240716171239307](./images/03.webp)

![image-20240716171312084](./images/04.webp)

![image-20240716171445508](./images/05.webp)

定位到shell.php 然后 在日志文件中搜索”shell.php” 定位到192.168.126.1

```
flag{192.168.126.1}
```

### 3.通过本地 PC RDP到服务器并且分析黑客的隐藏账户名称,将黑客隐藏账户名称作为 FLAG 提交;

隐藏用户直接使用`net user`是查不出来
可以进计算机管理 查本地用户和组 或者 直接进用户目录看看

![image-20240716172140342](./images/06.webp)

![image-20240716172336082](./images/07.webp)

```
flag{hacker138}
```

### 4.通过本地 PC RDP到服务器并且分析黑客的挖矿程序的矿池域名,将黑客挖矿程序的矿池域名称作为(仅域名)FLAG 提交;

![image-20240716172423828](./images/08.webp)

看图标 可以显然知道是一个python打包的exe文件
使用pyinstxtractor尝试进行解包

![image-20240716191031627](./images/09.webp)

![image-20240716191106861](./images/10.webp)

可以使用在线平台进行pyc进行反编译
但是 都失败了、、、
实在不行就拿记事本硬看了
推荐在线反编译平台：
[pyc反编译 - 工具匠 (toolkk.com)](https://toolkk.com/tools/pyc-decomplie)
[python反编译 - 在线工具 (tool.lu)](https://tool.lu/pyc/)
[在线Python pyc文件编译与反编译 (lddgo.net)](https://www.lddgo.net/string/pyc-compile-decompile)

工具可以使用：
[uncompyle6安装使用方法-CSDN博客](https://blog.csdn.net/tianya_lu/article/details/129825551)
[Python 反编译：pycdc工具的使用-CSDN博客](https://blog.csdn.net/qq_63585949/article/details/127080253?utm_medium=distribute.pc_relevant.none-task-blog-2~default~baidujs_baidulandingword~default-1-127080253-blog-132512142.235%5Ev43%5Epc_blog_bottom_relevance_base2&spm=1001.2101.3001.4242.2&utm_relevant_index=4)

![image-20240716201834342](./images/11.webp)

这回在线平台和工具的报错一致、、、
直接拿记事本查看了、、、

![image-20240716202012992](./images/12.webp)

```
flag{wakuang.zhigongshanfang.top}
```
