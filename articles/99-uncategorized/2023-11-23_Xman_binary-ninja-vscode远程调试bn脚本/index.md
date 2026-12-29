---
title: binary ninja vscode远程调试bn脚本
author: Xman
blog_name: Xman
blog_url: https://xiananren.github.io/
source_url: https://xiananren.github.io/2023/11/23/binary-ninja%E8%B0%83%E8%AF%95python%E8%84%9A%E6%9C%AC
published_at: '2023-11-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 折腾一天的binary脚本远程调试，决定记下来以免下次接着犯错 感谢s0rry的博客给的启示！ 错误记录python配置成本地的python3.11的版本之后，按照官方文档的流程，首先安装了python311的debugpy，然后打开vscode远程调试并正常配置。但是在binaryninja测运行connect_vs...
license: 版权归原作者所有
content_hash: sha256:bfe38129aaea5bb3476a68b0dd584bb87c66eaecd22d6d035e01fc486a1c46c2
---

> **原文标题**：binary ninja vscode远程调试bn脚本
> **作者 / 博客**：Xman（[Xman](https://xiananren.github.io/)）
> **原文链接**：<https://xiananren.github.io/2023/11/23/binary-ninja%E8%B0%83%E8%AF%95python%E8%84%9A%E6%9C%AC>
> **发布日期**：2023-11-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

折腾一天的binary脚本远程调试，决定记下来以免下次接着犯错

感谢s0rry的博客给的启示！

## 错误记录

python配置成本地的python3.11的版本之后，按照官方文档的流程，首先安装了python311的debugpy，然后打开vscode远程调试并正常配置。但是在binaryninja测运行connect_vscode_debugger(port=5678)后显示time out，且vscode远程调试点击后显示访问refuse

## 解决方法

用bn原生的python，用ctrl + p打开搜索栏并选择install python3 module

![image-20231123170410306](./images/01.png)

输入debugpy进行安装，安装的log在这里看，失败的话自己康康原因，我这里是直接成功的

![image-20231123170527440](./images/02.webp)

### by the way

我的脚本需要keystone，安装keystone的时候报错了，解决办法是直接在已经装好keystone的python311的site-package目录下复制keystone文件夹并复制到bn的python的package目录下。我的目录是C:\Users\{yourname}\AppData\Roaming\Binary Ninja\python310\site-packages

![image-20231123170938674](./images/03.webp)

![image-20231123170950659](./images/04.webp)

然后就可以装上了，测试后成功跑通

## final

在python console里运行connect_vscode_debugger(port=5678)后在vscode里面点击远程调试即可调试

## ps

很久后再调又遇到问题了，vs下断断不下来。解决办法也很简单，将launch.json里的路径给设置到需要调试的py脚本的路径就行

## pss

又遇到问题了

![image-20241222145241991](./images/05.webp)

debugpy报错。

### 解决方法

用connect_pycharm_debugger，不用vscode。还方便呢。

![image-20241222150334429](./images/06.webp)

因为加上了自启动，所以现在只需要打开pycharm的时候点调试，然后开bn即可连接上。
