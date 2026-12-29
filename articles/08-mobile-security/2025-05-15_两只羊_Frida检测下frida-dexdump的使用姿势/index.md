---
title: Frida检测下frida-dexdump的使用姿势
author: 两只羊
blog_name: twogoatの小站
blog_url: https://twogoat.github.io/
source_url: https://twogoat.github.io/2025/05/15/Frida%E6%A3%80%E6%B5%8B%E4%B8%8Bfrida-dexdump%E7%9A%84%E4%BD%BF%E7%94%A8%E5%A7%BF%E5%8A%BF
published_at: '2025-05-15'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- Hexo Theme Redefine
- 实战
- Reverse
- 安卓
summary: 最近在逆向某app的时候，碰到了360加固，我这个刚入门的萌新只会frida-dexdump 一把梭下去直接报错了 看看加载了哪个so，发现是经典的libmsaoaidsec.so多线程反调 直接hook clone绕过 1234567891011121314151617181920212223242526272829...
license: 版权归原作者所有
content_hash: sha256:add3fbefd5ae2ad89d2954a5b533bedc45b3876f5a9b9ee9ce1646bfea0e9833
---

> **原文标题**：Frida检测下frida-dexdump的使用姿势
> **作者 / 博客**：两只羊（[twogoatの小站](https://twogoat.github.io/)）
> **原文链接**：<https://twogoat.github.io/2025/05/15/Frida%E6%A3%80%E6%B5%8B%E4%B8%8Bfrida-dexdump%E7%9A%84%E4%BD%BF%E7%94%A8%E5%A7%BF%E5%8A%BF>
> **发布日期**：2025-05-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在逆向某app的时候，碰到了360加固，我这个刚入门的萌新只会frida-dexdump

![image-20250515163428645](./images/01.webp)

一把梭下去直接报错了

![image-20250515163530965](./images/02.webp)

看看加载了哪个so，发现是经典的libmsaoaidsec.so多线程反调

![image-20250515164103977](./images/03.webp)

直接hook clone绕过

```iseeu
function nop_64(addr) {
    Memory.protect(addr, 4 , 'rwx');
    var w = new Arm64Writer(addr);
    w.putRet();
    w.flush();
    w.dispose();
}

function hook_clone(soname)
{
    var clone = Module.findExportByName('libc.so', 'clone');
    Interceptor.attach(clone, {
        onEnter: function(args) {
            // args[3] 子线程的栈地址。如果这个值为 0，可能意味着没有指定栈地址
            if(args[3] != 0){
                var addr = args[3].add(96).readPointer()
                var so_name = Process.findModuleByAddress(addr).name;
                var so_base = Module.getBaseAddress(so_name);
                var offset = (addr - so_base);
                //console.log("===============>", so_name, addr,offset, offset.toString(16));
                if(so_name.indexOf(soname) >= 0) {
                    console.log("===============>", so_name, addr,offset, offset.toString(16));
                    nop_64(addr)
                }
            }
        },
        onLeave: function(retval) {

        }
    });

}

setImmediate(hook_clone, "libmsaoaidsec.so")
```

![image-20250515164337223](./images/04.webp)

已经成功绕过frida检测了，那么问题来了，要怎么配合frida-dexdump的使用呢

下载一份frida-dexdump的源码，将上面的代码添加到agent.js，然后导出为rpc函数

![image-20250515164520728](./images/05.webp)

然后在sleep开始前调用该函数

![image-20250515164715556](./images/06.webp)

现在就可以成功dump到东西了

![image-20250515165311357](./images/07.webp)
