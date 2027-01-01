---
title: frida常用api备忘录
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/ctf/Android/fridaApi/fridaApi
published_at: '2025-02-25'
archived_at: '2027-01-02'
category: 08-mobile-security
tags:
- Reverse
- frida
summary: 一些frida的api备忘录这篇文章有点老了，frida 17.0.0大刀阔斧改了很多老的api，文章中的内容只对 < 17.0.0 保证准确性
license: 版权归原作者所有
content_hash: sha256:bc16162a5d6f0d1592b85af99b6f5bb7c767bdd481f2b57394a8ebbc424bdb92
---

> **原文标题**：frida常用api备忘录
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/ctf/Android/fridaApi/fridaApi>
> **发布日期**：2025-02-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-02-25Updated 2025-12-09[Reverse](/categories/Reverse/) / [Android](/categories/Reverse/Android/)13 minutes read (About 1912 words)

一些frida的api备忘录
这篇文章有点老了，frida 17.0.0大刀阔斧改了很多老的api，文章中的内容只对 < 17.0.0 保证准确性

## javascript API

### Process

#### Process.id : *number*

返回目标进程的PID

```typescript
console.log("processid = ", Process.id);
```

```mel
$ python launch.py
processid =  3819
```

#### Process.arch : *String*

返回目标进程的架构

```typescript
console.log("processArch = ", Process.arch);
```

```mel
$ python launch.py
processArch =  x64
```

**get和find系的函数建议使用get系,在查找失败时get抛出错误,而find返回NULL**
*Process.getModuleByAddress(address : ***NativePointer***)* : ***Module*** **address为实际地址**
*Process.getModuleByName(name : ***String***)* : ***Module***

根据地址或名称返回 **已加载的** 目标库(.so库)的对象(Module对象)，地址需提供原生指针

```typescript
var lib: Module = Process.getModuleByName("liba0x9.so");
var lb: Module = Process.getModuleByAddress(lib.base);
console.log("lbname = ", lb.name);
```

```vim
$ python launch.py
lbname =  liba0x9.so
```

#### Process.enumerateModules() : *Module[]*

返回所有已加载的.so库，返回内容是Module对象组成的js数组

```typescript
var ls = Process.enumerateModules();
    for (let i = 0; i < ls.length; i++) {
        console.log(ls[i].base);
        console.log(ls[i].name);
        console.log(ls[i].path);
        console.log("------");
    }
```

```asciidoc
0x768bb30ca000
libgraphicsenv.so
/system/lib64/libgraphicsenv.so
------
0x768bb6608000
libgui.so
/system/lib64/libgui.so
.....
```

### Thread

#### Thread.backtrace(context, backtracer) : *NativePointer[]*

**在java层不如直接调用android.util.log好用，主要用于追踪native层调用栈，通常加上this.context，backtracer有.FUZZY和.ACCURATE两种模式可选**
返回当前调用栈，返回类型是NativePointer组成的js数组，使用DebugSymbolfromAddress转化为可读符号

```typescript
var lib: Module = Module.load("liba0x9.so");
    console.log(lib.enumerateExports()[0].name);
    Interceptor.attach(lib.getExportByName(lib.enumerateExports()[0].name), {
        onEnter(args) {
            console.log(Thread.backtrace(this.context, Backtracer.ACCURATE).map(DebugSymbol.fromAddress).join('\n'));
        }, onLeave(retval) {
            retval.replace(1337 as any);
        },
    })
```

```x86asm
$ python launch.py
Java_com_ad2001_a0x9_MainActivity_check_1flag
0x768914fa0a2c libart.so!art_quick_generic_jni_trampoline+0xdc
0x768914f83912 libart.so!MterpHelpers+0x1f5
```

### Module

Module类本身的属性

| member | use |
| --- | --- |
| name : *String* | 库名 |
| base : *NativePointer* | 库基地址 |
| size : *number* | 库大小 |
| path : *String* | 库的绝对路径 |

#### ModuleObj.enumerateImports() : *ModuleImportDetails[]*

返回这个库的所有导入符号,类型为ModuleImportDetails组成的js数组

#### ModuleImportDetails

ModuleImportDetails类的属性

| member | use |
| --- | --- |
| type : *ModuleImportType* (function | variable) | 导入符号的类型 |
| name : *String* | 导入符号的名称 |
| module : *String* | 导入符号来自哪个文件 |
| address : *NativePointer* | 导入符号在内存中的地址(绝对地址)，用于直接调用或修改导入函数 |
| slot : *NativePointer* | 导入表中指向导入函数的指针,用于重定向导入函数 |

```typescript
var lib: Module = Module.load("liba0x9.so");
var ls = lib.enumerateImports();
console.log(ls[0].name, "from module :", ls[0].module);
```

```vim
$ python launch.py
__cxa_finalize from module : /apex/com.android.runtime/lib64/bionic/libc.so
```

#### ModuleObj.enumerateExports() : *ModuleExportDetails[]*

返回这个库的所有导出符号,类型为ModuleExportDetails组成的js数组

| member | use |
| --- | --- |
| type : *ModuleExportType* (function | variable) | 导出符号的类型 |
| name : *String* | 导出符号的名称 |
| address : *NativePointer* | 导出符号在内存中的地址(绝对地址)，用于直接调用或修改导出函数 |

#### ModuleObj.getExportByName(exportName : *String*) : *NativePointer*

根据名称返回对应导出符号的指针，是frida hook native层函数的主要方法

#### Module.load(name : *String*) : *Module*

根据名称(是的就是名称，至少vsc的frida type hint 里提示的是输入名称)返回对应native库的对象，与Process.getModuleByxxx的不同是该方法无需目标库已被加载，且使用该方法可以手动加载目标库

