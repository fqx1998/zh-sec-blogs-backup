---
title: Shellsploit注入器
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/Shellsploit.html
published_at: '2017-08-24'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Metasploit
summary: Shellsploit让您为各种操作系统生成自定义的shellcode，后门，注入器。让我们通过编码器对每个字节进行混淆。 github:<https://github.com/vasco2016/shellsploit-framework>
  1.使用shellsploit,可以看到 运行界面，其实使用方法和msf类似...
license: 版权归原作者所有
content_hash: sha256:ce44c7864e44eedad3bb11eb62be347bfee4f5a208e57f40353e366310c942e5
---

> **原文标题**：Shellsploit注入器
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/Shellsploit.html>
> **发布日期**：2017-08-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/CCBB884B3A332CE78495754A559F9580.png)

## 视频演示：

Shellsploit让您为各种操作系统生成自定义的shellcode，后门，注入器。让我们通过编码器对每个字节进行混淆。
github:<https://github.com/vasco2016/shellsploit-framework>

```
Dependences
root$ sudo pip install capstone
root$ sudo pip install readline(Not necessary for windows coz preinstalled in shellsploit)
root$ sudo pip install pefile
root$ sudo pip install colorama
root$ sudo pip install pylzma
安装
Pip在两个windows / nix机器上都没有问题。现在你可以安装：
root$ python setup.py --s/ --setup install
root$ chmod +x shellsploit (if you are using windows just pass this step)
root$ ./shellsploit
```

&nbsp;
1.使用shellsploit,可以看到 运行界面，其实使用方法和msf类似，差不多！

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503574995795.jpg)

&nbsp;
2.比如我在这里查看injectors注入模块

```
ssf> show injectors
```

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503578720910.jpg)

&nbsp;
3.使用injectors模块其中一个

```
ssf>use injectors/Windows/BFD/Patching
```

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503578920061.jpg)

&nbsp;
4.查看下他里面有什么选项—(其实和msf设置方法差不多)

```
ssf:injectors/Windows/BFD/Patching > show options
```

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503579069699.jpg)

&nbsp;
5.剩下的设置file 、host、port 这些选择，进行一些设置，其中的file选择 我已经将模板放到了目录当中。
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503579401918.jpg)

&nbsp;
6.进行Payload注入,注入后的模板放入到了 —-File /root/shellsploit-framework/704125575/ludashi.exe

```
ssf:injectors/Windows/BFD/Patching > inject
```

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503579556643.jpg)

&nbsp;
7.使用NC进行监听
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503579734464.jpg)

&nbsp;
8.打开payload 得到会话。
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503579888685.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503579977420.jpg)

&nbsp;
这里可能有些小小的BUG 。但是依然不影响可以得到会话。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1503579900646.jpg)

&nbsp;
