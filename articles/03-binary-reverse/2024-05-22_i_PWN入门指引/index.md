---
title: PWN入门指引
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2024/05/pwn
published_at: '2024-05-22'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- PWN
- OS
summary: '如果说Crypto需要强逻辑，Reverse需要沉下心，那PWN就可以简单理解为两点都需要 环境配置 Mac: - UTM - roderick师傅的Docker法 Win: Ubuntu WSL/VMware 上手，不要着急做题，先打基础：从
  CS:APP 开始 (中文翻译：深入理解计算机系统 翻译版电子书版本) 计...'
license: 版权归原作者所有
content_hash: sha256:6e630f8bc22d6f10c483374d3013ad1b6c7060c9297a86524f3f53d0530eea9c
---

> **原文标题**：PWN入门指引
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2024/05/pwn>
> **发布日期**：2024-05-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

May 22, 2024

[#PWN](/tags/PWN/)
[#OS](/tags/OS/)

2 min read

> 如果说Crypto需要强逻辑，Reverse需要沉下心，那PWN就可以简单理解为两点都需要

环境配置

> Mac:
> - [UTM](https://mac.getutm.app/)
> - [roderick师傅的Docker法](https://www.roderickchan.cn/zh-cn/2023-02-13-%E4%BD%BF%E7%94%A8docker%E8%B0%83%E8%AF%95pwn%E9%A2%98/)
> Win: Ubuntu WSL/VMware

上手，不要着急做题，先打基础：从 [CS:APP](https://csapp.cs.cmu.edu/) 开始 (中文翻译：深入理解计算机系统 [翻译版电子书版本](https://hansimov.gitbook.io/csapp/publish-info/publisher-words)) 计算机N大黑书其一

![黑书](./images/01.webp)

![年轻人，你渴望力量吗](./images/02.webp)

跟着CMU的lab做完后(尽量不要上网搜索，不要看往年lab的答案，否则实验将失去探索的意义)

根据[HelloCTF从x86的栈溢出](https://hello-ctf.com/HC_PWN/Asm_x86/)开始学习，会发现非常熟悉，因为很多手法是在CS:APP的lab中出现过的

接着，会遇到一些不太容易用objdump肉眼观测的题目，这时就需要学习一定逆向知识，建议根据roderick发布的公益课学习[IDA的入门使用](https://www.roderickchan.cn/zh-cn/2024-03-19-pwn1pwn-course-3/)，以及[gdb的增强配置](https://www.roderickchan.cn/zh-cn/2023-02-10-pwn%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA%E8%84%9A%E6%9C%AC/)

入门的逆向会认识程序的段(CS:APP会教)、恢复结构体(roderick师傅有讲)、认识常见的汇编语句、了解程序的底层运行流程，英文课看了晕可以看[南大jyy老师的课](https://jyywiki.cn/)

基础知识学的差不多了，接着就是练题，首推pwnable.kr以及pwnable.tw(我的Pwnable刷题记录在本站就能找到，以及一些分享视频在哔哩哔哩，觉得做起来没有头绪则可以看看)，深入学习还可以练习pwn.collage，这部分学习就需要天分+努力；
在往后可以关注一些会议，比如C3；或是一些对于MC服务器或是游戏机的利用，例如PPPwn，这样也能提高自己学习的乐趣
到了这个地步，已经脱离了"入门指引"的范畴，相信你对PWN的知识节点也清晰许多，也便能自己寻找下一步学习的知识点~

最后提一嘴，不要丧失信心，这些往后遇到的高级利用和巧妙思路非常容易让人怀疑自己是不是真的不行，实际上只要想对自己有进步，生活开心就很好了

[#PWN](/tags/PWN/)
[#OS](/tags/OS/)

### Similar articles:

- [PWNable.kr 肥肠适合初学者](/2023/07/pwnablekr/)
- [CSAPP](/2023/05/csapp/)
- [2023 UIUCCTF 部分题解 (内含busybox)](/2023/07/2023-uiucctf/)
- [深渊大学 OS PA](/2023/05/szu-os-pa/)
- [侧信道和嵌入式访问控制](/2023/03/side-channels/)
