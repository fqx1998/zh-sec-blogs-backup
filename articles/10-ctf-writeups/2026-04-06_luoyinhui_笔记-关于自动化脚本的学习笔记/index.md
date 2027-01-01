---
title: 【笔记】关于自动化脚本的学习笔记
author: luoyinhui
blog_name: 落殷回的博客
blog_url: https://luoyinhui.github.io/
source_url: https://luoyinhui.github.io/posts/7a1946eb
published_at: '2026-04-06'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- 学生
- 记录
- Python
- C
- ctf
summary: cmd/bat/vbs javaw 可以实现不显示 cmd/控制台窗口!!! bat文件 @echo offpython "python文件绝对路径\文件名.py" & pause 注意： 1）另存为时编码保存为ANSI，防止乱码
  2）引号必须是英文引号 某 jar 程序实现不带 cmd 界面双击打开 vbs Set...
license: 版权归原作者所有
content_hash: sha256:be7ce9096d988c08673aaf583686c2ed103b541ee1c92306e73ece1e93d40c5e
---

> **原文标题**：【笔记】关于自动化脚本的学习笔记
> **作者 / 博客**：luoyinhui（[落殷回的博客](https://luoyinhui.github.io/)）
> **原文链接**：<https://luoyinhui.github.io/posts/7a1946eb>
> **发布日期**：2026-04-06 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

cmd/bat/vbs

javaw 可以实现不显示 cmd/控制台窗口!!!

### bat文件

```
@echo off
python "python文件绝对路径\文件名.py" & pause
```

> 注意：
> 1）另存为时编码保存为ANSI，防止乱码
> 2）引号必须是英文引号

### 某 jar 程序实现不带 cmd 界面双击打开

- vbs

```
Set sh = CreateObject("WScript.Shell")
sh.Run """javaw"" -jar ""C:\path\yourapp.jar""", 0, False
```

参数解释

- `0`：隐藏窗口
- `False`：不等待，直接后台运行

指定工作目录

```
Set sh = CreateObject("WScript.Shell")
sh.CurrentDirectory = "C:\path"
sh.Run """javaw"" -jar ""C:\path\yourapp.jar""", 0, False
```

- 中文路径来个语句不闭合，换全英文又双击没反应
- 最后 cmd 解决的，vbs 实在不熟悉

```
@echo off
start "" javaw8 -javaagent:Exp-Tools-1.3.1-encrypted.jar -jar Exp-Tools-1.3.1-encrypted.jar
exit
```

### 某 exe 实现运行一次然后继续该路径 cmd 界面保持

```
@echo off
cmd /k "XXX.exe"
```

- 显示命令本身：

```
@echo on
```
