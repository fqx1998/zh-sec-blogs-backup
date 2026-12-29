---
title: 2024venomvtf wp+学习
author: AsaL1n
blog_name: A day in AsaL1n
blog_url: https://asal1n.github.io/
source_url: https://asal1n.github.io/2024/03/18/2024venomctf
published_at: '2024-03-17'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 2024venomvtf wp+学习old.js源码如下 12345678910111213141516171819202122232425262728293031323334353637383940414243const express
  = require('express')const fs = require('...
license: 版权归原作者所有
content_hash: sha256:9757bcf01f56d9fc6a5c9c0e9f6d415fd0e5138e39142a16b186747ba08e020c
---

> **原文标题**：2024venomvtf wp+学习
> **作者 / 博客**：AsaL1n（[A day in AsaL1n](https://asal1n.github.io/)）
> **原文链接**：<https://asal1n.github.io/2024/03/18/2024venomctf>
> **发布日期**：2024-03-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## old.js

源码如下

```js
const express = require('express')
const fs = require('fs')
var bodyParser = require('body-parser');
const app = express()
app.use(bodyParser.urlencoded({
    extended: true
}));
app.use(bodyParser.json());

app.post('/plz', (req, res) => {

    venom = req.body.venom

    if (Object.keys(venom).length < 3 && venom.welcome == 159753) {
        try {
            if(venom.hasOwnProperty("text")){
                res.send(venom.text)
            }else{
                res.send("no text detected")
            }
        } catch {
            if (venom.text=="flag") {
                res.send("payload_is_work")//稍稍修改，原来是打印flag

            } else {
                res.end("Nothing here!")
            }
        }
    } else {
        res.end("happy game");
    }
})

app.get('/',
function(req, res, next) {
    res.send('<title>oldjs</title><a>Hack me plz</a><br><form action="/plz" method="POST">text:<input type="text" name="venom[text]" value="ezjs"><input type="submit" value="Hack"></form>  ');
});

app.listen(80, () => {
  console.log("listening at port 80")
})
```

没啥思路,npm audit一下看看有没有组件的漏洞

![image-20240318194914097](./images/01.webp)

可以看到这里qs存在漏洞

[qs vulnerable to Prototype Pollution · CVE-2022-24999 · GitHub Advisory Database](https://github.com/advisories/GHSA-hrpp-h998-j3pp)

存在原型链污染

[n8tz/CVE-2022-24999: “qs” prototype poisoning vulnerability ( CVE-2022-24999 ) (github.com)](https://github.com/n8tz/CVE-2022-24999)

这里想要获取flag需要满足如下条件

首先venom的内的属性数量少于三个，然后要求welcome的值等于159753，text值为flag 就能读取flag

显然我们可以这样

> venom内三个属性 welcome和text的值固定，hasOwnProperty给他一个值，使得触发hasOwnProperty(“text”)的时候报错抛出

但是限制了属性的长度是< 3

我们可以通过污染venom的父类对象的属性，给他污染一个text，使得子类成员只有两个值，寻找text的值的时候从父类获取

```
venom[__proto__][text]=flag&venom[hasOwnProperty]=Jay17&venom[welcome]=159753
```

简单的调试一下就可以看到

![image-20240318211055796](./images/02.webp)

污染了他的父类，获取的时候获取到了相关的属性

## 分析

网上没找到相关的文章，自己分析看看贴一下[源码](https://github.com/ljharb/qs/commit/ba24e74dd17931f825adb52f5633e48293b584e1)

qs库是把一个字符串转换成一个对象，或者把一个对象转换成一个字符串的库

qs可以使用parseObject方法，将一个字符串转换成一个对象

在本题中，我们如果传递的参数是一个字符串

```
venom[__proto__][text]=flag&venom[hasOwnProperty]=Jay17&venom[welcome]=159753
```

qs就会自动调用，处理这个，解析成一个object

看一下这个方法

```js
var parseObject = function parseObject(chain, val, options) {
    if (!chain.length) {
        return val;
    }
    var root = chain.shift();
    var obj;
    if (root === '[]' && options.parseArrays) {
        obj = [];
        obj = obj.concat(parseObject(chain, val, options));
    } else {
        obj = options.plainObjects ? Object.create(null) : {};
        var cleanRoot = root.charAt(0) === '[' && root.charAt(root.length - 1) === ']' ? root.slice(1, -1) : root;
        var index = parseInt(cleanRoot, 10);
        if (!options.parseArrays && cleanRoot === '') {
            obj = { 0: val };
        } else if (
            !isNaN(index)
            && root !== cleanRoot
            && String(index) === cleanRoot
            && index >= 0
            && (options.parseArrays && index <= options.arrayLimit)
        ) {
            obj = [];
            obj[index] = parseObject(chain, val, options);
        } else {
            obj[cleanRoot] = parseObject(chain, val, options);
        }
    }
```

主要的过程就是将chain中的数组取出来，通过递归，将每一个键值和属性取出来，构造成一个对象

注意到修改后的函数里面加了一句特判

![image-20240318214539233](./images/03.webp)

如果没有这句特判

__proto__会被作为一个键值塞入到构造的对象中，解析这个对象的时候就会造成原型链污染
