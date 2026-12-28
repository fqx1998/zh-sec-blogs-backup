---
title: 【Reverse】VNCTF2023 re部分复现-Fup1p1 's Blog
author: Fup1p1
blog_name: Fup1p1 's Blog-null
blog_url: https://www.fup1p1.cn/
source_url: https://www.fup1p1.cn/archives/vnctf2023%E5%A4%8D%E7%8E%B0
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Fup1p1 傅晋元
summary: site.seo.description
license: 版权归原作者所有
content_hash: sha256:b049e2e69e5220b9fc96a771fcbeafa79689361227bf208c7909353f7c7d4383
---

> **原文标题**：【Reverse】VNCTF2023 re部分复现-Fup1p1 's Blog
> **作者 / 博客**：Fup1p1（[Fup1p1 's Blog-null](https://www.fup1p1.cn/)）
> **原文链接**：<https://www.fup1p1.cn/archives/vnctf2023%E5%A4%8D%E7%8E%B0>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# jijijiji

官方WP还没出，看了[sln.1550](https://blog.csdn.net/sln_1550/article/details/129116674?ops_request_misc=%257B%2522request%255Fid%2522%253A%2522167723429516800213037731%2522%252C%2522scm%2522%253A%252220140713.130102334..%2522%257D&request_id=167723429516800213037731&biz_id=0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~top_click~default-1-129116674-null-null.142^v73^insert_down3,201^v4^add_ask,239^v2^insert_chatgpt&utm_term=vnctf2023&spm=1018.2226.3001.4187)佬的博客,得到了提示，然后复现了此题。

# 主函数

## 资源文件的查找

![image-1677235282442](./images/01.webp)

其中FindResouceA函数指出了资源文件“shell”的位置

![image-1677235182652](./images/02.webp)

我们可以通过工具Resouce hacker查看到资源文件的数据（解密前），或可以在PE文件的末尾找到，当然也可以在动调时在IDA中找到。

![image-1677235531658](./images/03.webp)

![image-1677235646116](./images/04.webp)

## 解密函数

动调然后在堆栈中找到lpBuffer的地址，然后通过IDApython将解密后的资源数据dump下来

![image-1677235865673](./images/05.webp)

![image-1677235879353](./images/06.webp)

看到MZ，就知道是个EXE了。

## IDApython脚本

```py
def main():
    begin = 0x17C6A86B940; #需对应修改
    size = 0x16000  # #需对应修改
    list1 = []
    for i in range(size):
        byte_tmp = get_bytes(begin + i,1)
        list1.append(ord(byte_tmp))
        if (i + 1) % 0x1000 == 0:
            print("All count:{}, collect current:{}, has finish {}".format(hex(size), hex(i + 1), float(i + 1) / size))
    print('collect over')
    file = "C:\\Users\\MESSI\\Desktop\\VNCTF2023\\jijiji\\dump.exe" #需对应修改
    #print(bytearray(list1))
    buf = bytearray(list1)
    with open(file, 'wb') as fw:
        fw.write(buf)
    print('write over')

if __name__=='__main__':
    main()
```

## 分析dump.exe

对于flag的验证和加密多半是在dump下来的文件里。
果然，查看字符串能找到提示输入的地方

![image-1677236102132](./images/07.webp)

![image-1677236659443](./images/08.webp)

## 动态调试失败？

直接调试会发现运行到后面就会卡在这个地方。

![image-1677244276574](./images/09.webp)

一路交叉引用向上找，发现两个很怪的库函数，猜测是启动参数。
于是输入了一堆启动参数，多次地址跳转可以发现(* * )v2的地址是参数的数值,而v1是参数的个数。

![image-1677244322557](./images/10.webp)

那么启动参数是什么呢？
我们直接跑起jijiji.exe,然后IDA attach上，能发现

![Snipaste_2023-02-24_21-06-34](./images/11.webp)

VNctf2023 其实就是我们dump下来的exe,怀疑后面两个就是参数！
事实证明我们的猜想没有问题！

## 动态调试

设置好参数

![image-1677237627394](./images/12.webp)

过掉反调试

![image-1677236815988](./images/13.webp)

动调走到flag验证处

![image-1677237813346](./images/14.webp)

去掉无用的jmp，发现是个魔改的XTEA

![image-1677238386232](./images/15.webp)

编写EXP

```cpp
#include <stdio.h>
#include <stdlib.h>
 void decrypt(unsigned int* v, unsigned int* key,unsigned int round) {
  unsigned int l = v[0], r = v[1], sum = 0, delta = 0x88408067;
  sum = delta * round;
  for (size_t i = 0; i < round; i++) {
    sum -= delta;
    r -= (((l << 4) ^ (l >> 5)) + l) ^ (sum + key[(sum >> 11) & 3]);
    l -= (((r << 4) ^ (r >> 5)) + r) ^ (sum + key[sum & 3])^sum;
  }
  v[0] = l;
  v[1] = r;
}
int main()
{
    unsigned int v[11] = {  0xADD4F778, 0xA6D7F132, 0x61813290, 0x2D4A40A6, 0x00B05F11, 0xB6D59424, 0x231BBFC6, 0xCD405B31,
    0x03020100, 0x00C30504};
    unsigned int key[4] = {98,111,109,98};
    for(int i=0;i<4;i++){
        decrypt(v+i*2,key,33);

    }
    for(int i=0;i<8;i++)
    {
        printf("%c%c%c%c",*((char*)&v[i]+0),*((char*)&v[i]+1),*((char*)&v[i]+2),*((char*)&v[i]+3));
    }
    return 0;
}
//2d326e43eb8fea8837737fc0f50f83f2
```
