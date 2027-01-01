---
title: 记一次代码审计拿下CNVD证书
author: 535yx
blog_name: YX'BLOG - 分享信安知识
blog_url: https://535yx.cn/
source_url: https://535yx.cn/index.php/archives/1098
published_at: '2023-04-18'
archived_at: '2027-01-02'
category: 05-code-audit
tags: []
summary: 0x00前言 本篇文章作者YanXia，本文属i春秋原创奖励计划，未经许可禁止转载。地址https://bbs.ichunqiu.com/thread-63302-1-1.html去年的时候，想...
license: 版权归原作者所有
content_hash: sha256:de5ef098013e2ade3f4aed3e475e7a477df5bb2d2a63a0ef0184865c63b56f28
---

> **原文标题**：记一次代码审计拿下CNVD证书
> **作者 / 博客**：535yx（[YX'BLOG - 分享信安知识](https://535yx.cn/)）
> **原文链接**：<https://535yx.cn/index.php/archives/1098>
> **发布日期**：2023-04-18 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 0x00前言

**本篇文章作者YanXia，本文属i春秋原创奖励计划，未经许可禁止转载。地址<https://bbs.ichunqiu.com/thread-63302-1-1.html>**
去年的时候，想给学弟刷一点CNVD证书，遂去审计了些漏洞。今天与大家分享其中一个例子。

本文所采用的方法是黑盒+白盒审计来挖掘出漏洞。至于源码是怎么来的，方法有很多，本文不进行阐述。

# 0x01正文

首先，我先来到了一个软件升级的功能

![43340-9j3t6ux4gae.png](./images/01.webp)

正常来说，如果我们遇到了这种功能点一般会考虑到这里可能存在文件上传漏洞，所以我们来尝试上传一下

![23744-x4it2nfp75.png](./images/02.webp)

![83439-g4ojy2rid6o.png](./images/03.webp)

欧，连jpg文件这里看上去都上传失败了。如果正常我们黑盒测试的话，可能就认为这里可能是白名单的文件上传。只能上传特定的配置文件。但是没关系，我们去定位下他的源码

![18513-7hw1dr2ve82.png](./images/04.webp)

```
if(isset($_POST['mode'])) $mode=$_POST['mode'];
if($mode=="set")
{
    $type=$_POST['ck'];
    if($type == "radhttp") //http
```

这里先通过post传参mode来确定上传的模式

```
{
    set_time_limit(0); //表示页面将持续运行
    $http_os_dir = "/home/"; //设定了文件上传到的路径
    chdir($http_os_dir); // //改变当前的目录到$http_os_dir
    exec("rm -rf osVersion*");
    $upload_file = $_FILES['file_upload']['tmp_name'];
    $upload_file_name = $_FILES['file_upload']['name'];
    if(!copy($upload_file,$http_os_dir.$upload_file_name))//将$upload_file的文件复制到/home/底下
    {
        add_optlog($sess_username,"osupload",GetIp(),"$LANG_HTTPUPOS_FAILD");
        alert("$LANG_UPOS_FAILD","updateos.php");
    }
```

![82906-os0ns6xf0vo.png](./images/05.webp)

所以说根据上面的逻辑来说，这里没有对上传的文件名进行如何校验。而是直接将文件利用copy函数复制到/home底下。
那么，我们上传后我们去访问一下文件试试。

![80489-qajmah2qmo9.png](./images/06.webp)

![91117-mqk98g4xur.png](./images/07.webp)

可以发现，虽然提示的时候会提示失败，其实这里还是成功上传了的。
所以说，代码审计的好处在这里就可以体现出来了。如果我们直接黑盒的话，这个地方就挖不到了。
最后附上波学弟的cnvd

![87147-7olb5tq8ozr.png](./images/08.webp)

![43542-x7spi3d2qmc.png](./images/09.webp)

# 0x03 文末

挖CNVD证书其实还是挺容易的。先挑好一个5000w注册资金的厂商，然后想办法弄到他们产品的源码去审计就好了~~~
有机会的话，欢迎各位师傅们来我们学校~
