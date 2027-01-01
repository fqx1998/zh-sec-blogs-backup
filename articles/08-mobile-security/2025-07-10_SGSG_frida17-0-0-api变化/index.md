---
title: frida17.0.0 api变化
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/ctf/Android/fridaApi/frida17Fix
published_at: '2025-07-10'
archived_at: '2027-01-02'
category: 08-mobile-security
tags:
- Reverse
- frida
summary: 前段时间发现新装的frida ts type-hint突然不能提示Java类了，去frida.re上查了发现frida17.0.0改了很多Api，还把一些Api迁移到了独立的模块里，开一篇文章记录一下
license: 版权归原作者所有
content_hash: sha256:de9df6ab4feb68e004fe21b134e4723396e6acf7dd472b98af36364346f3f82c
---

> **原文标题**：frida17.0.0 api变化
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/ctf/Android/fridaApi/frida17Fix>
> **发布日期**：2025-07-10 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-07-10Updated 2025-12-09[Reverse](/categories/Reverse/) / [Android](/categories/Reverse/Android/)4 minutes read (About 581 words)

前段时间发现新装的frida ts type-hint突然不能提示Java类了，去frida.re上查了发现frida17.0.0改了很多Api，还把一些Api迁移到了独立的模块里，开一篇文章记录一下

### 获取类型补全

frida17新加了一个`frida-pm`包管理器，归在frida-tools这个python包下，运行`frida-pm search`就可以查目前可以下载哪些包

![](./images/01.webp)

Java类的就是全部移到`frida-java-bridge`中了,运行`frida-pm install frida-java-bridge`安装对应包后在ts中导入即可

```ts
import Java from "frida-java-bridge"
Java.perform(() => {
    console.log("test");
});
```

frida17同时添加了`frida-compile`这个工具，用于将ts转换为js，算是官方提供的支持，运行`frida-compile your_script.ts -o your_script.js`即可，输出产物和`tsc`输出的还是有很大不同的，把很多依赖也静态加载到产物里了

### 其他变化

这部分内容基本摘自 <https://frida.re/news/> 只列举一些比较重要的变化

#### 异步

终于有人发现enumerate系列的异步函数没啥软用了，现在enumerateXXX不再有Sync和非Sync的区别，只有同步的版本，下面这个摘自 frida.re 的例子就是新版本使用枚举函数(讲道理这样感觉正常多了)

```ts
for (const module of Process.enumerateModules()) {
  console.log(module.name);
}
```

#### 内存读写

现在内存读写被规范为只能在包装的指针上调用读写方法(ptr)，然后支持了链式调用(也看起来正常多了)

```ts
const playerHealthLocation = ptr('0x1234');
const playerHealth = playerHealthLocation.readU32();
playerHealthLocation.writeU32(100);
```

```ts
const playerData = ptr('0x1234');
playerData
    .add(4).writeU32(13)
    .add(4).writeU16(37)
    .add(2).writeU16(42)
    ;
```

#### 模块(Module) API

原先通过模块获取符号又很多种写法，现在重新规范了相关的api
`Module.getSymbolByName("libc.so","open")`正式被删除了
现在使用`Module.getGlobalExportByName('open')`
看起来好像也正常多了
然后现在从指定模块种获取相关信息需要先调用`Process.getModuleByName`获取模块对象，然后再调用相关方法

```ts
const libc = Process.getModuleByName('libc.so');
const openImpl = libc.getExportByName('open');
const readImpl = libc.getExportByName('read');
```

事实上这种路径在老版本也适用，只是新版本删除了其他的路径，精简了api

frida17.0.0 api变化

<https://sgsgsama.github.io/ctf/Android/fridaApi/frida17Fix/>

###### Author

SGSG

###### Posted on

2025-07-10

###### Updated on

2025-12-09

###### Licensed under

#[Reverse](/tags/Reverse/)[frida](/tags/frida/)
