---
title: 【Reverse】[FlareOn4]IgniteMe-Fup1p1 's Blog
author: Fup1p1
blog_name: Fup1p1 's Blog-null
blog_url: https://www.fup1p1.cn/
source_url: https://www.fup1p1.cn/archives/reverseflareon4igniteme
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Fup1p1 傅晋元
summary: site.seo.description
license: 版权归原作者所有
content_hash: sha256:db7803dee7d2c2773b1a709ddf47aa49e7a2de7b6771883c45578f07c894c420
---

> **原文标题**：【Reverse】[FlareOn4]IgniteMe-Fup1p1 's Blog
> **作者 / 博客**：Fup1p1（[Fup1p1 's Blog-null](https://www.fup1p1.cn/)）
> **原文链接**：<https://www.fup1p1.cn/archives/reverseflareon4igniteme>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# [FlareOn4]IgniteMe

### [恶灵的题目传送门](https://buuoj.cn/challenges#[FlareOn4]IgniteMe)

此题无需脱壳

## 查看主函数

![QQ截图20220525201339](./images/01.webp)

[WriteFile 用法](https://blog.csdn.net/li_wen01/article/details/79891602)

```txt
BOOL WINAPI ReadFile(
  __in          HANDLE hFile,                   // 文件句柄
  __out         LPVOID lpBuffer,                // 接收数据用的 buffer
  __in          DWORD nNumberOfBytesToRead,     // 要读取的字节数
  __out         LPDWORD lpNumberOfBytesRead,    // 实际读取到的字节数
  __in          LPOVERLAPPED lpOverlapped       // OVERLAPPED 结构，一般设定为 NULL
);
```

这里的writeFile其实就是输出字符串到屏幕上。

## 查看sub_4010F0()

![QQ截图20220525202410](./images/02.webp)

这个函数主要功能就是将ASCII码为10（\n）和13(\r)给剔除了。

## 关键函数sub_401050()

![QQ截图20220525202455](./images/03.webp)

### 进入函数sub_401000(),先尝试获得v4的值

![QQ截图20220525203234](./images/04.webp)

#### 方法一 查看函数用法

嘿嘿嘿，这不打开我的汇编金手指。

![QQ截图20220525203433](./images/05.webp)

> 即将0x80070000向左循环移动4位，即× 2^4^(相当于十六进制向左移动一位)，得到0x00700008。
> 然后再右移一位得到0x00700004。还要注意到return(int16),即取十六进制的后两个字节。
> 故v4=0x0004

#### 方法二 od调试

![QQ截图20220525204240](./images/06.webp)

od动态调试，显示ax=0x0004（最近学了一点汇编，也是能看懂简单的汇编指令了）

### 解密

#### 403000数组已经告知

![QQ截图20220525205347](./images/07.webp)

#### 简单的加密

![QQ截图20220525205815](https://www.fup1p1.cn/upload/2022/05/QQ%E6%88%AA%E5%9B%BE20220525205815.png)

#### 按照逻辑编写脚本

```python
num=[13,38,73,69,42,23,120,68,43,108,93,94,69,18,47,23,43,68,111,110,86,9,95,69,71,115,38,10,13,19,23,72,66,1,64,77,12,2,105,0]
flag=""
v4=4
put=0
for i in range(39,-1,-1):
   put=v4^num[i]
   flag+=chr(put)
   v4=put
result=flag[::-1]
result='flag{'+result
result+='}'
print(result)
```

得到flag

![QQ截图20220525205700](./images/08.webp)
