---
title: Square CTF 2023-There Is A bug
author: 3zureus
blog_name: 3zureusの小屋
blog_url: https://azureussimu.github.io/
source_url: https://azureussimu.github.io/2023/12/11/SquareCTF2023-ThereIsAbug
published_at: '2023-12-11'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- CTF
- Frida
summary: 唉，我是sb
license: 版权归原作者所有
content_hash: sha256:a03ab2bfb8fc140a9ba0b48fbfa829d6222b4d248de8a7348abbcc0dd2bcdc37
---

> **原文标题**：Square CTF 2023-There Is A bug
> **作者 / 博客**：3zureus（[3zureusの小屋](https://azureussimu.github.io/)）
> **原文链接**：<https://azureussimu.github.io/2023/12/11/SquareCTF2023-ThereIsAbug>
> **发布日期**：2023-12-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

唉，主动调用往往只需要最朴素的方法：

![1702305271114](./images/01.webp)

1702305271114

context是上下文啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊啊

frida：

```js
Java.perform(function () {
    var MainActivity = Java.use('com.example.authenticator.MainActivity');

    MainActivity.onCreate.implementation = function () {
        // 调用原始的onCreate方法
        this.onCreate.apply(this, arguments);

        // 获取ActivityMainBinding实例
        var binding = this.binding.value;
        var tvInstance = binding.sampleText.value;
        var etInstance = binding.editTextTextPassword.value;
        var sharedPreferences = this.getSharedPreferences.overload('java.lang.String', 'int').call(this, 'file.txt', 0);

        var result = this.getFlag(tvInstance, etInstance, this, sharedPreferences);

        console.log('getFlag result:', result);
    };
});
```
