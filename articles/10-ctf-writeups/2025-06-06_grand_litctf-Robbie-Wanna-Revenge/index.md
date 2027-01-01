---
title: litctf Robbie Wanna Revenge
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/06/07/litctf%20Robbie%20Wanna%20Revenge
published_at: '2025-06-06'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: 前言最近学了点frida-windows想到了litctf最后一道题可以主动调用来获取flag 但大多是用的ce 我突发奇想试试frida 水一下 前置内容省略了 大体的思路就是主动调用 1234567891011121314151617181920212223242526272829303132
license: 版权归原作者所有
content_hash: sha256:16c73fa54db04a2e36aa9394eb67ef40b82b58181da9239182559a4b4718c86d
---

> **原文标题**：litctf Robbie Wanna Revenge
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/06/07/litctf%20Robbie%20Wanna%20Revenge>
> **发布日期**：2025-06-06 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-06-072025-06-07

# 前言

最近学了点frida-windows想到了litctf最后一道题可以主动调用来获取flag 但大多是用的ce 我突发奇想试试frida 水一下

![image-20250607014316449](./images/01.webp)

前置内容省略了 大体的思路就是主动调用

```
var baseaddres =Process.findModuleByName("GameAssembly.dll")
console.log(baseaddres);

const RobbieGetFlag = new NativeFunction(
    baseaddres.base.add(0x7A52A0),
    'int64',  // __int64 返回类型
    []       // 无参
);

try {
    // 调用函数
    const result = RobbieGetFlag();

    // 将返回的int64转换为字符串
    // 方法1：直接显示
    console.log(`Robbie__GetFlag 返回: ${result}`);

    // 方法2：如果返回的是指针，可以读取字符串
    // const flagStr = ptr(result).readUtf8String();
    // console.log(`Flag: ${flagStr}`);

    // 方法3：十六进制显示
    console.log(`十六进制: 0x${result.toString(16)}`);

console.log(hexdump(ptr(0x1fba348db40), {offset: 0,length: 200,header: false,ansi: true}))

} catch (e) {
    console.error("调用 Robbie__GetFlag 失败:", e);
}

// var symbols = Process.enumerateModules()

// 遍历并打印符号信息
// symbols.forEach(symbols =>{
//     console.log('Name:', symbols.name,
//                 'Type:', symbols.size,
//                 'Module:', symbols.base,
//                 'Address:', symbols.path)
//     })
```

![image-20250607014452214](./images/02.png)

就可以看到在内存中flag就加载出来了
