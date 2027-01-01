---
title: 2023羊城杯WriteUp
author: IX221
blog_name: 摘星阁
blog_url: https://ix221.github.io/
source_url: https://ix221.github.io/2023/09/03/2023%E7%BE%8A%E5%9F%8E%E6%9D%AFWriteUp
published_at: '2023-09-03'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- WriteUp
summary: 不得不说，本科组真是太卷了，，，，哇哇哇哇哇哇 最近打的比赛 这下真成取证手了，hhhh 前蓝帽，陇剑负责取证，这块misc也是做出来了取证，哈哈哈哈 比赛总共输出2道逆向，2道杂项，题目做着很有手感，( 但是嘞，das的题目不想多说了
  看题都能看出来是谁出的 (虽然也做不出来 base64,动调出来table表即可得...
license: 版权归原作者所有
content_hash: sha256:e220e4c918eb7910bdc28383af45478507098a66daf2a4ec6da944fcab49e442
---

> **原文标题**：2023羊城杯WriteUp
> **作者 / 博客**：IX221（[摘星阁](https://ix221.github.io/)）
> **原文链接**：<https://ix221.github.io/2023/09/03/2023%E7%BE%8A%E5%9F%8E%E6%9D%AFWriteUp>
> **发布日期**：2023-09-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

不得不说，本科组真是太卷了，，，，哇哇哇哇哇哇

最近打的比赛 这下真成取证手了，hhhh

前蓝帽，陇剑负责取证，这块misc也是做出来了取证，哈哈哈哈

比赛总共输出2道逆向，2道杂项，题目做着很有手感，(

但是嘞，das的题目不想多说了

看题都能看出来是谁出的 (虽然也做不出来

# CSGO - GO/base64/反调试

base64,动调出来table表即可得解

有个反调试，过掉即可

![image-20230903105958362](./images/01.webp)

提取密文

![image-20230903110029396](./images/02.webp)

```bash

```

动调

![image-20230903110242444](./images/03.webp)

![image-20230903110252709](./images/04.webp)

```bash
table: LMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/ABCDEFGHIJK

cipher: cPQebAcRp+n+ZeP+YePEWfP7bej4YefCYd/7cuP7WfcPb/URYeMRbesObi/=

flag：DASCTF{73913519-A0A6-5575-0F10-DDCBF50FA8CA}
```

# vm_wo - mac/vm

拿到附件 发现是macos系统文件

![img](./images/05.webp)

拖入ida64 函数很好看

![img](./images/06.webp)

main函数，很明了

```c
int __cdecl main(int argc, const char **argv, const char **envp)

{

 __int64 i; // x8

 char __s[16]; // [xsp+10h] [xbp-E0h] BYREF

 __int128 v6; // [xsp+20h] [xbp-D0h]

 __int128 v7; // [xsp+30h] [xbp-C0h]

 __int128 v8; // [xsp+40h] [xbp-B0h]

 __int128 v9; // [xsp+50h] [xbp-A0h]

 __int128 v10; // [xsp+60h] [xbp-90h]

 __int128 v11; // [xsp+70h] [xbp-80h]

 __int128 v12; // [xsp+80h] [xbp-70h]

 __int128 v13; // [xsp+90h] [xbp-60h]

 __int128 v14; // [xsp+A0h] [xbp-50h]

 __int128 v15; // [xsp+B0h] [xbp-40h]

 __int128 v16; // [xsp+C0h] [xbp-30h]

 __int64 v17; // [xsp+D0h] [xbp-20h]

 if ( ptrace(0, 0, (caddr_t)1, 0) == -1 )

  goto LABEL_8;

 v17 = 0LL;

 v15 = 0u;

 v16 = 0u;

 v13 = 0u;

 v14 = 0u;

 v11 = 0u;

 v12 = 0u;

 v9 = 0u;

 v10 = 0u;

 v7 = 0u;

 v8 = 0u;

 *(_OWORD *)__s = 0u;

 v6 = 0u;

 printf("please input your flag:");

 scanf("%s", __s);

 if ( strlen(__s) != 29 )

LABEL_8:

  exit(0);

 myoperate(__s, 29);

 for ( i = 0LL; i != 29; ++i )

 {

  if ( __s[i] != byte_100003F47[i] )

  {

   printf("error!");

   goto LABEL_8;

  }

 }

 printf("ok you get the flag");

 return 0;

}
```

![img](./images/07.webp)

```bash
encData= [0xDF, 0xD5, 0xF1, 0xD1, 0xFF, 0xDB, 0xA1, 0xA5, 0x89, 0xBD, 0xE9, 0x95, 0xB3, 0x9D, 0xE9, 0xB3, 0x85, 0x99, 0x87, 0xBF, 0xE9, 0xB1, 0x89, 0xE9, 0x91, 0x89, 0x89, 0x8F, 0xAD]
```

主要的指令

```c
__int64 __fastcall myoperate(char *a1, int a2)

{

 __int64 v2; // x20

 _QWORD v5[2]; // [xsp+8h] [xbp-98h] BYREF

 _QWORD v6[2]; // [xsp+18h] [xbp-88h] BYREF

 _QWORD v7[2]; // [xsp+28h] [xbp-78h] BYREF

 _QWORD v8[2]; // [xsp+38h] [xbp-68h] BYREF

 LODWORD(v2) = a2;

 dword_100008003 = -1091715345;

 if ( ptrace(0, 0, (caddr_t)1, 0) == -1 )

  exit(0);

 if ( (int)v2 >= 1 )

 {

  v2 = (unsigned int)v2;

  do

  {

   v8[0] = 0x20D01011903001ALL;

   *(_QWORD *)((char *)v8 + 7) = 0x300010201180702LL;

   BYTE2(v8[0]) = *a1;

   interpretBytecode((char *)v8, 15);

   v7[0] = 0x20D02011903001ALL;

   *(_QWORD *)((char *)v7 + 7) = 0x400010201180602LL;

   BYTE2(v7[0]) = vm_body;

   interpretBytecode((char *)v7, 15);

   v6[0] = 0x20D03011903001ALL;

   *(_QWORD *)((char *)v6 + 7) = 0x500010201180502LL;

   BYTE2(v6[0]) = vm_body;

   interpretBytecode((char *)v6, 15);

   v5[0] = 0x20D04011903001ALL;

   *(_QWORD *)((char *)v5 + 7) = 0x600010201180402LL;

   BYTE2(v5[0]) = vm_body;

   interpretBytecode((char *)v5, 15);

   *a1++ = ((unsigned __int8)vm_body >> 5) | (8 * vm_body);

   --v2;

  }

  while ( v2 );

 }

 return 0LL;

}
```

发现指令是写死的，解密即可

exp

```python
if __name__ == '__main__':

    encData = [0xDF, 0xD5, 0xF1, 0xD1, 0xFF, 0xDB, 0xA1, 0xA5, 0x89, 0xBD, 0xE9, 0x95, 0xB3, 0x9D, 0xE9, 0xB3, 0x85,
               0x99,
               0x87, 0xBF, 0xE9, 0xB1, 0x89, 0xE9, 0x91, 0x89, 0x89, 0x8F, 0xAD, 0x57]
    length = len(encData)
    for i in range(length):
        temp = encData[i]
        temp = ((temp >> 3) | (temp << 5)) & 0xff
        temp ^= 0xBE
        temp = ((temp >> 4) | (temp << 4)) & 0xff
        temp ^= 0xED
        temp = ((temp >> 5) | (temp << 3)) & 0xff
        temp ^= 0xBE
        temp = ((temp >> 6) | (temp << 2)) & 0xff
        temp ^= 0xEF
        temp = ((temp >> 7) | (temp << 1)) & 0xff
        print(chr(temp), end='')
```

DASCTF{you_are_right_so_cool}

# ez_misc - Acropalypse-Multi-Tool

拿到附件看到有一部分裸漏的，直接crc爆破修复

![img](./images/08.webp)

得到了这个。。

![img](./images/09.webp)

010发现了fivenumber 字样

并且pk 03 04修复一下

解压得到vzbtrvplnnvphsqkxsiqibroou

![img](./images/10.webp)

根据fivenumber暴破

![img](./images/11.webp)

得到try to think the s nipping tools

联想到前段时间*CTF的snipping tools

使用同款工具 得解

![img](./images/12.webp)

![img](./images/13.webp)

CvE_1s_V3Ry_intEr3sting!!

# Matryoshka - veracrypt/零宽隐写

winhex打开挂载，找到了encrypt

![image-20230903110504706](./images/14.webp)

3个flag分区

得到这几个附件

![image-20230903110552239](./images/15.webp)

提示盲水印

![image-20230903110633006](./images/16.webp)

解出encrypt密码：watermark_is_fun

将encrypt使用veracrypt挂载,得到flag.txt
明显看见了零宽隐写

![image-20230903110725225](./images/17.webp)

零宽隐写得到一个key：Matryoshka

![image-20230903110754097](./images/18.webp)

将flag(密文)

base32解码得到PALTRT{uvxgdamljolp0x_yau_y1eb_hz3_m14q!!!}

猜测维吉尼亚解码，使用上面key解码得解

![image-20230903110858325](./images/19.webp)

DASCTF{congratulati0n_you_f1nd_th3_f14g!!!}
