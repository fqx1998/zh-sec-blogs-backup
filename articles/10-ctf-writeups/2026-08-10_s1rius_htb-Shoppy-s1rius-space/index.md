---
title: htb-Shoppy | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2022/10/htb-Shoppy
published_at: '2026-08-10'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: htb-Shoppy
license: 版权归原作者所有
content_hash: sha256:8185e5025346e12c27177ca00a06c6270a7d13aace92f66e65e55b22c697019c
---

> **原文标题**：htb-Shoppy | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2022/10/htb-Shoppy>
> **发布日期**：2026-08-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章讲述了作者在攻克htb的Shoppy漏洞过程中的经验和步骤。首先，作者通过nmap扫描并利用Gobuster和wfuzz等工具进行子域名扫描，找到了mattermost.shoppy.htb这个登录界面。尝试使用弱口令和万能密码登录后，发现可以通过`admin'||''==='`的方式成功进入系统。在搜索框中尝试大量组合密码后，使用hashcat破解了其中一个hash，并通过SSH连接到部署账户。接着，作者发现已经有人在root权限的docker组中上传了经典linepeas，并开始寻找其他漏洞，包括CVE和密码文件的查看。最终，尽管尝试了多种方法，作者并未找到更多的漏洞可以利用，因此给这次渗透测试打了低分。

htb-Shoppy

> 共做出三道题，前两道题 wp 正在补，但现在又有点想转去做 vulntarget

## Shoppy

### 信息收集

老样子 先 nmap 扫下

有 22 和 80

![image-20221020162838813](./images/01.webp)

然后将域名加入 hosts

子域名扫描

可以使用 gobuster 或各种 fuzz 工具如 wfuzz

> 本来想用 oneforall 扫子域名，试了半天一堆错误，后来问学长，oneforall 是调用了一堆子域名解析的

扫到 mattermost.shoppy.htb 加进 hosts

打开发现是个登陆界面，先放着

跑下主站的域名 发现有个/admin

### 登录

根据黑盒测试老套路，试试弱口令，不成功，试试万能密码跑下

发现`admin'||''==='`成功进入

进入后发现搜索框，可进行大量尝试

当搜索到 admin 后出现 passwordhash

继续尝试后发现搜索`admin'||''==='`会出现两个 hash

使用 hashcat 爆破

`josh:remembermethisway`

然后进入之前扫到的那个子域名尝试登陆，成功

又是 htb 经典频道页面

翻找后发现

![image-20221020204113936](./images/02.webp)

尝试使用 ssh 连接

password:Sh0ppyBest@pp!

![image-20221020203942821](./images/03.webp)

user get√

### root

ssh 进入后 ls 发现已经有老哥把经典 linepeas 传进去了

开跑！

然后爆出一堆 cve 先放一边

还在后面看到一些 password 字段的文件去看看

![image-20221020205247703](./images/04.webp)

![image-20221020210747666](./images/05.webp)

password:Sample

调用下密码管理器

![image-20221020210823274](./images/06.webp)

再次使用 ssh 登录 deploy 账户

进入后又没啥思路了

准备走 cve 了

走前看了眼 wp

发现聊天页下面还有段话

![image-20221020211115093](./images/07.webp)

发现 docker 部署尝试 docker 提权

Shell

```shell
docker run -v /:/mnt --rm -it alpine chroot /mnt sh
```

![image-20221020211249861](./images/08.webp)

其实后来想想 linpeas 里出现了提示

![image-20221020211920140](./images/09.webp)

deplay 在 root 权限的 docker 组里，当时要是细看的话应该也能想到

后面跟着 wp 做 cve 也懒得去试了

最后给师傅们留下截图

![image-20221020212137224](./images/10.webp)

这回 cve 都没用，给个简单低评吧~

[#web](/tags/web/) [#htb-Shoppy](/tags/htb-Shoppy/) [#HackTheBox](/tags/HackTheBox/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2022/10/htb-Shoppy/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
