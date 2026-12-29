---
title: 伪装工业防火墙软件的病毒样本分析
author: aiyakami
blog_name: Aiyakami的博客
blog_url: https://aiyakami.github.io/
source_url: https://aiyakami.github.io/2025/02/06/%E4%BC%AA%E8%A3%85%E5%B7%A5%E4%B8%9A%E9%98%B2%E7%81%AB%E5%A2%99%E8%BD%AF%E4%BB%B6%E7%9A%84%E7%97%85%E6%AF%92%E6%A0%B7%E6%9C%AC%E5%88%86%E6%9E%90
published_at: '2025-02-06'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags: []
summary: 初始样本伪装成防火墙安装程序，使用的NSIS打包程序，NSIS是一个开源的打包安装项目，该样本对其源码进行了修改，常规的NSIS提取脚本无法提取NSIS安装设置脚本​动态创建一系列文件​​​​​​​​​​​​​​​通过动态函数调用注入代码到windows.storage.dll里创建cmd.exe进程，传入参数为”\“...
license: 版权归原作者所有
content_hash: sha256:b9d9d6137f2d7f3cae73bff6a14a3a175c1e6393966f57abb97437dbaeb746ac
---

> **原文标题**：伪装工业防火墙软件的病毒样本分析
> **作者 / 博客**：aiyakami（[Aiyakami的博客](https://aiyakami.github.io/)）
> **原文链接**：<https://aiyakami.github.io/2025/02/06/%E4%BC%AA%E8%A3%85%E5%B7%A5%E4%B8%9A%E9%98%B2%E7%81%AB%E5%A2%99%E8%BD%AF%E4%BB%B6%E7%9A%84%E7%97%85%E6%AF%92%E6%A0%B7%E6%9C%AC%E5%88%86%E6%9E%90>
> **发布日期**：2025-02-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

初始样本伪装成防火墙安装程序，使用的NSIS打包程序，NSIS是一个开源的打包安装项目，该样本对其源码进行了修改，常规的NSIS提取脚本无法提取NSIS安装设置脚本

![](./images/01.webp)

​
动态创建一系列文件

![](./images/02.webp)

​
​

![](./images/03.webp)

​
​

![](./images/04.webp)

​
​

![](./images/05.webp)

​
​

![](./images/06.webp)

​
​

![](./images/07.webp)

​
​

![](./images/08.webp)

​
​

![](./images/09.webp)

​
通过动态函数调用注入代码到windows.storage.dll里创建cmd.exe进程，传入参数为”\“C:\\Windows\\System32\\cmd.exe\“ /c copy Kilometers Kilometers.cmd && Kilometers.cmd”，这里创建进程通过dwCreationFlags 中传入 CREATE_SUSPENDED，新进程的主线程将处于挂起状态

![](./images/10.webp)

​
​

![](./images/11.webp)

​
Kilometers.cmd脚本经过高度混淆

![](./images/12.webp)

​
解混淆之后，主要的操作有将原本的文件Montreal处理后生成pin.com文件，将之前释放的其他文件合并成W文件cmd /c copy /b ..\Donations + ..\Advantages + ..\Longitude + ..\Shopzilla + ..\Terror + ..\Sunrise + ..\Ko + ..\Deny + ..\Curve + ..\Bundle + ..\Shakira W

![](./images/13.webp)

​
之后通过resumethread重启cmd.exe进程的主线程，使得上面的cmd脚本运行
​

![](./images/14.webp)

​
恢复主线程后，就在目标目录释放pin.com文件并传入w文件作为参数启动，之后删除W文件

![](./images/15.webp)

​
创建W文件过程，将之前释放的文件合并成W文件cmd /c copy /b ..\Donations + ..\Advantages + ..\Longitude + ..\Shopzilla + ..\Terror + ..\Sunrise + ..\Ko + ..\Deny + ..\Curve + ..\Bundle + ..\Shakira W

![](./images/16.webp)

​
PIN.COM的执行，传入W文件后才会进入正确分支，参数不对将执行错误逻辑

![](./images/17.webp)

​
打开W文件

![](./images/18.webp)

​
​

![](./images/19.webp)

​
解密W文件

![](./images/20.webp)

​
解码后的指令

![](./images/21.webp)

​
提取指令执行

![](./images/22.webp)

​
通过操作名称遍历注册的操作获取操作功能的代码执行地址

![](./images/23.webp)

​
将后门代码注入explorer进程执行

![](./images/24.webp)

​
openprocess通过动态函数调用

![](./images/25.webp)

​
​

![](./images/26.webp)

​
最终在explorer.exe中执行后门逻辑
