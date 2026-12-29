---
title: Frida学习-Frida通信原理
author: 两只羊
blog_name: twogoatの小站
blog_url: https://twogoat.github.io/
source_url: https://twogoat.github.io/2026/05/04/Frida%E5%AD%A6%E4%B9%A0-Frida%E9%80%9A%E4%BF%A1%E5%8E%9F%E7%90%86
published_at: '2026-05-04'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- Hexo Theme Redefine
- Reverse
- 研究
summary: 从tcpdump开始 我们在研究Frida检测与绕过的时候，一直绕不开的几个点 扫描Frida server的默认端口27042 读/proc/self/task/检测特征线程，比如 1232026-03-04 13:03:09.451
  11077-11077 FridaDetect twogoat.checker2
license: 版权归原作者所有
content_hash: sha256:9082e7c1c593a893c13f20519752fffea5d6355bc38569ca5518880a3057c93e
---

> **原文标题**：Frida学习-Frida通信原理
> **作者 / 博客**：两只羊（[twogoatの小站](https://twogoat.github.io/)）
> **原文链接**：<https://twogoat.github.io/2026/05/04/Frida%E5%AD%A6%E4%B9%A0-Frida%E9%80%9A%E4%BF%A1%E5%8E%9F%E7%90%86>
> **发布日期**：2026-05-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

从tcpdump开始

我们在研究Frida检测与绕过的时候，一直绕不开的几个点

扫描Frida server的默认端口27042

读/proc/self/task/检测特征线程，比如

```iseeu
2026-03-04 13:03:09.451 11077-11077 FridaDetect             twogoat.checker2                     E  Thread Detection: gmain
2026-03-04 13:03:09.451 11077-11077 FridaDetect             twogoat.checker2                     E  Thread Detection: gdbus
2026-03-04 13:03:09.451 11077-11077 FridaDetect             twogoat.checker2                     E  Thread Detection: pool-frida
```

读/proc/self/maps，检查是否存在frida-agent.so

这些特征检测的绕过方法非常多且简单，无非就是服务开在另外的端口，把比较结果改了

那么是否有认真思考过，这个27042的端口到底是谁在用，frida-agent.so到底是怎么和server通信的，sever又是如何与主机的rpc通信的

直接尝试使用tcpdump抓一下包

```iseeu
tcpdump -i lo -s 0 -w frida_all.pcap tcp
```

在tcp流中，可以看到显示建立了一个Websocket通信，猜测是rpc与server之间的建立连接

![image-20260504160233786](./images/01.webp)

然后就是一个超长的tcp通信记录，可以看到其中出现了/frida/repl-1.js

![image-20260504160343610](./images/02.webp)

而/frida/repl-2.js中，就是我们注入脚本的内容

![image-20260504160434283](./images/03.webp)

而在后面的内容中，就是我们平常所说的“Hook”的内容，返回了从内存中读取的结果，js脚本的输出等等

而这里就是server和agent之间的通信，使用了D-Bus协议

![image-20260504160546563](./images/04.webp)
