---
title: reverse-[MRCTF2020]Xor
author: IX221
blog_name: 摘星阁
blog_url: https://ix221.github.io/
source_url: https://ix221.github.io/2023/02/18/reverse-MRCTF2020-Xor
published_at: '2023-02-18'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: 查壳 然后运行一下程序 老规矩动调运行(能够顺便看下字符串 有无切入点) 拖入ida(一般打开后都会直接停在主函数出) 字符串跟踪 交叉引用找到主函数 发现无法反编译 看看 汇编 跟进401020 可以发现类似反调试的混淆 然后返回再次反编译
  啊？竟然可以了 (笔者太菜啦 不知道是因为什么造成的 ) 有大佬知道原因 希...
license: 版权归原作者所有
content_hash: sha256:7dafecf1b739a1ce308a5382c2dea3fcd783eeadf5b789deea89fffabba2e0ab
---

> **原文标题**：reverse-[MRCTF2020]Xor
> **作者 / 博客**：IX221（[摘星阁](https://ix221.github.io/)）
> **原文链接**：<https://ix221.github.io/2023/02/18/reverse-MRCTF2020-Xor>
> **发布日期**：2023-02-18 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 情景再现

查壳

![image-20230218183007695](./images/01.webp)

然后运行一下程序

老规矩动调运行(能够顺便看下字符串 有无切入点)

![image-20230218183244297](./images/02.webp)

![image-20230218183104349](./images/03.webp)

拖入ida(一般打开后都会直接停在主函数出)

字符串跟踪 交叉引用找到主函数

发现无法反编译 看看 汇编

![image-20230218183608405](./images/04.webp)

![image-20230218183449495](./images/05.webp)

跟进401020 可以发现类似反调试的混淆

然后返回再次反编译

啊？竟然可以了 (笔者太菜啦 不知道是因为什么造成的 )

有大佬知道原因 希望可以赐教Orz

修复一下代码 发现入题目一般

就是一个简单的xor

![image-20230218183905760](./images/06.webp)

贴exp

```c++
#include<iostream>
using namespace std;
int main()
{
	int c[] = {0X4D,0X53,0X41,0X57,0X42,0X7E,0X46,0X58,0X5A,0X3A,0X4A,0X3A,0X60,0X74,0X51,0X4A,0X22,0X4E,0X40,0X20,0X62,0X70,0X64,0X64,0X7D,0X38,0X67};
	for(int i=0;i<33;i++)cout << (char)(c[i]^i);
}
```

```python
encData ='MSAWB~FXZ:J:`tQJ"N@ bpdd}8g'
flag = ''
for i in range(27):
    flag +=chr(ord(encData[i]) ^ i)
print(flag)
# MRCTF{@_R3@1ly_E2_R3verse!}
```

# 总结

这题超简单耶

但有一个令人迷惑的操作

(虽然不0影响做题？有大佬知道，还请教教我)

好的， 本题结束

感谢观看 Orz
