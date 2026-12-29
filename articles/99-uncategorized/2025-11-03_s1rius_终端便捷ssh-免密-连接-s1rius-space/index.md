---
title: 终端便捷ssh（免密）连接 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2023/07/%E5%85%8D%E5%AF%86ssh%E7%99%BB%E5%BD%95
published_at: '2025-11-03'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: 终端便捷ssh（免密）连接
license: 版权归原作者所有
content_hash: sha256:fd663643ec5d6fd50ac505d3255d30b26e65883c4a81c26bfba3bfde619a4672
---

> **原文标题**：终端便捷ssh（免密）连接 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2023/07/%E5%85%8D%E5%AF%86ssh%E7%99%BB%E5%BD%95>
> **发布日期**：2025-11-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了如何通过终端实现便捷的SSH连接及免密登录方法。首先讲解了普通SSH连接的复杂操作，随后详细说明了如何在终端设置快捷SSH配置文件来简化连接流程。重点阐述了免密登录的实现步骤：在物理机生成密钥对，将公钥复制到虚拟机，并配置SSH服务。文章还针对常见问题提供了解决方案，包括确认公钥是否正确传输、处理连接超时问题以及虚拟机IP固定方法。最后提到若遇到.ssh目录缺失的情况，需先运行ssh-keygen命令生成密钥。

终端便捷ssh（免密）连接

## 普通 ssh 方法

物理机 ssh 连接虚拟机

没基础的可以这样连：复杂

![\[外链图片转存失败,源站可能有防盗链机制,建议将图片保存失败,源站可能有防盗下来851229742)(C:\Users\CNsirius\AppData\Roaming\Typora\typora-user-images\image-20220610164418979.png)\]](https://img-blog.csdnimg.cn/322b3e519c8b4a128c24bed4da2c492b.png)

![在这里插入图片描述](./images/01.webp)

## 终端快捷 ssh

复制`'s`前面的
打开终端设置

![在这里插入图片描述](./images/02.webp)

左侧添加新配置文件->添加新控制文件

然后填写第二行即命令行

Shell

```shell
ssh 虚拟机登录用户名@虚拟机IP
```

其实就是 ssh 上面复制的

保存

![](./images/03.webp)

即可在物理机终端快速打开

![在这里插入图片描述](./images/04.webp)

## 免密 ssh 登录

在物理机运行：

Shell

```shell
ssh-keygen
```

后面第一个路径回车

后面密码直接回车（即可实现免密码登录）

![请添加图片描述](./images/05.webp)

Shell

```shell
Your identification has been saved in C:\Users\      /.ssh/id_rsa.
Your public key has been saved in C:\Users\            /.ssh/id_rsa.pub.
The key fingerprint is:
SHA256:ln6ZkrhHWH*********tRbGBeooF4g       \    @
The key's randomart image is:
+---[RSA 3072]----+
|      .o.*.+     |
|..   o..+ * .    |
|***********.     |
|   *.o.o+.o      |
|. = +.o*S  .     |
| *********       |
+----[SHA256]-----+
```

找到第一行的那个目录，把 id_rsa.pub 文件复制到虚拟机

执行

Shell

```shell
cat id_rsa.pub >> ~/.ssh/authorized_keys
chmod 770 ~/.ssh/authorized_keys
```

> 报未找到.ssh 的话
>
> 要先运行`ssh-keygen`和在物理机设置一样

然后终端打开虚拟机就不用输密码了

## 报错情况

### 仍需密码：

传到虚拟机的 keygen 一定要是公钥 pub

### 连接超时

过一段时间之后 连不上
是 ip 未固定
需将虚拟机 ip 固定
桥接和 net 模式固定 IP 方式会抽空发
到时候在这打个传送

Shell

```shell
cat id_rsa.pub >> ~/.ssh/authorized_keys
chmod 700 ~/.ssh/authorized_keys
```

> 报未找到.ssh 的话
>
> 要先运行`ssh-keygen`和在物理机设置一样

然后终端打开虚拟机就不用输密码了

[#web](/tags/web/) [#ssh](/tags/ssh/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2023/07/%E5%85%8D%E5%AF%86ssh%E7%99%BB%E5%BD%95/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
