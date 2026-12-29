---
title: 从JS源码层面看node启动过程
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2021/11/%E4%BB%8EJS%E6%BA%90%E7%A0%81%E5%B1%82%E9%9D%A2%E7%9C%8Bnode%E5%90%AF%E5%8A%A8%E8%BF%87%E7%A8%8B
published_at: '2021-11-20'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- node
summary: 为什么要写“从JS源码层面”呢，因为众所周知，node是由C++赋予了其控制操作系统的能力，因此node服务本身自然也是从C++层面开始启动，但本文目前暂不涉及C++相关内容，仅从JS代码层面来看下node服务的启动过程。主要是为了弄清主模块的加载、require导入模块的加载
  以及preload模块的加载过程。三个文...
license: 版权归原作者所有
content_hash: sha256:e29928fc926ffd6b9e138faacdfdf2580ce333814136d33ff727f2b33724d782
---

> **原文标题**：从JS源码层面看node启动过程
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2021/11/%E4%BB%8EJS%E6%BA%90%E7%A0%81%E5%B1%82%E9%9D%A2%E7%9C%8Bnode%E5%90%AF%E5%8A%A8%E8%BF%87%E7%A8%8B>
> **发布日期**：2021-11-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

为什么要写“从JS源码层面”呢，因为众所周知，node是由C++赋予了其控制操作系统的能力，因此node服务本身自然也是从C++层面开始启动，但本文目前暂不涉及C++相关内容，仅从JS代码层面来看下node服务的启动过程。主要是为了弄清主模块的加载、require导入模块的加载 以及preload模块的加载过程。三个文件的代码如下。

```javascript
// index.js
require("./load")
console.log("hello world")

// load.js
console.log("load")

// preload.js
console.log("preload")
```

通过`node -r ./preload ./index.js`即可得到如下输出

```javascript
preload
load
hello world
```

一个比较直观的感受就是先加载的preload模块，然后在加载index.js时加载了load.js，最后执行完index.js。本文的测试以及调试的node源码版本均为`v12.13.0`

# 启动过程

## runMain

故事的开始从`internal/main/run_main_module.js`文件开始

可以看到最开始先执行了`prepareMainThreadExecution`这个函数，做一些主线程的启动前的准备工作，其实preload模块的加载也在其中，但目前先按下不表，先分析主模块的加载过程，后面再来看这个preload模块的加载。

![](./images/01.webp)

然后就是加载`internal/modules/cjs/loader`模块，这里主要是CJSModule的模块加载过程，高版本的node可以支持CommonJS和ESModule两种不同的语法类型，默认是选用CommonJS

![](./images/02.webp)

`require('internal/modules/cjs/loader')`模块中也执行了一部分代码，主要是一些Module类的初始化工作，以及一些函数定义，这里就先不细讲，主要来看下后面`runMain`函数中的内容。

![](./images/03.webp)

一开始是一些实验性模块的判断，对应`--experimental-modules`参数，用于开启一些特性

![](./images/04.webp)

然后就是进入`Module._load`函数，这是一个递归函数，三个参数分别代表要加载的文件名、caller和是否是main文件。

其作用引用下注释中的话便比较容易懂了

> Check the cache for the requested file.
>
> 1. If a module already exists in the cache: return its exports object.
> 2. If the module is native: call `NativeModule.prototype.compileForPublicLoader()` and return the exports.
> 3. Otherwise, create a new module for the file and save it to the cache.
>    Then have it load the file contents before returning its exports
>    object.

就是如果Module的cache中已经存在对应的要加载的文件，则直接return exports对象。

```javascript
const filename = Module._resolveFilename(request, parent, isMain);

const cachedModule = Module._cache[filename];
if (cachedModule !== undefined) {
  updateChildren(parent, cachedModule, true);
  return cachedModule.exports;
}
```

如果模块是一个native模块，则调用`NativeModule.prototype.compileForPublicLoader()` 然后返回其exports。

```javascript
const mod = loadNativeModule(filename, request, experimentalModules);
if (mod && mod.canBeRequiredByUsers) return mod.exports;
```

如果都不是，则就是正经首次加载模块的过程

如果main模块，则设置process.mainModule为当前模块名，并且设置module.id为`.`

```javascript
if (isMain) {
    process.mainModule = module;
    module.id = '.';
}
```

然后会将module放入`Module._cache`中，并且在`relativeResolveCache`中缓存对应的文件名，并且如果最后load模块失败时会从缓存中删除对应的cache，从而保证了文件加载时不会产生无限递归的加载。

![](./images/05.webp)

然后就是核心的`module.load`方法，根据文件名后缀调用不同的加载器

![](./images/06.webp)

