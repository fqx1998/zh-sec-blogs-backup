---
title: 关于谷歌c++编程规范
author: intmian
blog_name: mian的博客
blog_url: https://www.intmian.com/
source_url: https://www.intmian.com/archives/%E5%85%B3%E4%BA%8E%E8%B0%B7%E6%AD%8Cc%E7%BC%96%E7%A8%8B%E8%A7%84%E8%8C%83
published_at: '2018-08-11'
archived_at: '2027-01-02'
category: 80-dev-ops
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
summary: 良好的命名真的很重要谷歌命名规范一个图片大纲![图片大纲](google.png)附上我看见过的最全面的博客谷歌c++规范为啥不用匈牙利命名法早期坚定拥护匈牙利命名法的Microsoft在 .NET Framework后，已经不再建议程序员使用匈牙利命名法了。微软新的变量名称建议General
  Na
license: 版权归原作者所有
content_hash: sha256:0cd9805dc598d40707b078e82e99ab580d3295b8682e72e6f6bb934c1f88d0c3
---

> **原文标题**：关于谷歌c++编程规范
> **作者 / 博客**：intmian（[mian的博客](https://www.intmian.com/)）
> **原文链接**：<https://www.intmian.com/archives/%E5%85%B3%E4%BA%8E%E8%B0%B7%E6%AD%8Cc%E7%BC%96%E7%A8%8B%E8%A7%84%E8%8C%83>
> **发布日期**：2018-08-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2018-08-11*

更新于
*2023-04-
22*

作者
*mian*

*3~4 分钟*
阅读

良好的命名真的很重要

## 谷歌命名规范

**一个图片大纲**

![google.png](./images/01.webp)

附上我看见过的最全面的博客

[谷歌c++规范](http://zh-google-styleguide.readthedocs.io/en/latest/google-cpp-styleguide/contents/)

## 为啥不用匈牙利命名法

早期坚定拥护匈牙利命名法的Microsoft在 .NET Framework后，已经不再建议程序员使用匈牙利命名法了。

微软新的变量名称建议General Naming Conventions原文如下：

> Donot use Hungarian notation. Hungarian notation isthe practice of including a prefix in identifiers to encode some metadata aboutthe parameter, such as the data type of the identifier.

附上一句很经典的原话：

> “避免使用匈牙利记法，它会让你的承诺落空。赘物并非信息，而是混淆耳目的伪信息。”

## 谷歌规范检查工具

Cpplint是一个python脚本，Google使用它作为自己的C代码规范检查工具。如果你所在的公司也使用Google C代码规范，那么你有必要了解下Cpplint。

下面说一下Cpplint在windows下的简单使用：

1. 从[此处](http://google-styleguide.googlecode.com/svn/trunk/cpplint/cpplint.py)下载cpplint.py源码，并将其存放到D:\soft\Cpplint\cpplint.py中；
2. 安装python2，并将D:\ProgramFiles\Python27 添加到系统环境变量Path中；

vs用户可以参考[这个博文](https://www.jianshu.com/p/64aa95820165)来进行配置。

---

[从零开始的编程之路](/categories/从零开始的编程之路)

[编程](/tags/编程)[c++](/tags/c)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[11月 8, 2019

#### 右值、右值引用、移动语义与完美转发](/archives/%E5%8F%B3%E5%80%BC%E5%8F%B3%E5%80%BC%E5%BC%95%E7%94%A8%E7%A7%BB%E5%8A%A8%E8%AF%AD%E4%B9%89%E4%B8%8E%E5%AE%8C%E7%BE%8E%E8%BD%AC%E5%8F%91)

[9月 23, 2019

#### leetcode contest 155 writeup](/archives/leetcodecontest155writeup)

[9月 20, 2019

#### leetcode contest 154 writeup](/archives/leetcodecontest154writeup)

[下一篇

hexo原生无插件快速引入图片](/archives/hexo%E5%8E%9F%E7%94%9F%E6%97%A0%E6%8F%92%E4%BB%B6%E5%BF%AB%E9%80%9F%E5%BC%95%E5%85%A5%E5%9B%BE%E7%89%87)
[上一篇

耦合与解耦](/archives/%E8%80%A6%E5%90%88%E4%B8%8E%E8%A7%A3%E8%80%A6)
