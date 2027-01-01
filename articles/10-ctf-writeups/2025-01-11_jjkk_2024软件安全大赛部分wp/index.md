---
title: 2024软件安全大赛部分wp
author: jjkk
blog_name: jjkk逆之作坊
blog_url: https://jjkk999.github.io/
source_url: https://jjkk999.github.io/2025/01/11/nationalsoftware
published_at: '2025-01-11'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- wp
summary: 全国软件安全大赛赛后复盘dontyousee基本题，记录一个小技巧 改下跳转ida就识别出来了 但是调试过程中，得看着别改变文件本来的运行规律 happylock复盘 看一眼mainactivity,没啥，去看Utils 有个enc,
  123456789101112131415public class PatternL...
license: 版权归原作者所有
content_hash: sha256:7ad9abee8cf54f5afc2e20a971ed1a9f794277fdcd1082c99d6860028d9a133e
---

> **原文标题**：2024软件安全大赛部分wp
> **作者 / 博客**：jjkk（[jjkk逆之作坊](https://jjkk999.github.io/)）
> **原文链接**：<https://jjkk999.github.io/2025/01/11/nationalsoftware>
> **发布日期**：2025-01-11 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 全国软件安全大赛赛后复盘

## dontyousee

基本题，记录一个小技巧

![1.1](./images/01.webp)

改下跳转ida就识别出来了

![1.2](./images/02.webp)

但是调试过程中，得看着别改变文件本来的运行规律

## happylock

复盘

看一眼mainactivity,没啥，去看Utils

有个enc,

```js
public class PatternLockUtils {
    private static final String MD5;
    private static final String SHA1;
    private static final String UTF8;

    private PatternLockUtils() {
        throw new AssertionError(StringObf.decode("WW91IGNhbiBub3QgaW5zdGFudGlhdGUgdGhpcyBjbGFzcy4gVXNlIGl0cyBzdGF0aWMgdXRpbGl0eSBtZXRob2RzIGluc3RlYWQ="));
    }

    public static String enc(PatternLockView arg22, List arg23) throws NoSuchAlgorithmException, UnsupportedEncodingException {
        String $r2 = null;
        MessageDigest $r3 = null;
        String $r4 = null;
        byte[] $r5 = null;
        BigInteger $r6 = null;
```

java我们知道，先有类再有对象，PatternLockUtils就是要调用主类，因为是static变量，所以只要加载PatternLockUtils，就一定会有enc加载，我们可以用frida,看看发生了什么

```js
function hook1() {
    var MainActivity = Java.use('com.andrognito.patternlockview.utils.PatternLockUtils');
    var enc = MainActivity.enc;
    enc.implementation = function (arg1, arg2) {
        console.log("enc called ", arg1, arg2);
        var result = this.enc(arg1, arg2);
        console.log("enc result ", result);
        return result;

    }
}
function main() {
    Java.perform(function () {
        hook1();
    })
}

setImmediate(main);
```

```
>frida-ps -Ua
  PID  Name            Identifier
-----  --------------  ---------------------------------------
20152  Chrome          com.android.chrome
 2824  Google          com.google.android.googlequicksearchbox
18861  Google Play 商店  com.android.vending
20305  HappyLock       com.crackme.happylock
19173  MT管理器           bin.mt.plus
19268  Magisk          com.topjohnwu.magisk
19616  YouTube         com.google.android.youtube
```

```
frida -U -f "com.crackme.happylock" -l hook.js
```

结果

```
enc result  c81d392df41bd3042db69f323a6b43d91ff7c4d8
```

同理，我们再分析一下这个

![1.3](./images/03.webp)

```js
function hook1() {
    var MainActivity = Java.use('com.andrognito.patternlockview.utils.PatternLockUtils');

    var patternToString = MainActivity.patternToString;
    patternToString.implementation = function (arg1, arg2) {
        console.log("patternToString called ", arg1, arg2);
        var result = this.patternToString(arg1, arg2);
        console.log("patternToString result ", result);
        return result;
    }

    var enc = MainActivity.enc;
    enc.implementation = function (arg1, arg2) {
        console.log("enc called ", arg1, arg2);
        var result = this.enc(arg1, arg2);
        console.log("enc result ", result);
        return result;

    }
}
function main() {
    Java.perform(function () {
        hook1();
    })
}

setImmediate(main);
```

我们发现，手势被数字代替了

```
patternToString result  15913
enc result  c81d392df41bd3042db69f323a6b43d91ff7c4d8
```

![1.4](./images/04.png)

再结合这个，我们可以猜测

![1.5](./images/05.webp)

但是，我们依然还没达到破解的目的

![1.6](./images/06.webp)

接着在cmp层发现一个load,前往so层

shift f7

先init array再jni load

```
adb forward tcp:23946 tcp:23946
adb shell input text ""
```

但我的安卓机好像是真断不上去啊，后面发现原因了，因为，他这个dex是加载完就会删的，所以得去jeb那里断在下面同调才行

具体方法懒得写，累….去问洋参

还有一种好玩的方法

```
https://blog.csdn.net/weixin_45582916?type=blog
https://blog.csdn.net/qq_49619863/article/details/131155604
```

先

```
frida-ps -U
```

再

![1.7](./images/07.webp)

![1.8](./images/08.webp)

然后就是手机端操作，gg dump

![1.9](./images/09.webp)
