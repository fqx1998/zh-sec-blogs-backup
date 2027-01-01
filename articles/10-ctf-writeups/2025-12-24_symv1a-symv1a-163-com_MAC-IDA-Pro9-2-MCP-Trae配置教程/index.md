---
title: MAC+IDA Pro9.2+MCP+Trae配置教程
author: symv1a,symv1a@163.com
blog_name: symv1a
blog_url: https://symya.github.io/
source_url: https://symya.github.io/post/mac-ida-pro9.2-mcp-traepei-zhi-jiao-cheng-1r5x1m.html
published_at: '2025-12-24'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF
- 工具
- 二进制
summary: MAC+IDA Pro9.2+MCP+Trae配置教程查询系统python安装路径，这里要保证版本大于3.11。然后找到系统级 Python 嵌入路径 12brew list | grep pythonbrew --prefix
  python@3.13 12345# 让 IDA 9.0 的 IDAPython 绑定这个...
license: 版权归原作者所有
content_hash: sha256:6c3b14ad5c8122a81fa556dbf91af22c1eb2bcf212118ee1353709acd65795e4
---

> **原文标题**：MAC+IDA Pro9.2+MCP+Trae配置教程
> **作者 / 博客**：symv1a,symv1a@163.com（[symv1a](https://symya.github.io/)）
> **原文链接**：<https://symya.github.io/post/mac-ida-pro9.2-mcp-traepei-zhi-jiao-cheng-1r5x1m.html>
> **发布日期**：2025-12-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

查询系统python安装路径，这里要保证版本大于3.11。然后找到系统级 Python 嵌入路径

```bash
brew list | grep python
brew --prefix python@3.13
```

![image](./images/01.webp)

```bash
# 让 IDA 9.0 的 IDAPython 绑定这个 Python
cd /Applications/IDA\ Professional\ 9.2.app/Contents/MacOS

./idapyswitch --force-path \
/opt/homebrew/opt/python@3.13/Frameworks/Python.framework/Versions/3.13/Python
```

接着切换到python的bin目录，安装ida mcp的依赖

```bash
cd /opt/homebrew/opt/python@3.13/bin
./pip3.13 install --upgrade --break-system-packages  git+https://github.com/mrexodia/ida-pro-mcp
```

![image](./images/02.webp)

找到ida-pro-mcp安装位置

```bash
./pip3.13 show -f ida-pro-mcp
```

![image](https://cdn.jsdelivr.net/gh/symya/MyPic@main/2025/20260106150826.png)

安装

```bash
/opt/homebrew/lib/python3.13/site-packages/../../../bin/ida-pro-mcp --install
```

获取mcp配置

```bash
ida-pro-mcp --config
```

![image](./images/03.webp)

Trae，设置-MCP-手动配置，将JSON粘贴进去

注意！！需要处理json格式后粘贴

只保留[STDIO MCP CONFIGURATION]部分的json格式的内容

‍

然后就可以使用了

先打开ida，然后edit-Plugin-MCP

![image](./images/04.webp)

然后打开TRAE- builder with mcp，即可使用

![image](./images/05.webp)

‍
