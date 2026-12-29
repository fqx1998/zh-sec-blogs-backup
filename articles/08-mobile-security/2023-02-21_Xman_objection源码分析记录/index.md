---
title: objection源码分析记录
author: Xman
blog_name: Xman
blog_url: https://xiananren.github.io/
source_url: https://xiananren.github.io/2023/02/21/%E5%88%86%E6%9E%90%E7%AC%94%E8%AE%B0
published_at: '2023-02-21'
archived_at: '2026-12-29'
category: 08-mobile-security
tags: []
summary: 对神器objection的分析，学习一下frida的代码写法和大佬的思路 下方的大标题是objection的目录信息 androidliblibjava.tswarpJavaPerform(包装perform)123456789101112131415//
  all Java calls need to be wrapp...
license: 版权归原作者所有
content_hash: sha256:28cb8ade1230d979c06184cb3fce78c9b7e00d8893e8422c34225f468d21c524
---

> **原文标题**：objection源码分析记录
> **作者 / 博客**：Xman（[Xman](https://xiananren.github.io/)）
> **原文链接**：<https://xiananren.github.io/2023/02/21/%E5%88%86%E6%9E%90%E7%AC%94%E8%AE%B0>
> **发布日期**：2023-02-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

对神器objection的分析，学习一下frida的代码写法和大佬的思路

下方的大标题是objection的目录信息

# android

## lib

### libjava.ts

#### warpJavaPerform(包装perform)

```js
// all Java calls need to be wrapped in a Java.perform().
// this helper just wraps that into a Promise that the
// rpc export will sniff and resolve before returning
// the result when its ready.
export const wrapJavaPerform = (fn: any): Promise<any> => {
  return new Promise((resolve, reject) => {
    Java.perform(() => {
      try {
        resolve(fn());
      } catch (e) {
        reject(e);
      }
    });
  });
};
```

可以看到这里用Promise对Perform进行了包装。返回值是new了一个新的Promise，俩参数分别是作为异步的成功或者失败的分支。如果perform操作成功就会调用resolve来异步的执行fn()函数，如果发生了异常就会调用reject来捕获这个异常。所以这个包装实际上就是普通的perform执行，只不过加上了异步和异步捕获异常

此处的Promise是Javascript的异步编程里的知识点。JavaScript学习笔记里面写了

#### getApplicationContext(获取应用的上下文)

```js
export const getApplicationContext = (): any => {
  const ActivityThread = Java.use("android.app.ActivityThread");
  const currentApplication = ActivityThread.currentApplication();

  return currentApplication.getApplicationContext();
};
```

可以看到这里用到了Java的android.app.ActivityThread类，调用该类的currentApplication方法来获得当前的应用，然后用当前应用的方法getApplicationContext来获取上下文

#### R(和apk的R.id差不多)

```js
export const R = (name: string, type: string): any => {
  const context = getApplicationContext();
  // https://github.com/bitpay/android-sdk/issues/14#issue-202495610
  return context.getResources().getIdentifier(name, type, context.getPackageName());
};
```

模仿apk的R.id，首先获取一下应用的上下文，然后返回当前资源对应的标识符

![image-20230121002712772](./images/01.webp)

如图，getIdentifier是返回给定资源名字的标识符。和apk的通过资源的id找对应资源的操作差不多

未完待续。。
