---
title: AWD/AWDP-PWN-FIX
author: kotoriseed
blog_name: kotori的菜园
blog_url: https://kotoriseed.github.io/
source_url: https://kotoriseed.github.io/post/awdp-pwn-fix
published_at: '2022-08-25'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- tricks
summary: SafeParse fix main函数的跳表没法正常识别，把这个jmp rax给改成jmp eax过后再f5就正常了。 可以看出程序主逻辑是对一些特殊符号进行解释，然后对unk_4098这个地址的数据进行一系列的变换操作。
  看到exi...
license: 版权归原作者所有
content_hash: sha256:8db4805379cf229ab02643a651e04dee4fe54174cada205186c4801335493244
---

> **原文标题**：AWD/AWDP-PWN-FIX
> **作者 / 博客**：kotoriseed（[kotori的菜园](https://kotoriseed.github.io/)）
> **原文链接**：<https://kotoriseed.github.io/post/awdp-pwn-fix>
> **发布日期**：2022-08-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# SafeParse

## fix

![1661246926024.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/7c997a636151c.png)

main函数的跳表没法正常识别，把这个`jmp rax`给改成`jmp eax`过后再f5就正常了。

![1661246997355.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/e5d85e1db270c.png)

可以看出程序主逻辑是对一些特殊符号进行解释，然后对`unk_4098`这个地址的数据进行一系列的变换操作。

看到exit(0)，以及libc是2.31，当时是盲猜了一手会去打ld上的`rtld_global`，在`_run_exit_hand`中劫持`exit hook`指针。所以就把exit给nop掉（以防万一，也把free给nop了）

![1661247261632.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/e58a19807e562.png)

（赛后问了出题人，打法是类似于今年qwb的qwarmup那题的，先丢这儿，过段时间看吧）

# oldvm

## fix

类似于上一题，这道题也需要在main函数中简单修复一下switch跳表，

![1661247437875.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/b21e911b021a5.png)

然后这个附件是一个vm，进过初步分析发现，在函数`sub_1DD0`, `sub_1E80`, `sub_1F30`中，都有对传入的参数`a1`, `a2`, `a3`范围的检测。

![1661247593083.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/20c622d87fe67.png)

![1661247624087.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/6cd4d4ce2757a.png)

![1661247653548.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/944e104951a1c.png)

可是在`sub_1F30`中，缺少了对`a2`<0这种情况的判断，会造成对`*(_DWORD *)(4LL * a2 + *(_QWORD *)(qword_5050 + 24))`地址非预期的访问。

为了方便，我这里直接将判断`a3`<0的分支改为了判断`a2`<0，只修改1byte即可。

![1661247808960.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/4146620f12715.png)

![1661247829169.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/23/d2e7c258e41d8.png)

# mvvm

## fix

一个vm解释程序

![1661316287432.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/24/2b7230c3ac82d.png)

在readn的时候感觉是存在溢出的，因为size是0x100，里面是和0x1000判断的，但是由于溢出点在堆上，且后续并没有什么好触发的堆漏洞的函数，所以就没管了（前面交过一发nop free+修复堆溢出的，exp还是通过了）

然后思路就断了，不过看到`init_io`中存在alarm函数，且时间设置的非常长。

![1661316628819.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/24/f9699d9b27bd0.png)

这里尝试着把参数改成了`0x5`，然后就fix通过了。

猜测原因是功能check用时较短，且exp通过vm的运行时间较长，所以非预期fix了。

(预期解的话是在`vm_exec`中，暂时还没有分析。这题还有一种非预期是上通防，这里给出一个较好用的通防脚本：https://github.com/TTY-flag/evilPatcher)

# fmpfs

## fix

该题实现了一个简单的文件系统，并且有一定的基本功能。

![1661316800085.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/24/8a64802773894.png)

发现在对文件加密和解密的过程中，调用了`sub_4032A5`这个函数，发现它存在逻辑漏洞

![1661317030891.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/24/c1fabf2965045.png)

当`v2`刚好等于128时，v5会是一个未被赋值的悬挂指针，然后再下一次使用`password`认证，就能劫持到该指针，造成任意内存写。

![1661317248584.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/08/24/fe6b5ce24460e.png)

直接将`v2`>128这个判断给nop掉即可fix成功。

# ezcgi

## fix

![1662096776496.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/09/02/b745ef41bd1c1.png)

一个路由器的cgi程序，由于代码量比较大，所以直接从敏感函数入手了。

在函数`sub_461E`中有两个`mmap`语句

![1662097776848.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/09/02/087b1bdb7533b.png)

其中有一个权限给到了7，可能存在问题

![1662097869538.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/09/02/cc0209dccf18c.png)

这样就能通过fix检测了。

# stream

## fix

在`do_write`函数中有一个size检测的逻辑漏洞

![1662098314921.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/09/02/498aaebce562a.png)

这里只检查了相应的指针是否存在，然后`nbytes`是否小于0x200。但是这个`nbytes`并没有和对应的stream当时open的大小进行比较，所以是存在溢出风险的。

在`do_open`中最大能申请到的stream就是0x200，

![1662098021871.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/09/02/cb34dd226f26e.png)

这里我们可以直接给他patch为固定申请0x200。这样就能避免后面可能存在的溢出风险了。

![1662098699143.png](https://le1a-1308465514.cos.ap-shanghai.myqcloud.com/2022/09/02/f3f583de7269a.png)
