---
title: 反弹shell转为完全交互式shell
author: Potatowo
blog_name: Potatowo
blog_url: https://blog.potatowo.top/
source_url: https://blog.potatowo.top/2025/03/28/%E5%8F%8D%E5%BC%B9shell%E8%BD%AC%E4%B8%BA%E5%AE%8C%E5%85%A8%E4%BA%A4%E4%BA%92%E5%BC%8Fshell
published_at: '2025-03-28'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags:
- 踩坑
- WEB
summary: 解决反弹shell一些令人难受的操作
license: 版权归原作者所有
content_hash: sha256:499c8f6b3eacc371b24f76ca75c0196bd7662142e0b7a0b851fda98255641a44
---

> **原文标题**：反弹shell转为完全交互式shell
> **作者 / 博客**：Potatowo（[Potatowo](https://blog.potatowo.top/)）
> **原文链接**：<https://blog.potatowo.top/2025/03/28/%E5%8F%8D%E5%BC%B9shell%E8%BD%AC%E4%B8%BA%E5%AE%8C%E5%85%A8%E4%BA%A4%E4%BA%92%E5%BC%8Fshell>
> **发布日期**：2025-03-28 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

总结

```routeros
echo $TERM

stty -a

python3 -c 'import pty; pty.spawn("/bin/bash")'

ctrl + z挂起

stty raw -echo

fg

reset

export SHELL=bash && export TERM=xterm && stty rows 57 columns 248
```

在渗透测试亦或者是ctf竞赛的过程中，时常遇到反弹shell后，一些反直觉情况

比如按↑来回溯上一个命令，终端会显示`^[[A`，删除会变成`^H`，即使功能还是正常的，但是这样看起来也是十分难受，并且使用vi/vim时也会出现奇奇怪怪的warning，即使凭借肌肉记忆来说还是能正常修改。最令人难以忍受的是按下ctrl+c直接就退出交互了

![](./images/01.webp)

![](./images/02.png)

其根本原因在于创建的反向shell没有分配伪终端PTY，导致某些终端特性无法正常工作

**接收端**执行`echo $TERM`以及`stty -a`收集当前终端的信息

![](./images/03.webp)

![](./images/04.webp)

回到我们的反向shell

![](./images/05.png)

目标靶机存在python环境

![](./images/06.png)

使用python逃逸pty

```ada
python3 -c 'import pty; pty.spawn("/bin/bash")'
```

按下ctrl+z挂起

![](./images/07.png)

随后输入`stty raw -echo`令终端进入原始模式，-echo意味着回显关闭，之后的任何输入都不会出现在控制台上，是为了防止前文提到的一些特殊操作导致特殊字符在终端的显示

随后输入`fg`将挂起的进程调回

输入`reset`刷新终端

按照最开始收集的攻击机tty信息，设置

```routeros
export SHELL=bash && export TERM=xterm && stty rows 57 columns 248
```
