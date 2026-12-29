---
title: ACTF-misc300官方writeup
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/actf-misc300%E5%AE%98%E6%96%B9writeup
published_at: '2014-04-10'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 'author: hqdvista a.k.a flanker017 0x01 数据包分析 将数据包 (链接： 密码：cbf2)下载下来，在wireshark中打开，看一下statistics和conversations，会看到一大坨http和personal-agent(5555)端口。http看过一遍，基本都是新浪新...'
license: 版权归原作者所有
content_hash: sha256:e5c6751c37fddc8d05f33c1b20b0c2ae4849009d0725d10e4e0e7fac737ed912
---

> **原文标题**：ACTF-misc300官方writeup
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/actf-misc300%E5%AE%98%E6%96%B9writeup>
> **发布日期**：2014-04-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

author: hqdvista a.k.a flanker017

### 0x01 数据包分析

将数据包 (链接：http://pan.baidu.com/s/1ntrzThB 密码：cbf2)下载下来，在wireshark中打开，看一下statistics和conversations，会看到一大坨http和personal-agent(5555)端口。http看过一遍，基本都是新浪新闻、google搜索ACTF这种，似乎没有什么有价值信息。

![image](./images/01.webp)

(X里的wireshark太难看了)
那么5555端口会是什么？大概follow stream一下，

![image](./images/02.webp)

 玩过android的人应该会意识到这是adb的协议。从数据流大小来看，普通的adb shell命令很难会产生这么多数据，那么要么是adb pull从设备中拖取了什么信息，要么是adb push了什么东西。
再往下翻：

![image](./images/03.webp)

，就会发现有意思的东西，安装流量，也就是说流量里是一个完整的安装APK的过程！

## 0x02 协议分析

adb安装APK的流程如下：

- adb push Weibo.apk，分解为如下几步：
- STAT /data/local/tmp/Weibo.apk 检查目标文件是否已存在，能否写入
- SEND weibo.apk
- WRTE….(DATA….)(DATA….)(DATA….)DONE

随后就adb shell pm install Weibo.apk
其中adb数据包本身协议可以参考adb代码中的protocol.txt，通过wireshark-adb插件辅助分析，可知adb数据包基本结构如下：
– adb头结构
– Command (4bytes)
– Arg0 (4bytes)
– Arg1 (4bytes)
– Data Length (4bytes)
– Data Checksum (4bytes)
– Magic (4bytes)
– Payload
Payload中还会承载二级协议，例如DATA等。比如现在要写入一个大文件，那么command field会填为WRTE，随后跟随DATA(4byte)Length(4byte)，然后将剩余数据tcp stream发送出去。

### 0x03 quick and dirty hack script

在了解了adb协议之后，现在需要写一个脚本来自动化提取出里面的APK。我们选用scapy。注意TCP有流重组现象。首先要通过SEND /data/local/tmp/Weibo.apk定位到传输起始位置，然后通过pm install 定位到APK传输结束位置。脚本如下：

```c
from scapy import *
from scapy.all import *
import io
import struct
import sys
b = io.BytesIO()
rawpcap = rdpcap(sys.argv[1])
rawpcap = [_ for _ in rawpcap if TCP in _ and _[TCP].dport == 5555 and _[IP].src == "10.0.2.2" and Raw in _[IP]]
rawpcap = next( rawpcap[i+1:] for i,p in enumerate(rawpcap) if Raw in p and p[Raw].load.find('/data/local/tmp') != -1 and p[Raw].load.find('SEND') != -1)
rawpcap = next( rawpcap[:i] for i,p in enumerate(rawpcap) if Raw in p and p[Raw].load.find('pm install') != -1)
print(len(rawpcap))
#b.write(''.join([p[Raw].load[24:] for p in rawpcap if Raw in p ]))
for p in rawpcap:
    if Raw in p:
        data = p[Raw].load
        if data.startswith('WRTE'):
            data = data[24:]
        b.write(data)
b.seek(0)
#print b.read()
a = open('out.apk','wb')
header = b.read(8)
while header != "":
    tag, datalen = struct.unpack('<4sI', header)
    if tag == "DATA":
        a.write(b.read(datalen))
    else:
        break
    header = b.read(8)
a.close()
```

这样就可以提取出原始apk，安装或者直接逆向就可以看到flag以toast的形式显示了出来。最后的FLAG是ACTF{ANDR01D_15_REALLLLLLLY_FUN}。

### 0x04 其他

这道题还是有一定难度的，比赛的时候做出来的人也不多，大家都纠结在http流量中了。这道题的出题灵感来源于一些应用在线沙盒检测系统，因为这些系统会提供pcap流量下载，通过模拟器启动时的-tcpdump选项，但这个流量往往把要检测的APK也给包含进去了，如上述分析。
附pdf版writeup: [misc300-official-writeup](https://blog.flanker017.me/wp-content/uploads/2014/04/misc300-official-writeup.pdf)

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/actf-misc300%e5%ae%98%e6%96%b9writeup/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/actf-misc300%e5%ae%98%e6%96%b9writeup/?share=facebook "Click to share on Facebook")
