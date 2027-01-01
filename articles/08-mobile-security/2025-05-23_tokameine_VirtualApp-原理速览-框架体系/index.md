---
title: VirtualApp 原理速览 - 框架体系
author: tokameine
blog_name: TokameinE - 雨声淅淅沥沥，犬吠永不止息
blog_url: https://tokameine.top/
source_url: https://tokameine.top/2025/05/24/VirtualApp%20%E5%8E%9F%E7%90%86%E9%80%9F%E8%A7%88%20-%20%E6%A1%86%E6%9E%B6%E4%BD%93%E7%B3%BB
published_at: '2025-05-23'
archived_at: '2027-01-01'
category: 08-mobile-security
tags: []
summary: '文章发布时间: 2025-05-24 最后更新时间: 2025-05-27 从很早以前就一直很好奇 VirtualApp 的相关技术，但是一直抽不出时间。正巧最近想试着自己照猫画虎开发一个类似的容器化应用，并做一些定制化的需求，因此抽空把整个项目过了一遍，也正好帮我整理一遍过去一直对整个
  Android 系统较为模糊的...'
license: 版权归原作者所有
content_hash: sha256:a485033b1c430b1520df41b23f75567f77704d28f75b0a1f2d78305f99f971fe
---

> **原文标题**：VirtualApp 原理速览 - 框架体系
> **作者 / 博客**：tokameine（[TokameinE - 雨声淅淅沥沥，犬吠永不止息](https://tokameine.top/)）
> **原文链接**：<https://tokameine.top/2025/05/24/VirtualApp%20%E5%8E%9F%E7%90%86%E9%80%9F%E8%A7%88%20-%20%E6%A1%86%E6%9E%B6%E4%BD%93%E7%B3%BB>
> **发布日期**：2025-05-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

文章发布时间:

2025-05-24

最后更新时间:

2025-05-27

---

![](./images/01.webp)

# 前言

从很早以前就一直很好奇 VirtualApp 的相关技术，但是一直抽不出时间。正巧最近想试着自己照猫画虎开发一个类似的容器化应用，并做一些定制化的需求，因此抽空把整个项目过了一遍，也正好帮我整理一遍过去一直对整个 Android 系统较为模糊的认知。

# 速览规划

以下是本系列的速览规划：

0. VirtualApp 原理速览 - 框架体系概述
1. Activity 启动流程 - 我想我们需要先清楚正常的应用是如何启动的
2. 容器内 APP 启动流程 - 四大组件 Activity 是如何实现的
3. 容器内 Service 启动流程 - 四大组件 Service 是如何实现的
4. Broadcast Receiver 容器内实现 - 四大组件 Broadcast Receiver 是如何实现的
5. Content Provider 容器内实现 - 四大组件 Content Provider 是如何实现的
6. 路径重定向和 Xposed 注入时机分析 - 容器内应用的数据访问如何正常进行以及 Xposed 是如何被注入的

# 技术框架

![](./images/02.webp)

VA 框架对应用的操作涉及三个层面：

- Java
- Framework
- Native
  技术只在应用层进行，因此无需 root 。一言蔽之，**欺骗系统**让系统以为应用已安装，同时也**欺骗应用**，让应用以为自己被安装。

| 层次 | 主要工作 |
| --- | --- |
| VA Space | 由VA提供了一个内部的空间，用于安装要在其内部运行的APP，这个空间是系统隔离的。 |
| VA Framework | 这一层主要给Android Framework和VAPP做代理，这也是VA的核心。VA提供了一套自己的VA Framework，处于**Android Framework与VA APP之间**。  1. 对于VAPP，其访问的**所有系统Service**均已被 `VA Framework` 代理，它会修改VAPP的请求参数，将其中与VAPP安装信息相关的全部参数**修改为宿主的参数**之后发送给Android Framework（有部分请求会发送给自己的VA Server直接处理而不再发送给Android系统）。这样Android Framework收到VAPP请求后检查参数就会认为没有问题。  2. 待Android系统对该请求处理完成返回结果时，VA Framework同样也会拦截住该返回结果，此时再将原来修改过的参数全部还原为VAPP请求时发送的。  这样VAPP与Android系统的交互也就能跑通了。 |
| VA Native | 在这一层主要为了完成2个工作，**IO重定向**和VA APP与Android系统交互的**请求修改**。  1. IO重定向是因为可能有部分APP会通过写死的绝对**路径访问**，但是如果APP没有安装到系统，这个路径是不存在的，通过IO重定向，则将其转向VA内部安装的路径。  2. 另外有部分jni函数在**VA Framework中无法hook的**，所以需要在native层来做hook。 |

# 代码框架

> 考虑到现有开源的 VirtualApp 只支持老版本 Android，因此选择原理相同的 blackbox 进行参考
> 仓库地址：<https://github.com/Monster-GM/sandbox>

项目代码分为两个模块：

- app模块：用户操作与UI模块
- Bcore模块：此模块为秘盒空间的核心模块，负责完成整个应用的调度
  - src/main：VirtualApp框架代码
  - pine：Hook框架
  - 其他

本系列文章会主要关心其中的 VirtualApp 框架实现部分。

[← 下一篇 VirtualApp原理速览 - Activity 原生启动流程](/2025/05/24/VirtualApp%E5%8E%9F%E7%90%86%E9%80%9F%E8%A7%88%20-%20Activity%20%E5%8E%9F%E7%94%9F%E5%90%AF%E5%8A%A8%E6%B5%81%E7%A8%8B/)

[恰逢周四，我心里想着肯德基，路过了麦当劳，却还是点了拼好饭里的华莱士。呼吸一如镣铐，倦怠诱发虚无，一切皆是虚妄，万事皆为徒劳。 上一篇 →](/2025/04/17/%E6%81%B0%E9%80%A2%E5%91%A8%E5%9B%9B%EF%BC%8C%E6%88%91%E5%BF%83%E9%87%8C%E6%83%B3%E7%9D%80%E8%82%AF%E5%BE%B7%E5%9F%BA%EF%BC%8C%E8%B7%AF%E8%BF%87%E4%BA%86%E9%BA%A6%E5%BD%93%E5%8A%B3%EF%BC%8C%E5%8D%B4%E8%BF%98%E6%98%AF%E7%82%B9%E4%BA%86%E6%8B%BC%E5%A5%BD%E9%A5%AD%E9%87%8C%E7%9A%84%E5%8D%8E%E8%8E%B1%E5%A3%AB%E3%80%82%E5%91%BC%E5%90%B8%E4%B8%80%E5%A6%82%E9%95%A3%E9%93%90%EF%BC%8C%E5%80%A6%E6%80%A0%E8%AF%B1%E5%8F%91%E8%99%9A%E6%97%A0%EF%BC%8C%E4%B8%80%E5%88%87%E7%9A%86%E6%98%AF%E8%99%9A%E5%A6%84%EF%BC%8C%E4%B8%87%E4%BA%8B%E7%9A%86%E4%B8%BA%E5%BE%92%E5%8A%B3%E3%80%82/)

∧[≡](#toc-div "文章目录")
