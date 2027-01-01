---
title: bin实用小工具
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/bin%E5%AE%9E%E7%94%A8%E5%B0%8F%E5%B7%A5%E5%85%B7
published_at: '2018-06-14'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags:
- 博客
- mian
- intmian
- mian的技术分享
- 面的技术分享
- mian的个人网站
- mian的博客
- 面的博客
- mian's blog
- mian blog
summary: '发表于 2018-06-14 更新于 2023-04- 22 作者 mian 34 分钟 阅读 一些bin学习过程中常用的工具 glibc版本<= 2.23 Ubuntu: <https://mirrors.aliyun.com/ubuntu-releases/16.04/>
  你大可换其他的，例如kali window...'
license: 版权归原作者所有
content_hash: sha256:4ca9797b837bf27f73c1d9c0e6f6ce5041882654695c13cdb924c581ad66c4d4
---

> **原文标题**：bin实用小工具
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/bin%E5%AE%9E%E7%94%A8%E5%B0%8F%E5%B7%A5%E5%85%B7>
> **发布日期**：2018-06-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2018-06-14*

更新于
*2023-04-
22*

作者
*mian*

*3~4 分钟*
阅读

一些bin学习过程中常用的工具

## 环境

glibc版本<= 2.23

## bin必要工具：

Ubuntu:
<https://mirrors.aliyun.com/ubuntu-releases/16.04/>
你大可换其他的，例如kali

windows：
不解释

IDA7.0:
链接：<https://pan.baidu.com/s/1s9K1TurV_bvlnWAAGJ4z-g> 密码：1e9i

没有IDA不知道怎么做bin题。。。

## pwn必要工具：

pwntools:
apt-get update
apt-get install python2.7 python-pip python-dev git libssl-dev libffi-dev build-essential
pip install --upgrade pip
pip install --upgrade pwntools

pwn题必备，使用方法可以百度下，很容易找到的

Pwngdb:
链接：<https://pan.baidu.com/s/1XtbuCfh_09ahlNAdly-KcA> 密码：mfz0

gdb的插件，简直是太好用了

msfvenom:
<https://github.com/rapid7/metasploit-framework/wiki/Nightly-Installers>

shellcode生成工具，可以生成各种要求的shellcode，蛮好用的

roputils:
<https://github.com/inaz2/roputils>

和pwntools一起导入可能有点问题，一开始可能用不到，我用这个做过dl-resolve的题

ROPgadget:
<https://github.com/JonathanSalwan/ROPgadget>

ROP基本也是做pwn必备的东西，用法看自行看readme

## Re必要工具：

听逆向大神说好像一个IDA可以走天下了......
此外还需要用到OD。偶发性地，还需要一些小工具。

> 建议安装吾爱破解工具包，再把里面的IDA等更新到最新版本。

## 小建议：

> 有余力的朋友建议购买正版。

> 要下载github上的东西，可以在虚拟机里输入 git clone +项目地址

[从零开始的ctf之路](/categories/从零开始的ctf之路)

[pwn](/tags/pwn)[re](/tags/re)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[7月 15, 2018

#### ROP与ROP的实践](/archives/rop%E4%B8%8Erop%E7%9A%84%E5%AE%9E%E8%B7%B5)

[6月 15, 2018

#### 巧绕NX与ascii armoring-ret2plt](/archives/%E5%B7%A7%E7%BB%95nx%E4%B8%8Easciiarmoring-ret2plt)

[6月 14, 2018

#### linux上的链接](/archives/linux%E4%B8%8A%E7%9A%84%E9%93%BE%E6%8E%A5)

[下一篇

堆与最基本的堆溢出-fastbin](/archives/%E5%A0%86%E4%B8%8E%E6%9C%80%E5%9F%BA%E6%9C%AC%E7%9A%84%E5%A0%86%E6%BA%A2%E5%87%BA-fastbin)
[上一篇

格式化字符串漏洞](/archives/%E6%A0%BC%E5%BC%8F%E5%8C%96%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%BC%8F%E6%B4%9E)