```typescript
var lib: Module = Module.load("libfrida0xa.so");
console.log(lib.name);
```

```vim
$ python launch.py
libfrida0xa.so
```

#### Module.ensureInitialized(name : *String*) : *void*

在目标库加载完成前阻塞程序进行

#### Module.getBaseAddress(name : *String*) : *NativePointer*

返回目标库的基地址,等同于Module.load(name).base

#### Module.getExportByName(moduleName : *String* | null, exportName : *String*) : *NativePointer*

根据库名和符号名查找对应的导出符号，库名可缺省，此时在全局对该符号进行搜索

### Memory

#### Memory.scan(address : *NativePointer*, size : *number*, pattern : *String*, callbacks : *MemoryScanCallbacks*) : *void*

这是一个异步函数，用于在内存中扫描对应的模式，address指定了起始地址，size指定了扫描的字节数
pattern是一个模式串，必须为以下任意的格式之一
1.完全匹配 “1F 13 00 2F”
2.通配符 “?F 13 00 ??” 其中?在匹配时可以是0~F中的任意一个
3.掩码 “”13 37 13 37 : 1F FF FF F1”” 后面的为掩码，掩码中为1的位表示需要匹配，为0的位则可以是任意值

#### MemoryScanCallbacks

***MemoryScanCallbacks*** 是一个结构体，定义如下

```typescript
{
    onMatch(address : NativePointer, size : number) : function  //匹配成功的回调函数，address为成功匹配的地址，size为匹配到的长度
                                                                //该函数可通过 return 'stop' 提前结束
    onError(reason : String) : function //处理错误的回调函数

    onComplete() ： function //匹配结束的回调函数
}
```

这个函数的同步版本为Memory.scanSync(address, size, pattern),返回由匹配到的address和size组成的对象的数组

#### Memory.protect(address : *NativePointer*, size : *number*, protection : *String*) : *boolean*

修改对应位置内存的权限，返回true表示操作成功，protection为形同”rwx”的字符串

#### Memory.patchCode(address : *NativePointer*, size : *number*, apply : *function*) : *void*

apply里是具体要对内存进行修改的操作，address为起始地址，size为修改区域的字节数

### NativeFunction

获取native层函数的引用

#### NativeFunction(address, returnType, argTypes[, abi])

创建方法
var func = new NativeFunction(address, returnType, argTypes[, abi])
address : *NativePointer* 函数地址
returnType : [type] 返回类型
argTypes : [types…] 参数类型

```typescript
const getFlag = new NativeFunction(getFlagPtr, ['void'], ['int', 'int']);  // 用例
```

可用类型

```vala
void
pointer
int
uint
long
ulong
char
uchar
size_t
ssize_t
float
double
int8
uint8
int16
uint16
int32
uint32
int64
uint64
bool
```

### NativeCallback

创建一个native函数回调并返回其指针，实际上就是由js层创建了一个native函数，可以传给native层
与 **NativeFunction** 的区别是 **NativeFunction** 是从native层到js层，而 **NativeCallback** 是创建自己的原生函数
创建方法
new NativeCallback(func, returnType, argTypes[, abi])
func是函数的js实现，其他和 **NativeFunction** 均相同

### Interceptor

frida最重要的模块之一，用于hook native函数，

#### Interceptor.attach( target , callbacks )

target 为 **NativePointer** ,
callback为 {onEnter: ***Function(args)*** , onLeave: ***Function (retval)*** }的经典组合
注意此处虽然大多数情况下是hook函数，但是只要访问目标地址就会触发回调，所以也可以用base+offset来跟踪特定位置的内存
**Interceptor.attach** 同样会返回一个对当前拦截器的引用，可以调用self.detach()方法解除当前拦截器
Interceptor还有一个重要的点就是他一次回调中的的onEnter和onLeave共享一个上下文，也就是 **context** ，这个context中可以根据约定的寄存器名任意读写寄存器(context.x0 context.rax … 可能IDE会飘红，但这是frida ts-gum没有为这些寄存器解析语法导致的，不影响)，同时根据共享上下文的特点还可以做一些别的操作，因为js的语法特点一个对象上可以动态挂任意属性，比如实现在一个so库加载后立刻进行hook(当然不会比.init_array早)，实现方法就是hook安卓的 **android_dlopen_ext** 方法，在onEnter的时候可以在context上挂上传入的库的名字，然后再onLeave里检测到是目标so后立刻执行hook
回调就算里面是空的也会影响性能，所以如果你有一个空的onEnter或者onLeave，直接删掉就行

```typescript
// 该拦截器在触发第6次hook后会自动解除
var cnt = 0;
    let cnthook = Interceptor.attach(lib.base.add(0x170B8), {
        onEnter: function () {
            console.log("some memory accessed");
            cnt++;
            console.log(cnt)
            if (cnt > 5) {
                cnthook.detach();
            }
        }
    })
```

TODO:
Java
XXXWriter
XXXRelocator
hexdump
rpc.exports
Timing events

## Python API

frida的python层主要负责拉起进程以及与js通信，涉及的业务逻辑并不多

### 参考链接

[Frida 官方文档](https://frida.re/docs/javascript-api/)
[Frida-Labs](https://github.com/DERE-ad2001/Frida-Labs/tree/main)

frida常用api备忘录

<https://sgsgsama.github.io/ctf/Android/fridaApi/fridaApi/>

###### Author

SGSG

###### Posted on

2025-02-25

###### Updated on

2025-12-09

###### Licensed under

#[Reverse](/tags/Reverse/)[frida](/tags/frida/)
