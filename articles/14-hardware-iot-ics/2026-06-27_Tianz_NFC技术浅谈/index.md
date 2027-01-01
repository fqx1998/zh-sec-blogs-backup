---
title: NFC技术浅谈
author: Tianz
blog_name: Tianz's Blog
blog_url: https://gendo.dpdns.org/
source_url: https://gendo.dpdns.org/NFC%E6%8A%80%E6%9C%AF%E6%B5%85%E8%B0%88
published_at: '2026-06-27'
archived_at: '2027-01-01'
category: 14-hardware-iot-ics
tags: []
summary: 'NFC 是什么NFC(Near-field communication),是RFID(Radio-frequency identification)的演进分支,RFID是LF(如ID card,Frequency: 125
  kHz),HF,UHF等不同工作频段的射频识别技术总称.而NFC属于高频RFID的一个子集,为工...'
license: 版权归原作者所有
content_hash: sha256:8dee757078610162f34811e5a5cf042699e16bb8967eb0ad2dbd40ec0fddcc28
---

> **原文标题**：NFC技术浅谈
> **作者 / 博客**：Tianz（[Tianz's Blog](https://gendo.dpdns.org/)）
> **原文链接**：<https://gendo.dpdns.org/NFC%E6%8A%80%E6%9C%AF%E6%B5%85%E8%B0%88>
> **发布日期**：2026-06-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# NFC 是什么

NFC(Near-field communication),是RFID(Radio-frequency identification)的演进分支,RFID是LF(如ID card,Frequency: 125 kHz),HF,UHF等不同工作频段的射频识别技术总称.
而NFC属于高频RFID的一个子集,为工作频率13.56Mhz的近场通讯协议.

# NFC 的底层协议

常见的NFC底层协议有3大类

1. ISO/IEC 14443,对应NFC-A,NFC-B
2. JIS 6319-4,对应NFC-F,即Felica
3. ISO/IEC 15693,对应NFC-V
   当然在此基础上向下兼容ISO 14443 Type A和JIS X 6319-4的ISO/IEC 18092(NFCIP-1)也出现(不包含NFC-B),用于诸如手机模拟卡的用途,而新的ISO/IEC 21481 (NFCIP-2)同时包括了以上三大类的NFC底层协议.
   基于3大类有ThinFilm,Topaz,LTO-CM,LEGIC,TEXKOM,Fuji/Xerox,iCLASS/PicoPass等各个厂家的分支

# ISO/IEC 14443

## 基础射频层(ISO 14443-3)

包括了NFC-A 与 NFC-B两种底层协议
NFC-A(ISO 14443-3 Type A):100%的ASK调制,基于曼彻斯特编码
当读卡器靠近一张 Type A 卡片时,NFC-A 负责唤醒卡片(REQA),并在一堆卡片中选中目标卡片(Anticollision).
NFC-B(ISO 14443-3 Type B):10%的ASK调制,基于NRZ编码
负责 Type B 体系下的唤醒(REQB)和防冲突(ATTRIB 命令).

## 传输协议层 IsoDep (ISO 14443-4)

ISO 14443 标准的第 4 部分(ISO 14443-4)定义了一套高级的数据交换协议(Data Exchange Protocol,简称 DEP),在底层的 NFC-A 或 NFC-B 建立好连接后,IsoDep 接管通信,IsoDep 协议最主要的作用就是作为通道,用来传输 APDU (Application Protocol Data Unit) 指令.

## 例子

### NTAG

我们拿市售的NXP的NTAG 213举例:
用PM3来detect

```
[usb] pm3 --> hf search
[/] Searching for ISO14443-A tag...
[=] ---------- ISO14443-A Information ----------
[+]  UID: 04 8B 9F A2 F8 11 90   ( double )
[+] ATQA: 00 44
[+]  SAK: 00 [2]
[+]       NXP Semiconductors Germany
[+] Possible types:
[+]    NTAG 2xx
[=]
[=] Proprietary non iso14443-4 card found
[=] RATS not supported

[?] Hint: Try `hf mfu info`

[+] Valid ISO 14443-A tag found
```

读卡器启动(Initiation):在开启射频场后,读卡器至少等待 5 毫秒,然后发送 REQA 命令(十六进制表示为 0x26),唤醒范围内所有 A 型卡/标签.
标签响应(ATQA):标签通过发送 ATQA (请求应答)来响应 REQA.这个 2 字节的响应为读取器提供关键信息,包括标签的 [UID 大小] 和防碰撞属性.
防冲突循环(Anticollision Loop):当读写器(PCD)在磁场中存在多张卡片(PICC)时,通过二叉树搜索逐位识别并锁定其中单张卡片 UID,利用副载波曼彻斯特编码(Manchester Coding),强制指定第一个发生冲突的比特位为0,要求符号条件的所有卡片继续往下报 UID,直到给出一张完整的 UID,由于卡片 UID 长度不同(4, 7, 10 字节),防冲突分为三个级联级别(Cascade Level),每一级只处理 4 字节 的 UID 部分.拿到 4 字节 UID 后读写器立刻发送 SELECT 命令来选择这张卡.
SELECT 与 SAK:发送 SELECT 帧:

```
[0x93] [0x70] [UID0] [UID1] [UID2] [UID3] [BCC]
```

(NVB 固定为 0x70,代表 7 个完整字节).
卡片返回 SAK (1 字节): 如果 SAK & 0x04 == 0x04(第三位为1): 说明这是张双长度/三长度卡(如 7 字节的 NTAG),当前拿到的 UID0 其实是级联标记 0x88.读写器必须步进到 Cascade Level 2 (0x95),重复运行上述防冲突循环.如果 SAK & 0x04 == 0x00: 说明 UID 彻底接收完毕,卡片正式进入 ACTIVE 状态,可以开始传输数据或调用三层协议.
常见 ATQA 与 SAK 组合对照表

| 卡片类型 (Card Type) | UID 长度 | ATQA (Hex) | SAK (Hex) | 常见应用场景 |
| --- | --- | --- | --- | --- |
| MIFARE Classic 1K (M1卡) | 4 字节 | 00 04 | 08 | 传统门禁卡、老式校园卡、水卡 |
| MIFARE Classic 4K | 4 字节 | 00 02 | 18 | 大容量门禁卡、储值卡 |
| MIFARE Ultralight (M0卡) / NTAG21x | 7 字节 | 00 44 | 00 | 抛弃型地铁票、NFC 自动化贴纸、Amiibo |
| MIFARE DESFire / EV1 / EV2 | 7 字节 | 03 44 | 20 | 高安全性 CPU 卡、现代公交卡、银行级应用 |
| MIFARE Plus (2K/4K) | 4 / 7 字节 | 00 04 或 00 44 | 10, 11, 20 | M1 卡的 AES 升级平替版 |
| 标准 CPU 卡 (ISO/IEC 14443-4) | 4 / 7 字节 | 视 UID 长度而定 | 20, 28 等 | 银联闪付卡、电子护照、身份证件 |

使用hf mfu命令读取MIFARE Ultralight / NTAG的信息

```
[usb] pm3 --> hf mfu info

[=] --- Tag Information --------------------------
[+]       TYPE: NTAG 213 144bytes (NT2H1311G0DU)
[+]        UID: 04 8B 9F A2 F8 11 90
[+]     UID[0]: 04, NXP Semiconductors Germany
[+]       BCC0: 98 ( ok )
[+]       BCC1: DB ( ok )
[+]   Internal: 48 ( default )
[+]       Lock: 00 00  - 0000000000000000
[+]        OTP: E1 10 12 00  - 11100001000100000001001000000000

[=] --- NDEF Message
[+] Capability Container: E1101200
[+]   E1: NDEF Magic Number
[+]   10: version 0.1 supported by tag
[+]        : Read access granted without any security / Write access granted without any security
[+]   12: Physical Memory Size: 144 bytes
[+]   12: NDEF Memory Size: 144 bytes
[+]   00: Additional feature information
[+]   00000000
[+]   000 .... - RFU
[+]   ...0 ... - Don't support special frame
[+]   ....0 .. - Don't support lock block
[+]   .....00  - RFU
[+]   .......0 - IC don't support multiple block reads

[=] --- Tag Silicon Information
[=]        Wafer Counter: 19021588 ( 0x1223F14 )
[=]    Wafer Coordinates: x 139, y 159 (0x8B, 0x9F)
[=]            Test Site: 2

[=] --- Tag Counter
[=]        [02]: 00 00 00

[=] --- Tag Signature
[=]  IC signature public key name: NXP NTAG21x
[=] IC signature public key value: 04494E1A386D3D3CFE3DC10E5DE68A49
[=]                              : 9B1C202DB5B132393E89ED19FE5BE8BC
[=]                              : 61
[=]     Elliptic curve parameters: secp128r1
[=]              TAG IC Signature: 8C83864E0EE587DEA56D585637761FC0
[=]                              : C1014D9325C461758B4E18A422395B63
[+]        Signature verification: successful

[=] --- Tag Version
[=]        Raw bytes: 0004040201000F03
[=]        Vendor ID: 04, NXP Semiconductors Germany
[=]     Product type: NTAG
[=]  Product subtype: 02, 50pF
[=]    Major version: 01
[=]    Minor version: 00
[=]             Size: 0F, (256 - 128 bytes)
[=]    Protocol type: 03, ISO14443-3 Compliant

[=] --- Tag Configuration
[=]   cfg0 [41/0x29]: 040000FF
[=]                     - strong modulation mode enabled
[=]                     - pages don't need authentication
[=]   cfg1 [42/0x2A]: 00050000
[=]                     - Unlimited password attempts
[=]                     - NFC counter disabled
[=]                     - NFC counter not protected
[=]                     - user configuration writeable
[=]                     - write access is protected with password
[=]                     - 05, Virtual Card Type Identifier is default
[=]   PWD  [43/0x2B]: 00000000 ( cannot be read )
[=]   PACK [44/0x2C]: 0000     ( cannot be read )
[=]   RFU  [44/0x2C]:     0000 ( cannot be read )

[+] --- Known EV1/NTAG passwords
[+] Password... FFFFFFFF  pack... 0000
[=]
[=] --- Fingerprint
[=] n/a
```

是NTAG 213 144bytes

dump一下

```
[usb] pm3 --> hf mfu dump
[+] TYPE: NTAG 213 144bytes (NT2H1311G0DU)
[+] Reading tag memory...

[=] MFU dump file information
[=] -------------------------------------------------------------
[=] Version..... 00 04 04 02 01 00 0F 03
[=] TBD 0....... 00 00
[=] TBD 1....... 00
[=] Signature... 8C 83 86 4E 0E E5 87 DE A5 6D 58 56 37 76 1F C0
[=]              C1 01 4D 93 25 C4 61 75 8B 4E 18 A4 22 39 5B 63
[=] Counter 0... 00 00 00
[=] Tearing 0... 00
[=] Counter 1... 00 00 00
[=] Tearing 1... 00
[=] Counter 2... 00 00 00
[=] Tearing 2... BD
[=] Max data page... 44 ( 180 bytes )
[=] Header size..... 56 bytes

[=] -------------------------------------------------------------
[=] block#   | data        |lck| ascii
[=] ---------+-------------+---+------
[=]   0/0x00 | 04 8B 9F 98 |   | ....
[=]   1/0x01 | A2 F8 11 90 |   | ....
[=]   2/0x02 | DB 48 00 00 |   | .H..
[=]   3/0x03 | E1 10 12 00 | 0 | ....
[=]   4/0x04 | 01 03 A0 0C | 0 | ....
[=]   5/0x05 | 34 03 52 DA | 0 | 4.R.
[=]   6/0x06 | 17 36 01 61 | 0 | .6.a
[=]   7/0x07 | 70 70 6C 69 | 0 | ppli
[=]   8/0x08 | 63 61 74 69 | 0 | cati
[=]   9/0x09 | 6F 6E 2F 76 | 0 | on/v
[=]  10/0x0A | 6E 64 2E 77 | 0 | nd.w
[=]  11/0x0B | 66 61 2E 77 | 0 | fa.w
[=]  12/0x0C | 73 63 31 10 | 0 | sc1.
[=]  13/0x0D | 0E 00 32 10 | 0 | ..2.
[=]  14/0x0E | 26 00 01 01 | 0 | &...
[=]  15/0x0F | 10 45 00 06 | 0 | .E..
[=]  16/0x10 | 36 30 33 5F | ? | 603_
[=]  17/0x11 | 35 47 10 03 | ? | 5G..
[=]  18/0x12 | 00 02 00 22 | ? | ..."
[=]  19/0x13 | 10 0F 00 02 | ? | ....
[=]  20/0x14 | 00 08 10 27 | ? | ...'
[=]  21/0x15 | 00 09 61 72 | ? | ..ar
[=]  22/0x16 | 6B 6E 69 67 | ? | knig
[=]  23/0x17 | 68 74 73 10 | ? | hts.
[=]  24/0x18 | 20 00 06 FF | ? |  ...
[=]  25/0x19 | FF FF FF FF | ? | ....
[=]  26/0x1A | FF FE 00 00 | ? | ....
[=]  27/0x1B | FF FF FF FF | ? | ....
[=]  28/0x1C | FE 00 00 00 | ? | ....
[=]  29/0x1D | 02 00 01 10 | ? | ....
[=]  30/0x1E | 00 00 00 00 | ? | ....
[=]  31/0x1F | 00 00 00 00 | ? | ....
[=]  32/0x20 | 00 00 00 00 | ? | ....
[=]  33/0x21 | 00 00 00 00 | ? | ....
[=]  34/0x22 | 00 00 00 00 | ? | ....
[=]  35/0x23 | 00 00 00 00 | ? | ....
[=]  36/0x24 | 00 00 00 00 | ? | ....
[=]  37/0x25 | 00 00 00 00 | ? | ....
[=]  38/0x26 | 00 00 00 00 | ? | ....
[=]  39/0x27 | 00 00 00 00 | ? | ....
[=]  40/0x28 | 00 00 00 BD | ? | ....
[=]  41/0x29 | 04 00 00 FF | ? | ....
[=]  42/0x2A | 00 05 00 00 | ? | ....
[=]  43/0x2B | 00 00 00 00 | ? | ....
[=]  44/0x2C | 00 00 00 00 | ? | ....
[=] ---------------------------------
[?] Hint: Try `hf mfu ndefread`
```

共180字节,45个pages

| 功能区域 | 占用页面 (Page) | 字节大小 | 读写属性 |
| --- | --- | --- | --- |
| UID / 出厂生产信息 | 0, 1, 2 | 12 字节 | 出厂写死,永久只读 |
| CC 能力容器区 | 3 | 4 字节 | 一次性编程 (OTP) |
| 用户自由数据区 | 4 至 39 | 144 字节 | 随意读写,可反复擦写 |
| 系统锁定与密码配置 | 40 至 44 | 20 字节 | 控制卡片加密、计数等高级功能 |

但是如果用NFC Tools PRO读取,可用字节是137,是因为格式化为 NDEF 协议所需的头部固定开销是7字节.

根据标准 NDEF(NFC Data Exchange Format)封装协议,在 144 字节的空白区域里写任何东西,都必须加上结构标记(TLV 格式):

1. NDEF 消息起始标记 (T / Type): 固定占用 1 字节(值通常为 0x03),告诉读卡器接下来是标准 NDEF 数据.
2. 数据长度声明 (L / Length): 固定占用 1 字节,记录你写的数据到底有多少个字节.
3. 记录头控制字 (Header): 固定占用 1 字节,声明这条数据的类型.
4. 类型长度声明 (Type Length): 固定占用 1 字节,例如写 0x01 表示类型只占 1 字节.
5. 实际数据长度 (Payload Length): 固定占用 1 字节,实际写入数据的长度.
6. 数据类型声明 (Type): 标识数据类型(如 U 代表 URL,T 代表文本).
7. 有效载荷 (Payload): 自定义空间
8. 结束标记 (E / Terminator): 固定占用 1 字节(值通常为 0xFE),代表数据到此结束.

Lock Control TLV (动态锁控制):01 03 A0 0C (Page 4) + 34 (Page 5):

| 字节 (Hex) | 字段 | 含义 |
| --- | --- | --- |
| 01 | TLV Tag | 标识这是一个 Lock Control TLV(锁控制信息). |
| 03 | Length | 表示该控制信息后面跟着 3 个字节 的数据. |
| A0 | Value 1 | 锁区配置数据: 定义了动态锁字节在内存中的位置. |
| 0C | Value 2 | 锁区配置数据: 定义了锁定位覆盖的页数. |
| 34 | Value 3 | 锁区配置数据: 定义了每个锁定位控制的字节数. |

在第五页:03 52 DA,03 TLV Tag,52对应82字节
NDEF Header:0xDA 转换为二进制是 1101 1010
Bit 7 (MB) = 1: Message Begin 这是消息的第一个记录.
Bit 6 (ME) = 1: Message End 这也是消息的最后一个记录. (说明这段 NDEF 只有一个 Record)
Bit 5 (CF) = 0: 没有分块传输.
Bit 4 (SR) = 1: Short Record(短记录).说明数据的 Payload Length 字段只占用 1 个字节(总长 82 字节,没超过 255).
Bit 3 (IL) = 1: ID Length Present.写入 NDEF 时,强行包含了一个自定义的 ID 字段.
Bit 2-0 (TNF) = 010 (0x02): MIME Media-type.这说明存入的不是普通的网址 (URI) 或纯文本 (Text),而是一个自定义的 MIME 类型文件或数据结构(比如 application/json 或某种特定 App 的交互协议).
page 6: 17 36 01 61
|字节 (Hex)|字段|十进制/ASCII|核心含义|
|17|Type Length|23|紧跟在后面的 MIME 类型名称长达 23 个字节.|
|36|Payload Length|54|传输的实际核心数据(有效载荷)长达 54 个字节.|
|01|ID Length|1|自定义 ID 的长度为 1 个字节.|
|61|Type 的第一个字符|’a’|0x61 是小写字母 ‘a’ 的 ASCII 码.|

NDEF Header: 1 字节 (DA)
Type Length: 1 字节 (17)
Payload Length: 1 字节 (36)
ID Length: 1 字节 (01)
Type 字符串: 23 字节
ID 字符串: 1 字节
Payload 数据: 54 字节
总和：1 + 1 + 1 + 1 + 23 + 1 + 54 = 82 字节
MIME 类型长度刚好是 23 个字节,并且以字母 ‘a’ 开头,是`application/vnd.wfa.wsc`代表该 NFC 标签被写入了 Wi-Fi 简单配置.

用`hf mfu ndefread`读取TAG内容

```
[usb] pm3 --> hf mfu ndefread

[=] --- NDEF Message
[+] Capability Container: E1101200
[+]   E1: NDEF Magic Number
[+]   10: version 0.1 supported by tag
[+]        : Read access granted without any security / Write access granted without any security
[+]   12: Physical Memory Size: 144 bytes
[+]   12: NDEF Memory Size: 144 bytes
[+]   00: Additional feature information
[+]   00000000
[+]   000 .... - RFU
[+]   ...0 ... - Don't support special frame
[+]   ....0 .. - Don't support lock block
[+]   .....00  - RFU
[+]   .......0 - IC don't support multiple block reads
[=] Tag reported size vs NDEF reported size mismatch. Using smallest value

[=] --- NDEF parsing ----------------

[+] --- NDEF Lock Control ---
[+]  Pages addr (number of pages).... 10
[+]  Byte offset (number of bytes)... 0
[+]  Lock Area size in bits.......... 12 ( 1 bytes )
[+]         Number of bytes / page... 4
[+]  Bytes Locked Per LockBit
[+]   number of bytes that each dynamic lock bit locks... 3

[+] --- NDEF Message ---
[+] Found NDEF message ( 82 bytes )

[+] Record 1
[=] -----------------------------------------------------
[=]
[=] MIME Media Record
[=] NDEF Wifi Simple Config Record
[=] Type............ application/vnd.wfa.wsc
[=] Credential...... 00 32
[=] Network Index... 00 01 01
[=] Network Name.... 36 30 33 5F 35 47 | 603_5G
[=] Auth type....... 00 02 00 22  ( WPA PERSONAL )
[=] Crypt type...... 00 02 00 08  ( WEP )
[=] Network key..... 61 72 6B 6E 69 67 68 74 73 | arknights
[=] MAC Address..... FF FF FF FF FF FF | ......
[=]
```

但Proxmark3的解析文本存在Bug

```
[=] Auth type....... 00 02 00 22  ( WPA PERSONAL )
[=] Crypt type...... 00 02 00 08  ( WEP )
```

在 WSC 协议中，数据是按照 TLV (Type-Length-Value) 格式封装的。PM3 提取出来的 `00 02 00 08` 其实是 Length (长度) 和 Value (值) 的组合:
00 02：代表后面的值占用 2 个字节.
00 08：加密类型.
根据 Wi-Fi Simple Configuration 官方规范中的“加密类型(Encryption Type, 属性 ID 0x100F)”字典表，对应关系如下:
0x0001 = None (无加密)
0x0002 = WEP
0x0004 = TKIP
0x0008 = AES
0x000C = TKIP/AES 混合模式
应该是AES
同时认证类型：`00 02 00 22`
在 WPS 规范中，这也是可以通过位运算(Bitmask)组合的：
0x0002 = WPA-PSK (WPA 个人版)
0x0020 = WPA2-PSK (WPA2 个人版)
0x0002 + 0x0020 = 0x0022 配置为 WPA/WPA2 混合模式

### パスポート

对于护照,一般采用基于NfcA类的ISO-DEP(即ISO 14443-4)

```
[usb] pm3 --> hf search
[/] Searching for ISO14443-A tag...
[=] ---------- ISO14443-A Information ----------
[+]  UID: 08 89 1F 95   ( RID - random ID )
[+] ATQA: 00 08
[+]  SAK: 20 [1]
[+] Possible types:
[!]    failed to fingerprint
[=] -------------------------- ATS ----------------------------------
[+] ATS: 05 78 33 C1 02 [ 35 00 ]
[=]      05...............  TL    length is 5 bytes
[=]      ...78............  T0    TA1 is present, TB1 is present, TC1 is present, FSCI is 8 (FSC = 256)
[=]      ......33.........  TA1   different divisors are supported, DR: [2, 4], DS: [2, 4]
[=]      .........C1......  TB1   SFGI = 1 (SFGT = 8192/fc), FWI = 12 (FWT = 16777216/fc)
[=]      ............02...  TC1   NAD is NOT supported, CID is supported

[+] Valid ISO 14443-A tag found
```

4字节的UID头字节为08,为Random UID
当读卡器检查 SAK，发现支持ISO-DEP,读写器发送 RATS(Request for Answer To Select)指令,卡片返回 ATS,卡片完全激活，可以开始传输加密数据(APDU)

ATS一般有5字节
|字节|名称|说明,是否必须
TL,长度字节 (Length),指示 ATS 的总长度（包含 TL 自身）,必须
T0,格式字节 (Format),”指示后续 TA(1), TB(1), TC(1) 的存在情况及 FSCI”,必须（当 TL > 1 时）
TA(1),接口字节 A (Interface),定义支持的位速率 (Bit Rates),可选（由 T0 决定）
TB(1),接口字节 B (Interface),定义帧等待时间 (FWI) 和启动时间 (SFGI),可选（由 T0 决定）
TC(1),接口字节 C (Interface),定义协议选项 (CID 和 NAD 支持情况),可选（由 T0 决定）
T1…Tk,历史字节 (Historical Bytes),卡片制造商或文件系统等自定义信息,可选（最多 15 字节）

不同的ISO-DEP卡有不同的AID,可以参考[NFC Wiki](https://wiki.nfc.im/),虽然其最近更新是6年前了.

TODO List:
Passport
银联
MasterCard
ISO 14443-3B
Felica
ISO 15693
交联
UID/CUID
