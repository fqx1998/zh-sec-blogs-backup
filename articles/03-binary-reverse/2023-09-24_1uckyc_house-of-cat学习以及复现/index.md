---
title: house-of-cat学习以及复现
author: 1uckyc
blog_name: 1uckyc's blog
blog_url: https://1uckyc.github.io/
source_url: https://1uckyc.github.io/2023/09/24/house-of-cat%E5%AD%A6%E4%B9%A0%E4%BB%A5%E5%8F%8A%E5%A4%8D%E7%8E%B0
published_at: '2023-09-24'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- pwn
summary: house of cat只要可以largebin（任意地址写入可控地址）就可以实现，要求很低同house of emma，前面的利用链仍然是__fxprintf --> locked_vfxprinf --> __vfprintf_internal
  --> _IO_default_xsputn，然后利用去调用_IO_d...
license: 版权归原作者所有
content_hash: sha256:1ec1227e48657b859d78f191c6fb55abd607c81b7a8d3cbfa3214a2760eb89b6
---

> **原文标题**：house-of-cat学习以及复现
> **作者 / 博客**：1uckyc（[1uckyc's blog](https://1uckyc.github.io/)）
> **原文链接**：<https://1uckyc.github.io/2023/09/24/house-of-cat%E5%AD%A6%E4%B9%A0%E4%BB%A5%E5%8F%8A%E5%A4%8D%E7%8E%B0>
> **发布日期**：2023-09-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### house of cat

只要可以largebin（任意地址写入可控地址）就可以实现，要求很低
同house of emma，前面的利用链仍然是`__fxprintf --> locked_vfxprinf --> __vfprintf_internal --> _IO_default_xsputn`，然后利用去调用`_IO_default_xsputn`时修改vtable在合理范围的偏移去执行我们想要的内容，house of cat利用的是`_IO_wfile_seekoff`，当然也可以通过FSOP来完成这一步

`_IO_wfile_seekoff ----> _IO_switch_to_wget_mode：`
`rdi = stderr ---> rax1 = stderr + 0xa0 ----> rax2 = rax1 + 0xe0 ----> call rax2 + 0x18`

![img](./images/01.webp)

因为rdi是可控的，所以程序流可控且rdx可控，就可以去执行setcontext+orw了

### 强网杯2022|house of cat

#### IDA

```c
void __fastcall __noreturn main(__int64 a1, char **a2, char **a3)
{
  char s[72]; // [rsp+0h] [rbp-50h] BYREF
  unsigned __int64 v4; // [rsp+48h] [rbp-8h]

  v4 = __readfsqword(0x28u);
  sub_1583();
  while ( 1 )
  {
    sub_155E();
    c_write("mew mew mew~~~~~~\n");
    memset(s, 0, 0x3CuLL);
    read(0, s, 0x3BuLL);
    sub_19D6(s);
  }
}
```

需要绕过的判断：

```c
__int64 __fastcall sub_1A50(char *a1, __int64 a2)
{
  char *s; // [rsp+18h] [rbp-28h]
  char *v4; // [rsp+20h] [rbp-20h]
  char *v5; // [rsp+20h] [rbp-20h]
  char *v6; // [rsp+20h] [rbp-20h]
  const char *s2; // [rsp+28h] [rbp-18h]
  char *v8; // [rsp+30h] [rbp-10h]
  const char *s1; // [rsp+38h] [rbp-8h]

  v4 = strstr(a1, "QWB");                       // 如果没找到返回null
  if ( !v4 )
    return 0LL;
  *v4 = 0;
  v4[1] = 0;
  v4[2] = ' ';
  v5 = v4 + 3;
  s2 = strtok(a1, " ");
  if ( !strcmp("LOGIN", s2) )
  {
    *(a2 + 8) = 1;                              // 登录状态
  }
  else if ( *(a2 + 8) || strcmp("DOG", s2) )
  {
    if ( *(a2 + 8) || strcmp("CAT", s2) )
    {
      if ( *(a2 + 8) || strcmp("MONKEY", s2) )
      {
        if ( *(a2 + 8) || strcmp("FISH", s2) )
        {
          if ( *(a2 + 8) || strcmp("PIG", s2) )
          {
            if ( *(a2 + 8) || strcmp("WOLF", s2) )
            {
              if ( *(a2 + 8) || strcmp("DUCK", s2) )
              {
                if ( *(a2 + 8) || strcmp("GOLF", s2) )
                {
                  if ( *(a2 + 8) || strcmp("TIGER", s2) )
                    return 0LL;
                  *(a2 + 8) = 10;
                }
                else
                {
                  *(a2 + 8) = 9;
                }
              }
              else
              {
                *(a2 + 8) = 8;
              }
            }
            else
            {
              *(a2 + 8) = 7;
            }
          }
          else
          {
            *(a2 + 8) = 6;
          }
        }
        else
        {
          *(a2 + 8) = 5;
        }
      }
      else
      {
        *(a2 + 8) = 4;
      }
    }
    else
    {
      *(a2 + 8) = 3;
    }
  }
  else
  {
    *(a2 + 8) = 2;
  }
  v8 = strtok(0LL, " ");
  if ( v8 != strchr(v8, '|') )
    return 0LL;
  *a2 = v8;
  s1 = strtok(0LL, " ");
  if ( strcmp(s1, "r00t") )
    return 0LL;
  s = v5 + 5;
  v6 = strstr(v5, "QWXF");
  if ( !v6 )
    return 0LL;
  *v6 = 0;
  v6[1] = 0;
  v6[2] = 0;
  v6[3] = 32;
  *(a2 + 16) = s;
  return 1LL;
}
ssize_t __fastcall sub_1DF3(__int64 a1)
{
  ssize_t result; // rax
  unsigned int v2; // eax
  char *v3; // [rsp+18h] [rbp-8h]

  if ( *(a1 + 8) == 1 && !strcmp(*(a1 + 16), "admin") )
    admin_use[0] = 1;
  result = *(a1 + 8);                           // CAT
  if ( result == 3 )
  {
    result = strtok(*(a1 + 16), "$");
    v3 = result;
    if ( result )
    {
      result = dword_4014;
      if ( *v3 == dword_4014 )
      {
        result = admin_use[0];
        if ( admin_use[0] )
        {
          menu();
          v2 = c_read_0x17();
          if ( v2 == 4 )
          {
            return edit();                      // 固定写0x30
          }
          else
          {
            if ( v2 <= 4 )
            {
              switch ( v2 )
              {
                case 3u:
                  return show();
                case 1u:
                  return add();
                case 2u:
                  return delete();              // uaf
              }
            }
            return c_write("error!\n");
          }
        }
      }
    }
  }
  return result;
}
```

逆了挺久也没搞清楚，是我太菜了 orz
后面就是看了网上师傅的逆向结果

![img](./images/02.webp)

add：用的calloc 限制了size大小 0x418~0x46F

```c
ssize_t add()
{
  unsigned __int64 v1; // [rsp+0h] [rbp-10h]
  size_t size; // [rsp+8h] [rbp-8h]

  c_write("plz input your cat idx:\n");
  v1 = c_read_0x17();
  if ( v1 > 0xF || *(&chunk_ptr + v1) )
    return c_write("invalid!\n");
  c_write("plz input your cat size:\n");
  size = c_read_0x17();
  if ( size <= 0x417 || size > 0x46F )
    return c_write("invalid size!\n");
  *(&chunk_ptr + v1) = calloc(1uLL, size);
  if ( !*(&chunk_ptr + v1) )
    return c_write("error!\n");
  chunk_size[v1] = size;
  c_write("plz input your content:\n");
  return read(0, *(&chunk_ptr + v1), chunk_size[v1]);
}
```

delete：存在uaf
show：正常
edit：固定写入0x30，限制了2次次数（开始自己做的时候就没注意这里qwq）

```c
ssize_t sub_1916()
{
  unsigned __int64 v1; // [rsp+8h] [rbp-8h]

  if ( dword_4010 <= 0 )
    return c_write("nonono!!!!\n");
  --dword_4010;
  c_write("plz input your cat idx:\n");
  v1 = c_read_0x17();
  if ( v1 > 0xF || !*(&chunk_ptr + v1) )
    return c_write("invalid!\n");
  c_write("plz input your content:\n");
  return read(0, *(&chunk_ptr + v1), 0x30uLL);
}
```

#### 思路及过程

因为和house of emma挺相似的，思路还是差不多的，不过house of cat不用去修改 __pointer_chk_guard
1、先泄露地址
2、然后利用 largebin attack去修改stderr
3、然后利用 largebin attack去修改top_chunk
4、触发assert
伪造的vtable

![img](./images/03.webp)

偏移跳转到_IO_wfile_seekoff

![img](./images/04.webp)

之后会跳转到_IO_switch_to_wget_mode，到这里就是我们要利用的地方了

![img](./images/05.webp)

![img](./images/06.webp)

`rdi = stderr ---> rax1 = stderr + 0xa0 ----> rax2 = rax1 + 0xe0 ----> call rax2 + 0x18`
同时rdx = rax1 + 0x20
所以可以伪造IO：

![img](./images/07.webp)

然后就会进入setcontext+61去执行rdx+0xe0–>orw

![img](./images/08.webp)

![img](./images/09.webp)
