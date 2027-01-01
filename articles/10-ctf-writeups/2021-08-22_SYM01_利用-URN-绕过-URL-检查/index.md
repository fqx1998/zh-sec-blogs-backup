---
title: 利用 URN 绕过 URL 检查
author: SYM01
blog_name: SYM01
blog_url: https://sym01.com/
source_url: https://sym01.com/posts/2021/bypassing-url-check-via-urn
published_at: '2021-08-22'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- Bypass
- Javascript
summary: 0x00 前言 最近痴迷于看 RFC 及各类规范文档，从中发现一些有趣的利用。刚好前段时间发现了一处有趣的特性，成功绕过了某个知名站点的 XSS 防御，最终执行 XSS 攻击。本来以为只是一个小 trick，后来被某偶像拿来出了道
  CTF 题目，觉得有必要分享一下。 0x01 一个真实 case 及其绕过 几个月前发现...
license: 版权归原作者所有
content_hash: sha256:5d7b71a59ba678b33838e85e0a844fc217ac636e2e691af6e437ca2acc3825b9
---

> **原文标题**：利用 URN 绕过 URL 检查
> **作者 / 博客**：SYM01（[SYM01](https://sym01.com/)）
> **原文链接**：<https://sym01.com/posts/2021/bypassing-url-check-via-urn>
> **发布日期**：2021-08-22 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 前言

最近痴迷于看 RFC 及各类规范文档，从中发现一些有趣的利用。刚好前段时间发现了一处有趣的特性，成功绕过了某个知名站点的 XSS 防御，最终执行 XSS 攻击。本来以为只是一个小 trick，后来被某偶像拿来出了道 CTF 题目，觉得有必要分享一下。

## 0x01 一个真实 case 及其绕过

几个月前发现某网站上有类似于下面的逻辑，会从 URL 中取 `next` 参数的值，并解析出 `pathname` 部分，执行跳转。

```js
    const getParam = (key) => {
      return new URL(location).searchParams.get(key)
    }

    const nextURL = getParam('next')
    if (nextURL) {
      const u = new URL(nextURL)
      location.href = "" + u.pathname
    }
```

老司机应当可以发现，如果 `u.pathname` 能够以 `javascript:` 开头，那么就可以执行 XSS 攻击了。然而，pathname 会多带一个 ‘/’ ，导致利用失败，无法 XSS。

![](./images/01.webp)

爱折腾的人怎么会止步于此呢，这个问题的突破点在于 `new URL(M).pathname` 。根据[规范](https://url.spec.whatwg.org/#dom-url-pathname)，如果`cannot-be-a-base-URL` 为 `true`，那么 `pathname` 等价于 `path[0]`。

![](./images/02.webp)

刚好规范中就给出了满足这类条件的 case，如下图所示

![](./images/03.webp)

因此，只要构造 `?next=urn:javascript:alert(location.origin)` 即可绕过改限制并执行 XSS 攻击。

![](./images/04.webp)

## 0x02 举一反三

经偶像指点，发现除了使用 URN 协议外，任意符合格式的 URI 都可以利用，如下所示。

```js
new URL('a:javascript:alert(1)').pathname
```

## 0x03 总结

1. 规范、RFC 中有许多非常有趣的特性，没准可以拿来做一些绕过
2. 偶像🐂🍺
