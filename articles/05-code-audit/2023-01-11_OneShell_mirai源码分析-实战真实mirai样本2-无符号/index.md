---
title: mirai源码分析：实战真实mirai样本2-无符号
author: OneShell
blog_name: OneShell
blog_url: https://oneshell.top/
source_url: https://oneshell.top/2023/01/12/mirai%E6%BA%90%E7%A0%81%E5%88%86%E6%9E%90%EF%BC%9A%E5%AE%9E%E6%88%98%E7%9C%9F%E5%AE%9Emirai%E6%A0%B7%E6%9C%AC2-%E6%97%A0%E7%AC%A6%E5%8F%B7
published_at: '2023-01-11'
archived_at: '2027-01-02'
category: 05-code-audit
tags:
- mirai
summary: '此次分析的样本同样是一个发生在真实应急场景中的mirai样本，与上一个分析的样本不同，该样本去掉了符号，如果直接硬看还是很费力的。 12$ file ninja.mip.virusninja.mip.virus: ELF 32-bit
  MSB executable, MIPS, MIPS-I version 1 (SY...'
license: 版权归原作者所有
content_hash: sha256:f5993f1a78e5f11969de5fa5b876db1f2c65d3d49140a658e4eb218c57fff251
---

> **原文标题**：mirai源码分析：实战真实mirai样本2-无符号
> **作者 / 博客**：OneShell（[OneShell](https://oneshell.top/)）
> **原文链接**：<https://oneshell.top/2023/01/12/mirai%E6%BA%90%E7%A0%81%E5%88%86%E6%9E%90%EF%BC%9A%E5%AE%9E%E6%88%98%E7%9C%9F%E5%AE%9Emirai%E6%A0%B7%E6%9C%AC2-%E6%97%A0%E7%AC%A6%E5%8F%B7>
> **发布日期**：2023-01-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

此次分析的样本同样是一个发生在真实应急场景中的mirai样本，与上一个分析的样本不同，该样本去掉了符号，如果直接硬看还是很费力的。

```
$ file ninja.mip.virus
ninja.mip.virus: ELF 32-bit MSB executable, MIPS, MIPS-I version 1 (SYSV), statically linked, stripped
```

在分析前，同样需要明确分析的目的：提取样本中的配置信息，弱口令字典等。配置信息中通常需要重点关注CNC地址，如果有设备或者仿真执行，也可以通过抓包的方式获取，弱口令字典需要看样本中是否包含了爆破模块。在此次的样本中，并没有弱口令扫描的模块，因此把重心放在了配置信息提取上。

## 样本分析思路

一般情况下，mirai都是使用了xor的方式来对配置信息进行加解密。在mirai源码中，配置信息在函数`table_init`中通过调用函数`add_entry`将硬编码且加密的数据逐条添加到`table`结构体中。在bot需要使用到相应的数据时，通过函数`table_unlock_val`将对应条目的`table`解密，等到使用完毕后，再调用`table_lock_val`重新将`table`中的条目进行加密。具体的代码实现逻辑可以参考上一个分析带符号的mirai文章，以及之前的mirai bot源码分析。

那么可以总结出如下的信息：

1. 样本中可得配置信息：加密后的配置信息是以硬编码的形式在样本中。
2. 加解密函数可定位：样本通常使用xor的方式进行加密，在样本中搜索对应架构的xor指令可以定位加解密函数（理论上还可以采用其他的加解密方式）。
3. 加解密函数使用特征：样本在使用配置信息前后，会依次调用解密函数`table_unlock_val`和加密函数`table_lock_val`。

因此，对该样本进行分析的思路就是：

1. 寻找样本中所有使用到xor的函数，判断是否涉及到加解密操作。
2. 寻找到加解密函数后，根据在样本中的交叉引用，确定加解密函数。
3. 定位样本配置信息初始化的函数`table_init`。
4. 定位样本中的 `add_entry`函数获取到加密后的配置信息，并根据解密函数逻辑进行解密。

## 定位和确认加解密函数

在IDA中搜索所有的MIPS xor指令，通过简单分析，得到如下的三个函数可能是加解密相关函数：

- sub_409DCB
- sub_40A6F8
- sub_40A7DC
  其中sub_40A6F8和sub_40A7DC的逻辑基本相同，且xor操作都使用到了敏感数据：0xDEADBEEF，因此可以判断这两个函数极大可能是加解密函数。
  三个函数的反编译结果如下：
  sub_409DCB

  ![undifined](./images/01.webp)

  sub_40A6F8

  ![undifined](./images/02.webp)

  sub_40A7DC

  ![undifined](./images/03.webp)

在文章开头也提到过，mirai使用`table`中的结构体有一个特征：那就是先使用函数`table_unlock_val`将对应`table_id`的条目解密，使用完毕后再使用函数`table_lock_val`加密。因此，可以通过查看如上三个函数的交叉引用，查看是否有相似的匹配特征。最终确定了：

- sub_40A7DC = `table_unlock_val`
- sub_40A6F8 = `table_lock_val`
  如下是一个典型的mirai bot使用数据的特征：

  ![undifined](./images/04.webp)

## 定位配置信息初始化函数table_init

mirai bot的配置信息例如C2等在函数`table_init`中进行初始化，攻击配置例如弱口令字典是在函数`attack_init`中进行初始化。在此处关注的是对配置信息的提取。

在无符号样本中寻找`table_init`的思路是：

1. 根据函数`table_lock_val`或者其他函数寻找到全局变量`table`
2. 根据全局变量`table`的交叉引用，来寻找函数`table_init`

在函数`table_lock_val`中，传入配置`table_id`，来对`table`进行数据的操作：

![undifined](./images/05.webp)

继续查看`table`的交叉引用，最后定位到`table_init`。在`table_init`中会多次将硬编码的配置信息存入到`table`中，因此特征很明显。如下是交叉引用（已经恢复部分符号）以及`table_init`中进行初始化配置：

![undifined](./images/06.webp)

![undifined](./images/07.webp)

## 解密脚本编写

那么编写解密函数的思路也很简单了：

1. 在函数`table_init`中分析`util_memcpy`（手动恢复的符号）使用到的硬编码加密数据和数据长度。
2. 根据函数`table_unlock_val`的解密逻辑对数据进行解密

`table_unlock_val`的反编译逻辑如下，实则非常简单，就是使用了mirai的默认加密算法：数据的每个字节逐个和0xdeadbeef进行异或。

![undifined](./images/08.webp)

解密脚本如下：

```python
import idc
import idautils

ea = idc.get_name_ea_simple("util_memcpy")

# table_init范围内
start = 0x0040A8C0
end = 0x0040BD0C

# 根据MIPS传参规则，分析util_memcpy中的待解密数据地址
def find_args(addr):
    each_op = addr + 4
    tmp_args = {
        "A1" : 0,
        "A2" : 0
    }
    while each_op >= start:
        op_disasm = idc.GetDisasm(each_op).upper()
        if "ADDIU" in op_disasm and "A1" in op_disasm:
            tmp_args["A1"] = each_op
        if "LI" in op_disasm and "A2" in op_disasm:
            tmp_args["A2"] = each_op
        if tmp_args["A1"] != 0 and tmp_args["A2"] != 0:
            # print(hex(tmp_args["A1"]), hex(tmp_args["A2"]))
            return tmp_args
        each_op = idc.prev_head(each_op)
    return None

# 根据地址获取待解密数据
def get_op_string(addr):
    str_addr_list = list(idautils.DataRefsFrom(addr))
    # print(str_addr_list)
    data = []
    start = str_addr_list[0]
    i = 0
    while True:
        byte = idc.get_wide_byte(start + i)
        if byte == 0:
            break
        data.append(byte)
        i += 1
    # print("0x%x" % start, data)
    return data, i

# 读取硬编码的table_keys
def init_key():
    addr = 0x00451034
    key = []
    i = 0
    while True:
        byte = idc.get_wide_byte(addr + i)
        if byte == 0:
            break
        key.append(byte)
        i += 1
    return key, i

# 真正的解密函数
def encrypt(data, key):
    key1 = key[0]
    key2 = key[1]
    key3 = key[2]
    key4 = key[3]
    for j in range(0, len(data)):
        data[j] ^= key1
        data[j] ^= key2
        data[j] ^= key3
        data[j] ^= key4
    result = ""
    for each in data:
        result += chr(each)
    print(result)

def main():
    key, key_len = init_key()
    # 获取util_memcpy的交叉引用
    for addr in idautils.CodeRefsTo(ea, 0):
        if start <= addr < end:
            if "JA" in idc.GetDisasm(addr).upper():
                args = find_args(addr)
                arg1, arg_len = get_op_string(args["A1"])
                # print(arg1, arg_len)
                encrypt(arg1, key)

main()
```

解密结果如下（不打码），可以看到其中的C2：`king.badplayer.net`和`sc.badplayer.net`

```
king.badplayer.net
ï2
sc.badplayer.net
ï3
lzrd cock fest
/proc/
/exe
 (deleted)
/fd
.anime
/status
dvrHelper
NiGGeR69xd
1337SoraLOADER
NiGGeRd0nks1337
X19I239124UIU
IuYgujeIqn
14Fa
ccAD
/proc/net/route
/proc/cpuinfo
BOGOMIPS
/etc/rc.d/rc.local
g1abc4dmo35hnp2lie0kjf
/dev/watchdog
/dev/misc/watchdog
/dev/FTWDT101_watchdog
/dev/netslink/
PRIVMSG
GETLOCALIP
KILLATTK
Eats8
v[0v
93OfjHZ2z
GhostWuzHere666
WsGA4@F6F
ACDB
AbAd
iaGv
shell
enable
system
sh
/bin/busybox LZRD
LZRD: applet not found
ncorrect
/bin/busybox ps
/bin/busybox kill -9
TSource Engine Query
/etc/resolv.conf
nameserver
Connection: keep-alive
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8
Accept-Language: en-US,en;q=0.8
Content-Type: application/x-www-form-urlencoded
setCookie('
refresh:
location:
set-cookie:
content-length:
transfer-encoding:
chunked
keep-alive
connection:
server: dosarrest
server: cloudflare-nginx
Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/51.0.2704.103 Safari/537.36
Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/52.0.2743.116 Safari/537.36
Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/51.0.2704.103 Safari/537.36
Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/52.0.2743.116 Safari/537.36
Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_6) AppleWebKit/601.7.7 (KHTML, like Gecko) Version/9.1.2 Safari/601.7.7
Mozilla/4.0 (compatible; MSIE 9.0; Windows NT 5.1; Trident/5.0)
Mozilla/4.0 (compatible; MSIE 9.0; Windows NT 6.0; Trident/4.0; GTB7.4; InfoPath.3; SV1; .NET CLR 3.4.53360; WOW64; en-US)
Mozilla/4.0 (compatible; MSIE 9.0; Windows NT 6.1; Trident/4.0; FDM; MSIECrawler; Media Center PC 5.0)
Mozilla/4.0 (compatible; MSIE 9.0; Windows NT 6.1; Trident/4.0; GTB7.4; InfoPath.2; SV1; .NET CLR 4.4.58799; WOW64; en-US)
Mozilla/4.0 (compatible; MSIE 9.0; Windows NT 6.1; Trident/5.0; FunWebProducts)
Mozilla/5.0 (Macintosh; Intel Mac OS X 10.6; rv:25.0) Gecko/20100101 Firefox/25.0
Mozilla/5.0 (Macintosh; Intel Mac OS X 10.8; rv:21.0) Gecko/20100101 Firefox/21.0
Mozilla/5.0 (Macintosh; Intel Mac OS X 10.8; rv:24.0) Gecko/20100101 Firefox/24.0
Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10; rv:33.0) Gecko/20100101 Firefox/33.0
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/62.0.3202.94
/dev/watchdog
/dev/misc/watchdog
assword
ogin
enter
dkaowjfirhiad1j3edjkai
```
