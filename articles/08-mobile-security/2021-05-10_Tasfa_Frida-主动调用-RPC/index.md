---
title: Frida-主动调用(RPC)
author: Tasfa
blog_name: Tasfa's World!
blog_url: https://www.tasfa.cn/
source_url: https://www.tasfa.cn/2021/05/10/Frida-%E4%B8%BB%E5%8A%A8%E8%B0%83%E7%94%A8-RPC
published_at: '2021-05-10'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- Frida
summary: 概述此Post讲述如何利用Frida主动调用Java函数以及Native函数。 Context获取 类新构造 Native指针构造 …
license: 版权归原作者所有
content_hash: sha256:b188dae6d52788bf431e7a96159e066ee5e9cd24d25f610d7162965d49fa6b95
---

> **原文标题**：Frida-主动调用(RPC)
> **作者 / 博客**：Tasfa（[Tasfa's World!](https://www.tasfa.cn/)）
> **原文链接**：<https://www.tasfa.cn/2021/05/10/Frida-%E4%B8%BB%E5%8A%A8%E8%B0%83%E7%94%A8-RPC>
> **发布日期**：2021-05-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 概述

此Post讲述如何利用Frida主动调用Java函数以及Native函数。

- Context获取
- 类新构造
- Native指针构造
- …

### Frida主动调用Java函数

js脚本:

```javascript
rpc.exports = {
    myfunc: function(queryId){
        Java.perform(function(){
            try{
                var currentApplication = Java.use('android.app.ActivityThread').currentApplication();
                var context = currentApplication.getApplicationContext();

                var classJq = Java.use("a.b.c.jq");
                var objJq = classJq.a(context,"param");

                var HashSet = Java.use("java.util.HashSet");
                var idSet = HashSet.$new();

                var Integer = Java.use("java.lang.Integer");
                idSet.add(Integer.valueOf(queryId));
            }catch(e){
                console.log(e)
            }
        });
    }
}
```

py脚本

```python
#coding:utf-8

import time,os
import frida

def adb_forward():
    os.system("adb forward tcp:27042 tcp:27042")
    os.system("adb forward tcp:27043 tcp:27043")

def my_message_handler(message, payload):
    print(message)
    print(payload)

adb_forward()
rdev = frida.get_remote_device()
session = rdev.attach("com.xxx.xx")

with open("rpcCall.js") as f:
    script = session.create_script(f.read())
script.on("message", my_message_handler)
script.load()

idList = [1234]
idList.sort()

for idx in idList:
    rel = script.exports.myfunc(idx)
```

### frida主动调用Native函数

待解决
