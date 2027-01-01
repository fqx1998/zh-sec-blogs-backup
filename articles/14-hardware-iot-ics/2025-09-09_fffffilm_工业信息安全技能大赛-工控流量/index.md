---
title: 工业信息安全技能大赛-工控流量
author: fffffilm
blog_name: fffffilm's learning
blog_url: http://fffffilm.top/
source_url: http://fffffilm.top/2025/09/09/gongkon1
published_at: '2025-09-09'
archived_at: '2027-01-01'
category: 14-hardware-iot-ics
tags:
- 工控
- 博途
summary: enjoy learning
license: 版权归原作者所有
content_hash: sha256:938935838bc19211f51afc500f51a1f000eba54b4153f781b8bdbf890ed93e41
---

> **原文标题**：工业信息安全技能大赛-工控流量
> **作者 / 博客**：fffffilm（[fffffilm's learning](http://fffffilm.top/)）
> **原文链接**：<http://fffffilm.top/2025/09/09/gongkon1>
> **发布日期**：2025-09-09 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最小馋猫的一集

## 流量分析

### **2025IIS-异常的数据流量包**

按包大小排序，149大小的包里面是一个pdf

![image-20250906084229144](./images/01.webp)

thark提取一下

```cmd
tshark -r ./test.pcap -Y "frame.len == 149" -T fields -e "tcp.payload[9:]" > output.txt
```

然后处理一个就是一个pdf。但是需要密码

流量里面还有一个蓝奏云的链接：flag{[https://wwfu.lanzouo.com/i6D1D2y2vy8h/}可以拿到莫斯密码，解出来是4330518](https://wwfu.lanzouo.com/i6D1D2y2vy8h/%7D%E5%8F%AF%E4%BB%A5%E6%8B%BF%E5%88%B0%E8%8E%AB%E6%96%AF%E5%AF%86%E7%A0%81%EF%BC%8C%E8%A7%A3%E5%87%BA%E6%9D%A5%E6%98%AF4330518) IS A STRING OF USEFUL NUMBERS

使用4330518作为密码打开pdf。发现里面是一段话和一张图片，全选发现图片处也有部分内容被选中

![image-20250906084637769](./images/02.webp)

将图片移开即可看到flag

![image-20250906084710666](./images/03.webp)

### **2025IIS-工控协议隐蔽通道分析**

过滤一下，并且按时间排序，从这四个包里面可以得到一个zip

```
!(frame.len == 76)&&_ws.col.info == "ROSCTR:[Job     ] Function:[Write Var]"
```

![image-20250905154805690](./images/04.webp)

![image-20250905161534603](./images/05.webp)

然后我们看其它的write可以得到下列信息

```
$ZIP_FILE_SCATTERED_ACROSS_FOUR_PARTS

!DATA_BEGIN_AT_ASCII_VALUES_OF_'f'

ALL_DATA_FRAGMENTS_IN_M_AREA

3PASSWORD_IN_DB_AREA_ADDRESS_0x60_WITH_CAESAR_CIPHER

WARNING: READ_RESPONSES_CONTAIN_INVALID_DATA

,HINT: PASSWORD_ENCRYPTED_WITH_CAESAR_SHIFT_3

flag{n0t_th3_r34l_fl4g_k33p_looking_at_M_area}

CAES_l_3:V0F3PP34
```

直接将V0F3PP34进行左移3位无法解密，但是发现移动之后的结果和S7comm很像，但是数字不对，再将数字也左移3位得到S7C0MM01，成功解密。

![image-20250905161519748](./images/06.webp)

### 2025IIS-工业控制协议流量分析1

分析发现有一些包的长度不是53，并且在里面看到了ag{9这样明显的flag字样。

![image-20250905143017286](./images/07.webp)

根据包长度，来判断每个包藏了多少字符，55比53多2所有里面是两个，以此类推得到

> fl
> ag{9
> 471f
> d32-
> a582
> -48
> 84
> -b9
> 90-
> 10f
> 9c8
> ec
> d80
> 0}

最后得到flag{9471fd32-a582-4884-b990-10f9c8ecd800}

### 2025IIS-工业控制协议流量分析2

按长度排序，50长度的包里面是ZIP的数据，zipdata:后面的50就是压缩包的文件头，像 这样把所有字节组合就是一个zip压缩包了。58长度是没用的包

![image-20250905114615017](./images/08.webp)

用tshark提取一下

```cmd
tshark -r 工业控制协议流量分析2.pcap -Y "frame.len == 50" -T fields -e tpkt.continuation_data > output.txt
tshark -r 工业控制协议流量分析2.pcap -Y "frame.len == 50" -T fields -e tcp.segment_data > output2.txt
```

然后把两个txt里面的数据拼一下拿到一个完整压缩包

![image-20250905114914722](./images/09.webp)

密码在56长度的包里面

![image-20250905114335672](./images/10.webp)

![image-20250905114938892](./images/11.webp)

### 2025IIS-工业控制协议流量分析3

CTF-neta一把梭

![image-20250905123126252](./images/12.webp)

## 梯形图

### **2025IIS-博图分析**

使用博途16打开项目

将IN1的值修改

![image-20250905153450973](./images/13.webp)

然后开启仿真，再打开并监视块1，查找最后的输出值即可。

![image-20250905152349160](./images/14.webp)

##
