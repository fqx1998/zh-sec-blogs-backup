---
title: 2024浙江省大学生网络与信息安全竞赛决赛Reverse-WP
author: pangbai
blog_name: PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客
blog_url: https://pangbai.work/
source_url: https://pangbai.work/CTF/Reverse/ZJCTF2024
published_at: '2024-11-10'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 汇编
- Re
- frida
summary: 旁白博客, 记录生活 | 为众人抱薪者,不可使其扼于风雪
license: 版权归原作者所有
content_hash: sha256:a2cff7de4f808081eed2500bddf8d577873f2e5b7eef76c438394cbcbe2169b5
---

> **原文标题**：2024浙江省大学生网络与信息安全竞赛决赛Reverse-WP
> **作者 / 博客**：pangbai（[PangBai's Blog = 𝕺𝖚𝖗 𝕷𝖎𝖋𝖊 = 旁白博客](https://pangbai.work/)）
> **原文链接**：<https://pangbai.work/CTF/Reverse/ZJCTF2024>
> **发布日期**：2024-11-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

圆梦省一了。
依稀还记得一年前第一次参加线下赛的无力感。感谢队友不离不弃，这次终于无憾了。

嘿嘿，这次和杭师的 gets 师傅，r3kapig 的 yuro 师傅，还有其他师傅们见面了，还是很开心。

这次有幸 AK 掉 RE，想着很久没写 WP 了那就小写一下吧。

## Reverse1

RC4 加密
把 beforemain,aftermain 逻辑复制下来，最后把减号改成加就行了。

```c
unsigned char cipher[32] = {
```

## Reverse2

魔改 UPX，用 010 对照标志改回来就行（去年初赛决赛也是，出题人真喜欢 UPX）

![BASE64](./images/01.webp)

base64 加密
换表
`/+9876543210zyxwvutsrqponmlkjihgfedcbaZYXWVUTSRQPONMLKJIHGFEDCBA`
密文
`u76svKu5hJvLzpvHnJvGx5nPz53Nz8uaxsfGxseanJnHy83ImoL=`
直接解密就行了

## Reverse3

程序有花指令和反调试。去掉花指令后发现并没有什么逻辑。
在 `TlsCallback_0` 里发现字符串 `FileName` 异或 0x11。

![TlsCallback_0](./images/02.webp)

异或回来找到了 `1.exe` 这个程序，加密应该主要位于这里，原本的 exe 只是一个加载器。
观察 `1.exe` 逻辑，是一个 `AES加密` ，但是有换盒。
把密钥和密文取出，反出逆 s 盒，进行 `AES解密` ，发现无法解密。
比对内存中的数据和脚本加密数据发现是一样的， `AES解密` 不可能存在问题。
猜测是加载器修改了 key 或者其他数据。 `frida` 的注入不会被反调试检测，用 `frida` 去 hook 得到 key 的数据，发现 key 被改变。换用改变的 key 仍然不可解密。
接下来 hook 了 `sbox` ， `sbox` 也发生了改变，替换改变后的 `sbox` 还是不可解密。
再 hook 密文，发现密文没有改变，那改变的可能是输入的 flag 数据。hook 后确实是输入的 flag 被加密了。
多次 hook 发现输入的 flag 每个字节都会有一定偏移。我们把可打印字符串表作为 flag 输入，获得字符变化的对应关系。

`0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!\"#$%&'()*+,-./:;<=>?@[\\]^_` 输入后

![fridaHOok](./images/03.webp)

按照对应关系输出 `AES解密` 的数据即可得到 flag。

frida hook 脚本

```js
var inter=setInterval(function () {
```

逆盒脚本

```python
new_s_box = [
```

aes 解密脚本，每次解密一段

```c
#define _CRT_SECURE_NO_WARNINGS
```

[汇编](/tags/%E6%B1%87%E7%BC%96/)
 [Re](/tags/Re/)
 [frida](/tags/frida/)