可以看到默认支持如下四个文件类型，这里主要来看下正常的`.js`的加载器

![](./images/07.webp)

前面是一些future模块的特性，可以先跳过，然后就是读取文件内容，去掉BOM头，调用`module._compile`进行编译

![](./images/08.webp)

根据`Module.prototype._compile`的注释可以看出，我们编写的node代码会在一个对应的scope或者沙箱中运行，并且向其中暴露一些变量，如`require`、`module`、`exports`，我们也能知道这就是node中默认提供的一些内置函数。

> Run the file contents in the correct scope or sandbox. Expose the correct helper variables (require, module, exports) to the file. Returns exception, if any.

前面是一些`stripShebang`和处理cache sourcemap相关的逻辑，可以先跳过。

如果是patched模式，则通过`vm.runInThisContext`在沙箱中运行代码。

![](./images/09.webp)

默认情况会进入else分支，则会创建一个函数，可以看到几个熟悉的内置变量名`exports`、`require`、`module`、`__filename`、`__dirname`。

![](./images/10.webp)

可以先不用管函数的具体生成方式，直接来看下生成的函数，即可知道其作用

```javascript
function (exports, require, module, __filename, __dirname) {
    require("./load")
    console.log("hello world")
}
```

可以看到其实做的仅是将我们的代码被被套入到了一个函数中，这也是node的js代码的实际运行方式。

然后其实就是获取到要传入这几个变量，调用这个生成的函数即可。`dirname`和`filename`就是对应的文件名没什么好说的，`require`变量默认情况就是`module.require`方法，exports和和module则分别就是`this.exports`和`this`了。

![](./images/11.webp)

然后调用这个`compiledWrapper.call`就会执行我们编写的js文件了。

## require module

然后我们的`index.js`中调用了`require("./load")`，之前说过，默认情况下require其实就是module.require函数。

简单的校验下传入的id，然后记录下require的深度，就会继续调用`Module._load`函数

![](./images/12.webp)

但是这回的区别在于传入的函数，parent原本为null，如今则是caller的模块，isMain也设置为了false。

这里parent为true与之前不同的便是这个缓存的机制，但其实也类似，便是如果`Module._cache`中存在了对应缓存则直接返回，否则和之前和load的逻辑一致，然后调用`.js`加载器，最后将源文件封装成一个`compiledWrapper`并执行。

![](./images/13.webp)

然后当还有require没加载过的模块时便会这样一致递归加载，直到当前模块所递归引用到的所有模块都加载完成之后依次退出，最后就完成了整个node文件的启动过程。

这整个过程都是同步的，后面执行的代码则是注册在事件循环中函数了。

## preload

preload的加载过程则是在一开始的`run_main_module`的`prepareMainThreadExecution`中

其中做了许多init的东西，例如熟悉的inspector、自定义异常堆栈处理、CJS和EMS的模块初始化等，这里就不展开讲了。

然后就是`loadPreloadModules`函数的处理，根据`-r`参数的值，预处理对应的模块

![](./images/14.webp)

然后就到了`Module._preloadModules`模块中，需要注意的就是这里会设置parent为`internal/preload`module，然后依次for循环`-r`参数的文件列表，进行require加载。

![](./images/15.webp)

后面的过程就是`Module.prototype.require`和之前require模块的过程一样了。

这样我们就可以通过preload机制在主程序运行前进行一些预加载的处理机制。

# References

- <https://nodejs.org/api/modules.html#the-module-wrapper>
- <https://github.com/DavidCai1993/my-blog/issues/26?spm=a2c6h.12873639.0.0.5bf53975O9LSK5>

---

- [← Previous Post](/2022/04/CVE-2022-22965-SpringFramework-漏洞分析/ "CVE-2022-22965 SpringFramework 漏洞分析")
- [Next Post →](/2021/06/runc容器逃逸漏洞分析（CVE-2021-30465）/ "runc容器逃逸漏洞分析（CVE-2021-30465）")

##### [FEATURED TAGS](/tags/)

[node](/tags/#node "node")

---

##### FRIENDS

- [mt](//98587329.github.io)
- [FAtwAER](//www.cflowerth.com)
- [lufei](//lufe1.cn)
- [gd](//0x3f97.github.io)
- [4dmin$5](http://www.lsafe.org)
- [theKingOfNight](http://www.thekingofnight.com/)
- [Hpdoger](http://www.thekingofnight.com/)
- [七月火](//mochazz.github.io/)
- [蒙尘](https://mengsec.com/)
- [Patrilic](https://patrilic.top/)
- [threedr3am](https://threedr3am.github.io/)
- [Ruilin](http://rui0.cn/)
- [zgao](https://zgao.top/)
- [zfjsec](https://www.zfjsec.com/)
