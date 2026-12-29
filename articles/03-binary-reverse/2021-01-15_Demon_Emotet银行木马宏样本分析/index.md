---
title: Emotet银行木马宏样本分析
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/Emotet%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%AE%8F%E6%A0%B7%E6%9C%AC%E5%88%86%E6%9E%90.html
published_at: '2021-01-15'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Windows
- 恶意样本分析
summary: Emotet银行木马首次发现是在2014年6月份，此银行木马主要通过垃圾邮件的方式进行传播感染目标用户，是一款比较著名且复杂的银行木马。 邮件附件DOC样本(重命名为2021-1-13-Emotet.doc)，如下所示： 打开文档之后，如下：
  使用oletools 套件的olevba，查看里面包含宏代码，如下： 从上面...
license: 版权归原作者所有
content_hash: sha256:cbaef1ac0b8491f5a160cafb0774df1529a1d381433ceaad81601e8f1982780d
---

> **原文标题**：Emotet银行木马宏样本分析
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/Emotet%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%AE%8F%E6%A0%B7%E6%9C%AC%E5%88%86%E6%9E%90.html>
> **发布日期**：2021-01-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![1](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-32.jpg)

### 一、简介

Emotet银行木马首次发现是在2014年6月份，此银行木马主要通过垃圾邮件的方式进行传播感染目标用户，是一款比较著名且复杂的银行木马。

![1](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-1.jpeg)

![30](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-30.png)

### 二、样本运行流程

![2](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-2.png)

### 三、分析

邮件附件DOC样本(重命名为2021-1-13-Emotet.doc)，如下所示：

![3](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-3.png)

打开文档之后，如下：

![4](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-4.png)

#### 3.1宏代码分析

使用oletools 套件的olevba，查看里面包含宏代码，如下：

![5](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-5.png)

![6](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-6.png)

#### 3.2动态调试

从上面中我们隐约可以看到调用了WMI和一堆混淆。

我们这里直接去该文档的VBA编辑器，动态的调试，看到到底发生了什么。

![8](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-8.png)

![9](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-9.png)

此处我们可以看到由**Document_open()**函数调用**Bn2p1rxokklh_9o8**

此处一共有3处函数，其中**Bn2p1rxokklh_9o8()、Ipls8rqp952u2lk1(V8_prqa_b590f6uz6z)、Cws3jiyt47ovpsrhug(Mhb7dz_hsybhf0ic7)**

现在 这里我们直接在函数**Ipls8rqp952u2lk1**中的结束处进行下断点。让我们运行下看看

![7](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-7.png)

我们这里注意**V8_prqa_b590f6uz6z** **和Ipls8rqp952u2lk1**这两个变量

![17](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-17.png)

![10](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-10.png)

在这里我们可以看到**V8_prqa_b590f6uz6z**变量为混淆的内容，而 **Ipls8rqp952u2lk1**最终的解密后的值为**winmgmts:win32_process**，这里混淆的key为最后一处函数 **Cws3jiyt47ovpsrhug(Mhb7dz_hsybhf0ic7)**,其中的 **Replace**引起了我们的注意，而**w]xm[v**就是我们的key

![18](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-18.png)

就像这样，如下图所示

![11](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-11.png)

当执行到最后，我们也可以看到完整的执行代码

![12](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-12.png)

而完整的混淆代码为如下图所示

![13](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-13.png)

使用key对其进行替换，如下图所示

![14](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-14.png)

最终得出来的代码为如下图所示。

![15](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-15.png)

下面为执行的过程。调用cmd 进行弹窗和调用powershell

![16](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-16.png)

![19](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-19.png)

#### 3.3 PowerShell 分析

我们对其powershell中的base64进行解密。得出的代码如下图所示

![20](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-20.png)

我们可以看到powershell 也是进过混淆的，其中字符串的混淆为打乱排序,经过下图的类似的处理后

![21](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-21.png)

代码整理如下图所示

![22](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-22.png)

![23](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-23.png)

大体该脚本执行的流程为

1.创建目录为下面下载的文件提供路径。

2.下载DLL文件并命名为S93E.dll

3.调用rundll32执行DLL。

#### 3.4DLL执行

在上述过程中我对其中几个url分别进行验证。只有两个网址是可以下载DLL的

![29](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-29.png)

![25](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-25.png)

两个DLL的md5是不同的，但是其功能是相同的，下图为完整的执行过程。

![24](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-24.png)

在这里调用rundll32 执行dll文件使用期函数showdialogA。对其释放和执行另一个dll文件,最后进行自我删除第一个DLL的动作

![26](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-26.png)

并对其进行注册表修改，添加启动项,为其进行后期的控制。

![27](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-27.png)

同时我们可以看到 该DLL对外进行通信

![28](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-28.png)

![31](https://demonsec666.oss-cn-qingdao.aliyuncs.com/2021-1-15-31.png)

### 四、IOC

```
文件名:"QD0948945078TQ.doc"
sha256:	27e5abb8149408da077133529e8da246c1003edc20974635d6757e05798d78c5
sha1:	3a7a405ef3df95c1cfa18284749ff885a6430a88
md5:	2b310974bb4a113881471845a109b3de

DLL文件
	md5	C:\Users\admin\Kjl48kr\Nqm9ty9\S93E.dll	0a3a2efb412b08e886f9856a5093c6e4
    md5	C:\Users\admin\Kjl48kr\Nqm9ty9\S93E.dll	617231616b57a1a09e14cf068d9c8a21

DNS requests
    www.starlingtechs.com

Connections
	ip	71.72.196.159

HTTP/HTTPS 请求
	url	https://www.starlingtechs.com/GNM/
	url	http://71.72.196.159/3xjgiyzod/r2dsukigxsy2d/4r9mzyqmmbgte85/nemcrg565qsoiqnnoa/fgpz1c4ee1mmcc/4wuwc0y5xm79x/
```

#### 参考链接：

<https://www.virustotal.com/gui/file/27e5abb8149408da077133529e8da246c1003edc20974635d6757e05798d78c5/behavior>

<https://app.any.run/tasks/beef10b6-bc74-4f38-adf4-b9a3e83082b3/>

<https://www.cynet.com/attack-techniques-hands-on/powershell-obfuscation-demystified-series-chapter-2-concatenation-and-base64-encoding/>
