---
title: 全国高校网安联赛--逆向篇 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/2016-NUCA-Reverse-Writeup.html
published_at: '2016-08-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 八月份是逆向专场 又被各位师傅虐了
license: 版权归原作者所有
content_hash: sha256:434edfa7f6d156f22bf8430b77385f80e45ad12b925ca00020c15ac8a49bb5e5
---

> **原文标题**：全国高校网安联赛--逆向篇 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/2016-NUCA-Reverse-Writeup.html>
> **发布日期**：2016-08-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20160830

做出来的题目不多呢 后面还是靠着师傅们的帮忙才多做出来了一点 ****** 六星一点活路都不给人留，顺便吐槽一下出题方，以后能不能自己先测试一下再放题阿，两个题有问题。
[附上题目以及脚本](https://yunpan.cn/cM8iTF8Lw7XYg)（提取码：8b00）

# 签到题

真签到题 直接给flag好嘛。。。 对得起分数

# ezpz

64分题是不是要告诉我有 `base64`阿
找到check函数

[![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-ezpz.png)

就应该base64encode 直接strcmp 查看`res`的值

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-ezpz_2.png)

解编码就能得到flag

[![](./images/03.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-ezpz_3.png)

# Transformation

这个送分题也没谁了。。比ezpz还不如。。。
没记错的话这个好像就是flag

[![](./images/04.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-Transformation_1.png)

# Androidbaby

[![](./images/05.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-Androidbaby_1.png)

[![](./images/06.png)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-Androidbaby_2.png)

输入字串a先与自己的角标异或，再与{ 13, 9, 6, 9, 93, 1, 14, 84, 9, 14, 6, 91, 10, 5, 89, 6, 28, 23, 69, 65 }分别异或
记{ 13, 9, 6, 9, 93, 1, 14, 84, 9, 14, 6, 91, 10, 5, 89, 6, 28, 23, 69, 65 }为b
for i in xrange(20):
 ord(a[i])^i^b[i]
得到20个数字，通过(c[2*i]-48)*10+(c[2*i+1]-48)公式，得到10个数字

`下面两题是汪师傅和Joke师傅做出来的`

# Babyfuscator

[![](./images/07.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-Babyfuscator_1.png)

题如其名字 ，真是叫一个乱七八糟阿 每个字节都参与了运算。。。好复杂

通过动态调试以及其他的方法可以提取指令
拿到指令后 爆破一下就拿到flag了

```
  puts("The world is in chaos, time to show your real power:");
  while ( v5 < 32 )
    read(0, &v3[v5++], 1uLL);//get_input
  v4 = 0;
  game((__int64)v3);
}

void __fastcall __noreturn game(__int64 a1)
if ( v1 + 4239419545LL <= 0xFFFFFFFFLL )
    {
      if ( ((unsigned __int8)((((((((((((*(_BYTE *)(a1 + 31) ^ 8) + 7) ^ 0x2C) + 6) ^ 0x3C) + 3) ^ 0x17) + 8) ^ 0x30) + 6) ^ 0x3C)
                            + 6) ^ 0x17) == 56 )
      {
        printf("Congratulations!The flag is %s\n", a1);
        exit(0);
      }

 直接angr符号执行即可得到flag：
find=0x4020DF, avoid=0x4020FE
```

[![](./images/08.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-brute.png)

# indirect

```
题目以寄存器形式call
int __cdecl sub_401140(int a1)获取输入
{
  void *v1; // ST08_4@1
  int result; // eax@1

  v1 = malloc(0xFu);
  (*(void (__cdecl **)(_DWORD))(*(_DWORD *)a1 + 12))(**(_DWORD **)(a1 + 8));
  (*(void (**)(const char *, ...))(*(_DWORD *)a1 + 16))("%s", v1);//get input
  result = *(_DWORD *)(a1 + 4);
  *(_DWORD *)(result + 8) = v1;
  return result;
}

int __cdecl sub_4011D0(int a1)
{
  int result; // eax@1
  int v2; // ST04_4@5
  int v3; // [sp+4h] [bp-14h]@1
  signed int i; // [sp+8h] [bp-10h]@1

  result = *(_DWORD *)(a1 + 4);
  sub_4011D0 函数
v3 = *(_DWORD *)(result + 8);
  for ( i = 0; i < 15; ++i )
  {
    if ( i + (signed __int16)(*(_BYTE *)(*(_DWORD *)(*(_DWORD *)(a1 + 8) + 16) + i) ^ *(_BYTE *)(i + v3) & 0xF) != *(_DWORD *)(**(_DWORD **)(a1 + 4) + 4 * i)
      || (signed __int16)(*(_BYTE *)(*(_DWORD *)(*(_DWORD *)(a1 + 8) + 20) + i) ^ (unsigned __int16)((signed int)*(_BYTE *)(i + v3) >> 4))
       - i != *(_DWORD *)(*(_DWORD *)(*(_DWORD *)(a1 + 4) + 4) + 4 * i) )
    {
      (*(void (__cdecl **)(_DWORD))(*(_DWORD *)a1 + 12))(*(_DWORD *)(*(_DWORD *)(a1 + 8) + 16));
      v2 = *(_DWORD *)(*(_DWORD *)(a1 + 8) + 16);
      (*(void (__stdcall **)(_DWORD))(*(_DWORD *)a1 + 12))(0);
      exit(0);
    }
    result = (*(int (__cdecl **)(_DWORD))(*(_DWORD *)a1 + 12))(*(_DWORD *)(*(_DWORD *)(a1 + 8) + 20));
  }
  return result;
}

按上述算法抠出对应的四个table即可，伪代码如下：
flag = ""
for i in range(15):
	flag_tmp1 = (table1[i] ^ (table2[i]-i)) % 16
	flag_tmp2 = (table3[i] ^ (table3[i]+i)) %16
	flag += (flag_tmp1*16 + flag_tmp2)
print flag
```

[![](./images/09.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-indirect_1.png)

坑爹的出题人。。 + 号 -号要换个位置才能得出可见字符

[![](./images/10.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/16-xnuca-indirect_2.png)

EOFCHECKSUM_OK
