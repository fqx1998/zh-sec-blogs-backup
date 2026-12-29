---
title: '[实验室日题][20201130][Misc&Re]xxEcode 凯撒 简单re WriteUp'
author: wkr
blog_name: Wankko Ree's Blog
blog_url: https://wkr.moe/
source_url: https://wkr.moe/ctf/dayattack/410.html
published_at: '2020-11-30'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- WriteUp
- xxEncode
- 凯撒
summary: WriteUp 下载题目附件，得到一个部分加密的压缩包veryeasy.zip，其中未加密的文本文件你猜呀.txt内容为：INbRdP5NtO5JWP53rO5JcRbRgQKc+，先猜测是base64编码，但是解码失败了，于是就拿工具挨个去试，发现用xx编码进行解密并不会出现乱码，所以先猜测是xx编…
license: 版权归原作者所有
content_hash: sha256:9d85fa08a824f0cc725e7492e22bad05ac9a486fadcefe6548c27e443958cf09
---

> **原文标题**：[实验室日题][20201130][Misc&Re]xxEcode 凯撒 简单re WriteUp
> **作者 / 博客**：wkr（[Wankko Ree's Blog](https://wkr.moe/)）
> **原文链接**：<https://wkr.moe/ctf/dayattack/410.html>
> **发布日期**：2020-11-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## WriteUp

下载题目附件，得到一个部分加密的压缩包`veryeasy.zip`，其中未加密的文本文件`你猜呀.txt`内容为：`INbRdP5NtO5JWP53rO5JcRbRgQKc+`，先猜测是`base64`编码，但是解码失败了，于是就拿工具挨个去试，发现用`xx`编码进行解密并不会出现乱码，所以先猜测是`xx`编码，得到`fwilvyhublqwhuhvwlqj`。

这种就很像`栅栏`或者`古典字符替换`类的密码了，试了一下`栅栏`，各种栏数都不是可读明文，于是去试了一下`古典字符替换`类密码中最经典的`凯撒`密码，在偏移为`3`时得到可读明文`ctfisveryinteresting`。

使用上述密码解压，得到`等一下，我密码呢.rar`，再次解压得到`reverse`文件。

查看文件头为`ELF`，可知是二进制程序，直接`ida`进行静态分析。

没有任何入口伪装，主要代码就在`main`函数中，内容如下：

```c
int __cdecl main(int argc, const char **argv, const char **envp)
{
  int result; // eax
  int stat_loc; // [rsp+4h] [rbp-3Ch]
  int i; // [rsp+8h] [rbp-38h]
  __pid_t pid; // [rsp+Ch] [rbp-34h]
  char s2; // [rsp+10h] [rbp-30h]
  unsigned __int64 v8; // [rsp+28h] [rbp-18h]

  v8 = __readfsqword(0x28u);
  pid = fork();
  if ( pid )
  {
    argv = (const char **)&stat_loc;
    waitpid(pid, &stat_loc, 0);
  }
  else
  {
    for ( i = 0; i <= strlen(&flag); ++i )
    {
      if ( *(&flag + i) == 105 || *(&flag + i) == 114 )
        *(&flag + i) = 49;
    }
  }
  printf("input the flag:", argv);
  __isoc99_scanf("%20s", &s2);
  if ( !strcmp(&flag, &s2) )
    result = puts("this is the right flag!");
  else
    result = puts("wrong flag!");
  return result;
}
```

其中`flag`变量为`{hacking_for_fun}`。分析代码可知，将`flag`变量处理后，就直接进行输入等价判断，所以处理后的`flag`值就是flag。处理循环如下：

```c
{
    if ( *(&flag + i) == 105 || *(&flag + i) == 114 )
        *(&flag + i) = 49;
}
```

可以发现就是简单的指定字符替换，将`i`和`r`替换成`1`，所以手动替一下就能得到flag。

## flag

> `{hack1ng_fo1_fun}`
