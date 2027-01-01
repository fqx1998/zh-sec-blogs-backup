---
title: Visual Studio Code 配置
author: FluoriteFire
blog_name: FluoriteFire
blog_url: https://fluoritefire.github.io/
source_url: https://fluoritefire.github.io/2022/01/30/vscode%E7%9A%84%E9%85%8D%E7%BD%AE
published_at: '2022-01-29'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 环境配置
summary: Visual Studio Code 关于编译运行C/C++的调试配置 编译器安装要先安装好你要用的编译器，比如TDM-GCC，MinGW，Clang，MSVC 最关键的一步就是设置好PATH 打开控制面板->系统与安全->系统->(左边)高级系统设置->环境变量->选择Path编辑->添加你安装编译器源目录的bin文...
license: 版权归原作者所有
content_hash: sha256:2166801bf64f20139a7a5741cf1b3a5ab948007a018d8ed0b81b7d71c456c5a9
---

> **原文标题**：Visual Studio Code 配置
> **作者 / 博客**：FluoriteFire（[FluoriteFire](https://fluoritefire.github.io/)）
> **原文链接**：<https://fluoritefire.github.io/2022/01/30/vscode%E7%9A%84%E9%85%8D%E7%BD%AE>
> **发布日期**：2022-01-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Visual Studio Code

- 关于编译运行C/C++的调试配置

---

## 编译器安装

要先安装好你要用的编译器，比如TDM-GCC，MinGW，Clang，MSVC

最关键的一步就是设置好*PATH*

打开控制面板->系统与安全->系统->(左边)高级系统设置->环境变量->选择Path编辑->添加你安装编译器源目录的bin文件夹

当按下win+R，运行cmd，输出`gcc -v`或`g++ -v`回车之后出现一堆东西就是设置Path成功了

---

## C/C++调试配置

打开VScode，选择菜单栏 文件->打开文件夹，选择一个你认为合适的文件夹

然后是 查看->命令面板->输入关键词”C/C++ edit”->选择”C/C++: Edit Configurations (UI)”, 确定编译器路径正确、IntelliSence模式正确

之后随便创建一个C/CPP，随便写个代码

然后选择菜单栏 运行->添加配置->按需选择(MSVC选Windows，其他应该选GDB/LLDB)

然后选择默认的 “***.exe-生成和调试活动文件”

这样就完事了，可以使用VScode的调试功能了

---

## json文件的备注

“program” 是编译后生成的exe保存的路径

“miDebuggerPath” 是编译器的路径

变量名查看
[CSDN社区](https://blog.csdn.net/bailsong/article/details/77527773) 或者 [啃生肉？](https://stackoverflow.com/questions/38703278/vscode-environment-variables-besides-workspaceroot)

---

发现了许多问题，等之后有空了再补充
