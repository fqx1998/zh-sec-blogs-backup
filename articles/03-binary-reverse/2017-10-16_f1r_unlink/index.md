---
title: unlink
author: f1r
blog_name: Flier's Blog
blog_url: https://f1r.github.io/
source_url: https://f1r.github.io/2017/10/16/unlink
published_at: '2017-10-16'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- PWN
- HEAP
summary: HEAP UNLINK ATTACKWHAT IS UNLINK12345678910111213141516171819202122232425262728#define unlink(P, BK, FD) { FD = P->fd;
  BK = P->bk; if (__builtin_expect (FD->bk...
license: 版权归原作者所有
content_hash: sha256:abee4e03d08902e9bc786db416b5b10beed8a2abbc1b0e0b0a69601a24db2968
---

> **原文标题**：unlink
> **作者 / 博客**：f1r（[Flier's Blog](https://f1r.github.io/)）
> **原文链接**：<https://f1r.github.io/2017/10/16/unlink>
> **发布日期**：2017-10-16 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# HEAP UNLINK ATTACK

## WHAT IS UNLINK

```cpp
#define unlink(P, BK, FD) {    FD = P->fd;    BK = P->bk;    if (__builtin_expect (FD->bk != P || BK->fd != P, 0))      malloc_printerr (check_action, "corrupted double-linked list", P);    else {        FD->bk = BK;        BK->fd = FD;        if (!in_smallbin_range (P->size)            && __builtin_expect (P->fd_nextsize != NULL, 0)) {            assert (P->fd_nextsize->bk_nextsize == P);            assert (P->bk_nextsize->fd_nextsize == P);            if (FD->fd_nextsize == NULL) {                if (P->fd_nextsize == P)                  FD->fd_nextsize = FD->bk_nextsize = FD;                else {                    FD->fd_nextsize = P->fd_nextsize;                    FD->bk_nextsize = P->bk_nextsize;                    P->fd_nextsize->bk_nextsize = FD;                    P->bk_nextsize->fd_nextsize = FD;                  }              } else {                P->fd_nextsize->bk_nextsize = P->bk_nextsize;                P->bk_nextsize->fd_nextsize = P->fd_nextsize;              }          }      }}
```

## WHEN UNLINK SHOULD BE CALLED

#### (1) pass the **CHECK** of UNLINK

FD->bk == P && BK->fd == P

#### (2) prev/after chunk is marked as **free()’d**

When GLIBC free a chunk, it will going to see whether the chunk before/after is free. If it is, then the chunk before/after will be unlink()’d off its double-linked list and these two chunks merge into one chunk.

## HOW TO BYPASS CHECK

#### (1) got a address of the **PTR** to the address of &LABEL(fake chunk) ( &chunk header + word_size * 2 )

PTR(the ptr to the fake chunk LABEL)

#### Before Overflow

| PREV_SIZE(get prev LABEL here) | SIZE(lowest bit PREV_USE) |
| --- | --- |
| the user data(malloc return) | user data |
| …… | …… |
| **PREV_SIZE(get prev LABEL here)** | **SIZE(lowest bit PREV_USE)** |

#### After Overflow(along with with fake chunk make)

| PREV_SIZE(get prev LABEL here) | SIZE(lowest bit PREV_USE) |
| --- | --- |
| PREV_SIZE (faked) | SIZE (faked) |
| FD(faked)(malloc_return - word_size * 3) | BK(faked)(malloc_return - word_size * 2) |
| …… | …… |
| **PREV_SIZE (&LABEL_FREEING - &LABEL_fake)** | **SIZE(lowest bit set to 0)** |

So, we get the PTR to the LABEL of the fake chunk by **using the malloc return of previous chunk** .

#### (2) write heap to make a fake LABEL

**PREV_SIZE**: Any Value
**SIZE**: Any Value
**FD**: the address of **PTR**(mentioned above) - word_size * 3 (we need FD->bk)
**BK**: the address of **PTR**(mentioned above) - word_size * 2 (we need BK->fd)

#### (3) overwrite the chunk **FREEING**

- &LABEL(FREEING chunk) - PREV_SIZE(FREEING chunk) == &LABEL(fake chunk)
  - So, PREV_SIZE(FREEING chunk) should be the value of **&LABEL(FREEING chunk) minus &LABEL(fake chunk)**
- The lowest bit of SIZE(FREEING chunk) which **marking whether the PREV_chunk been used** as 0

## WHAT HAPPENED WHEN BAD UNLINK DONE

- The FD->bk (PTR - word_size * 3 + word_size * 3) is set as BK, which is PTR - word_size * 2
- The BK->fd (PTR - word_size * 2 + word_size * 2 is set as FD, which is PTR - word_size * 3
- So the ptr list has been destroyed, but the mem between ptrs has been **free()’d**.
- Next time we call malloc, we will get the mem and can write it easily;
