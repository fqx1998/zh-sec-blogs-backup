---
title: app常见的libmsaoaidsec.so绕过姿势
author: 两只羊
blog_name: twogoatの小站
blog_url: https://twogoat.github.io/
source_url: https://twogoat.github.io/2025/05/09/%E6%9F%90app%E7%9A%84libmsaoaidsec-so%E7%BB%95%E8%BF%87%E5%A7%BF%E5%8A%BF
published_at: '2025-05-09'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- Hexo Theme Redefine
- 实战
- Reverse
- 安卓
summary: 最近在学习安卓逆向的时候遇到了libmsaoaidsec.so导致无法frida注入，这里自己收集了一些绕过的方法，如有错误的地方还请各位大佬指正 hook pthread_create[原创]【安卓逆向】libmsaoaidsec.so反调试及算法逆向案例(爱库存)-Android安全-看雪-安全社区|安全招聘|ka...
license: 版权归原作者所有
content_hash: sha256:90eb198b7d6d3f4bd23701b7765a007fecbaacdbb8729849d5576adf4461ebab
---

> **原文标题**：app常见的libmsaoaidsec.so绕过姿势
> **作者 / 博客**：两只羊（[twogoatの小站](https://twogoat.github.io/)）
> **原文链接**：<https://twogoat.github.io/2025/05/09/%E6%9F%90app%E7%9A%84libmsaoaidsec-so%E7%BB%95%E8%BF%87%E5%A7%BF%E5%8A%BF>
> **发布日期**：2025-05-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在学习安卓逆向的时候遇到了libmsaoaidsec.so导致无法frida注入，这里自己收集了一些绕过的方法，如有错误的地方还请各位大佬指正

# hook pthread_create

[[原创]【安卓逆向】libmsaoaidsec.so反调试及算法逆向案例(爱库存)-Android安全-看雪-安全社区|安全招聘|kanxue.com](https://bbs.kanxue.com/thread-284816.htm)

用frida先注入一下，可以看到在输出hello之后直接被杀掉

![图片](./images/01.webp)

看看是加载了哪个so之后退出

```iseeu
function hook_dlopen() {
    Interceptor.attach(Module.findExportByName(null, "android_dlopen_ext"),
        {
            onEnter: function (args) {
                var pathptr = args[0];
                if (pathptr !== undefined && pathptr != null) {
                    var path = ptr(pathptr).readCString();
                    console.log("load " + path);
                }
            }
        }
    );
}
```

可以猜测是libmsaoaidsec.so这个so存在反frida注入

![image-20250509163624287](./images/02.webp)

关于绕过的方法网上很多，大多就是Hook pthread_create函数，然后nop掉他的创建的线程函数

```iseeu
function replace(addr) {
    Interceptor.replace(addr, new NativeCallback(function () {
        console.log(`replace ${addr}`)
    }, 'void', []));
}

function nop_64(addr) {
    Memory.protect(addr, 4 , 'rwx');
    var w = new Arm64Writer(addr);
    w.putRet();
    w.flush();
    w.dispose();
}

function hook_pthread_create(soname) {
    let replaces = [];  // 用来记录已经替换的函数偏移
    // int pthread_create(pthread_t *thread, const pthread_attr_t *attr, void *(*start_routine)(void*), void *arg);
    let pthread_create = Module.findExportByName(null, "pthread_create");
    if (!pthread_create) {
        console.log("pthread_create not found in libc.so");
        return;
    }

    Interceptor.attach(pthread_create, {
        onEnter: function (args) {
            //console.log("hooking pthread_create ", pthread_create)
            let start_routine = args[2];
            //console.log(start_routine)
            let libmsaoaidsec = Process.findModuleByAddress(start_routine);
            if (libmsaoaidsec && libmsaoaidsec.name === soname) {
                if (!replaces.includes(start_routine.toString())) {
                    let libmsaoaidsec_addr = libmsaoaidsec.base;
                    let func_offset = start_routine.sub(libmsaoaidsec_addr);
                    console.log("The thread function offset address in libmsaoaidsec.so(" + libmsaoaidsec_addr + ") is " + func_offset);
                    console.log("replace: " + func_offset);
                    //replaces.push(start_routine.toString());
                    //nop_64(start_routine)
                }
            }
        }
    });
}
setImmediate(hook_pthread_create, "libmsaoaidsec.so")
```

成功命中了，但是nop掉这三处之后app不知道为什么就卡死了

![image-20250509170859269](./images/03.webp)

# hook clone

这里我又找到了更底层的clone函数创建线程检测方法

[[分享]某邦企业壳frida检测绕过-Android安全-看雪-安全社区|安全招聘|kanxue.com](https://bbs.kanxue.com/thread-285932.htm)

![img](./images/04.webp)

```iseeu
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
                console.log("===============>", so_name, addr,offset, offset.toString(16));
            }
        },
        onLeave: function(retval) {

        }
    });

}

setImmediate(hook_clone, "libmsaoaidsec.so")
```

这样也能成功获取到线程函数的地址

![image-20250509165630393](./images/05.webp)

# hook strstr

[[原创] frida常用检测点及其原理–一把梭方案-Android安全-看雪-安全社区|安全招聘|kanxue.com](https://bbs.kanxue.com/thread-278145-1.htm#msg_header_h2_6)

我们不妨进入这几个线程函数，来看看到底做了些什么

![image-20250509174257945](./images/06.webp)

![image-20250509174129367](./images/07.webp)

可以推测，就是open了一些系统文件，然后fgets获取其信息，再进行ststsr的关键点检测

```iseeu
function hook_pthread_create(soname) {
    var pt_strstr = Module.findExportByName("libc.so", 'strstr');
    var pt_strcmp = Module.findExportByName("libc.so", 'strcmp');

    Interceptor.attach(pt_strstr, {
        onEnter: function (args) {
            var str1 = args[0].readCString();
            var str2 = args[1].readCString();
            if (
                str2.indexOf("REJECT") !== -1 ||
                str2.indexOf("tmp") !== -1 ||
                str2.indexOf("frida") !== -1 ||
                str2.indexOf("gum-js-loop") !== -1 ||
                str2.indexOf("gmain") !== -1 ||
                str2.indexOf("linjector") !== -1
            ) {
                //console.log("strstr-->", str1, str2);
                this.hook = true;
            }
        }, onLeave: function (retval) {
            if (this.hook) {
                retval.replace(0);
            }
        }
    });

    Interceptor.attach(pt_strcmp, {
        onEnter: function (args) {
            var str1 = args[0].readCString();
            var str2 = args[1].readCString();
            if (
                str2.indexOf("REJECT") !== -1 ||
                str2.indexOf("tmp") !== -1 ||
                str2.indexOf("frida") !== -1 ||
                str2.indexOf("gum-js-loop") !== -1 ||
                str2.indexOf("gmain") !== -1 ||
                str2.indexOf("linjector") !== -1
            ) {
                //console.log("strcmp-->", str1, str2);
                this.hook = true;
            }
        }, onLeave: function (retval) {
            if (this.hook) {
                retval.replace(0);
            }
        }
    })
}
setImmediate(hook_pthread_create, "libmsaoaidsec.so")
```

直接对这些检测点的结果返回false, 同样可以绕过

![image-20250509174520356](./images/08.webp)

# 魔改Frida -> rusda

<https://github.com/taisuii/rusda>

frida和frida-tools使用官方源即可，然后在手机上使用release的rusda-server-android-arm64，无需手动编译

使用rusda后发现居然直接绕过了

![image-20250509171817811](./images/09.webp)
