---
title: 安卓那档事04
author: 3zureus
blog_name: 3zureusの小屋
blog_url: https://azureussimu.github.io/
source_url: https://azureussimu.github.io/2023/12/02/%E5%AE%89%E5%8D%93%E9%82%A3%E6%A1%A3%E4%BA%8B04
published_at: '2023-12-02'
archived_at: '2027-01-02'
category: 08-mobile-security
tags:
- Android
summary: 学学学，我要成为安卓大高手
license: 版权归原作者所有
content_hash: sha256:4e0f0a421426c10958e72ec0a4ecdbfd19924bac5b6b99dc2acaf9c97e7dd098
---

> **原文标题**：安卓那档事04
> **作者 / 博客**：3zureus（[3zureusの小屋](https://azureussimu.github.io/)）
> **原文链接**：<https://azureussimu.github.io/2023/12/02/%E5%AE%89%E5%8D%93%E9%82%A3%E6%A1%A3%E4%BA%8B04>
> **发布日期**：2023-12-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

52的frida讲完了，看看。

# Frida

## 简单基础指令

- `frida-ps -U` 查看当前手机运行的进程
- `frida-ps --help`

## 两种操作模式

| 操作模式 | 描述 | 优点 | 主要用途 |
| --- | --- | --- | --- |
| CLI（命令行）模式 | 通过命令行直接将JavaScript脚本注入进程中，对进程进行操作 | 便于直接注入和操作 | 在较小规模的操作或者需求比较简单的场景中使用 |
| RPC模式 | 使用Python进行JavaScript脚本的注入工作，实际对进程进行操作的还是JavaScript脚本，可以通过RPC传输给Python脚本来进行复杂数据的处理 | 在对复杂数据的处理上可以通过RPC传输给Python脚本来进行，有利于减少被注入进程的性能损耗 | 在大规模调用中更加普遍，特别是对于复杂数据处理的需求 |

自己倒是常用第一种

## 注入模式

| 注入模式 | 描述 | 命令或参数 | 优点 | 主要用途 |
| --- | --- | --- | --- | --- |
| Spawn模式 | 将启动App的权利交由Frida来控制，即使目标App已经启动，在使用Frida注入程序时还是会重新启动App | 在CLI模式中，Frida通过加上 -f 参数指定包名以spawn模式操作App | 适合于需要在App启动时即进行注入的场景，可以在App启动时即捕获其行为 | 当需要监控App从启动开始的所有行为时使用 |
| Attach模式 | 在目标App已经启动的情况下，Frida通过ptrace注入程序从而执行Hook的操作 | 在CLI模式中，如果不添加 -f 参数，则默认会通过attach模式注入App | 适合于已经运行的App，不会重新启动App，对用户体验影响较小 | 在App已经启动，或者我们只关心特定时刻或特定功能的行为时使用 |

Spawn模式

```x86asm
frida -U -f 进程名 -l hook.js
```

attach模式 ：

```x86asm
frida -U 进程名 -l hook.js
```

就是有没有`-f`的区别

## frida_server

- 默认是使用27042端口

可以通过执行命令添加`-l 0.0.0.0:[port]`参数，从而实现使用自定义端口，但是不要忘记`adb forward tcp:[port] tcp:[port]`转发

# frida脚本

## 一些基础语法（正己）

| API名称 | 描述 |
| --- | --- |
| `Java.use(className)` | 获取指定的Java类并使其在JavaScript代码中可用。 |
| `Java.perform(callback)` | 确保回调函数在Java的主线程上执行。 |
| `Java.choose(className, callbacks)` | 在内存中扫描 Java 堆，枚举 Java 对象（className）实例。比如可以使用 `java.lang.String` 扫描内存中的字符串。callbacks 提供两个参数：`onMatch(instance)` 和 `onComplete`，分别是找到匹配对象和扫描完成调用。 |
| `Java.cast(obj, cls)` | 将一个Java对象转换成另一个Java类的实例。 |
| `Java.enumerateLoadedClasses(callbacks)` | 枚举进程中已经加载的所有Java类。 |
| `Java.enumerateClassLoaders(callbacks)` | 枚举进程中存在的所有Java类加载器。 |
| `Java.enumerateMethods(targetClassMethod)` | 枚举指定类的所有方法。 |

## 官方API

[官方文档][https://frida.re/docs/javascript-api/]

这里列举几个：

### Java.choose(className, callback)

在内存中扫描 Java 堆，枚举 Java 对象（className）实例。比如可以使用 java.lang.String 扫描内存中的字符串。callbacks 提供两个参数：onMatch(instance) 和 onComplete，分别是找到匹配对象和扫描完成调用。

例子可以看后面的主动调用部分

### Java.scheduleOnMainThread(fn)

在 VM 主线程（UI 线程）执行回调函数。Android 中操作 UI 元素需要在主线程中执行代码，scheduleOnMainThread 的作用就是用来在主线程中执行函数。此函数需要使用 Java.perform 包裹。

```js
Java.perform(function(){
	var Toast = Java.use("android.widget.Toast");
    // 获取 context
	var currentApplication = Java.use("android.app.ActivityThread").currentApplication();
	var context = currentApplication.getApplicationContext();
	// 在主线程中运行回调
	Java.scheduleOnMainThread(function(){
		Toast.makeText(context, "Hello frida!", Toast.LENGTH_LONG.value).show();
	});
});
```

### enumerateLoadedClasses(callbacks)

枚举当前已加载的类。callbacks 参数是一个对象，需要提供两个回调函数—— onMatch(className) 和 onComplete。每次找到一个类就会调用一次 onMatch，全部找完之后，调用 onComplete。

## 日志输出

| 日志方法 | 描述 | 区别 |
| --- | --- | --- |
| `console.log()` | 使用JavaScript直接进行日志打印 | 多用于在CLI模式中，`console.log()`直接输出到命令行界面，使用户可以实时查看。在RPC模式中，`console.log()`同样输出在命令行，但可能被Python脚本的输出内容掩盖。 |
| `send()` | Frida的专有方法，用于发送数据或日志到外部Python脚本 | 多用于RPC模式中，它允许JavaScript脚本发送数据到Python脚本，Python脚本可以进一步处理或记录这些数据。 |

## 来点栗子

### 简单模板

```js
function main(){
    Java.perform(function(){
        hookTest1();
    });
}
setImmediate(main);
```

### 1.Hook普通方法

```js
//定义一个名为hookTest1的函数
function hookTest1(){
        //获取一个名为"类名"的Java类，并将其实例赋值给JavaScript变量utils
    var utils = Java.use("类名");
    //修改"类名"的"method"方法的实现。这个新的实现会接收两个参数（a和b）
    utils.method.implementation = function(a, b){
            //将参数a和b的值改为123和456。
        a = 123;
        b = 456;
        //调用修改过的"method"方法，并将返回值存储在`retval`变量中
        var retval = this.method(a, b);
        //在控制台上打印参数a，b的值以及"method"方法的返回值
        console.log(a, b, retval);
        //返回"method"方法的返回值
        return retval;
    }
}
```

### 2.Hook重载参数

```js
// .overload()
// .overload('自定义参数')
// .overload('int')
function hookTest2(){
    var utils = Java.use("com.zj.wuaipojie.Demo");
    //overload定义重载函数，根据函数的参数类型填
    utils.Inner.overload('com.zj.wuaipojie.Demo$Animal','java.lang.String').implementation = function(a，b){
        b = "aaaaaaaaaa";
        this.Inner(a,b);
        console.log(b);
    }
}
```

### 3.Hook构造函数

类的构造函数在frida中使用`$init`表示:

```js
function hookTest3(){
    var utils = Java.use("com.zj.wuaipojie.Demo");
    //修改类的构造函数的实现，$init表示构造函数
    utils.$init.overload('java.lang.String').implementation = function(str){
        console.log(str);
        str = "52";
        this.$init(str);
    }
}
```

### 4.Hook字段

```js
function hookTest5(){
    Java.perform(function(){
        //静态字段的修改
        var utils = Java.use("com.zj.wuaipojie.Demo");
        //修改类的静态字段"flag"的值
        utils.staticField.value = "我是被修改的静态变量";
        console.log(utils.staticField.value);
        //非静态字段的修改
        //使用`Java.choose()`枚举类的所有实例
        Java.choose("com.zj.wuaipojie.Demo", {
            onMatch: function(obj){
                    //修改实例的非静态字段"_privateInt"的值为"123456"，并修改非静态字段"privateInt"的值为9999。
                obj._privateInt.value = "123456"; //字段名与函数名相同 前面加个下划线
                obj.privateInt.value = 9999;
            },
            onComplete: function(){

            }
        });
    });
}
```

### 5.Hook内部类

```javascript
function hookTest6(){
    Java.perform(function(){
        //内部类
        var innerClass = Java.use("com.zj.wuaipojie.Demo$innerClass");
        //这里是类中类，用$连接。
        console.log(innerClass);
        innerClass.$init.implementation = function(){
            console.log("eeeeeeee");
        }
    });
}
```

### 6.枚举所有的类与类的所有方法

```javascript
function hookTest7(){
    Java.perform(function(){
        //枚举所有的类与类的所有方法,异步枚举
        Java.enumerateLoadedClasses({
            onMatch: function(name,handle){
                    //过滤类名
                if(name.indexOf("com.zj.wuaipojie.Demo") !=-1){
                    console.log(name);//类名
                    var clazz =Java.use(name);
                    console.log(clazz);
                    var methods = clazz.class.getDeclaredMethods();
                    console.log(methods);//记录此类的所有方法
                }
            },
            onComplete: function(){}
        })
    })
}
```

### 7.枚举类的所有方法

```js
function hookTest8(){
    Java.perform(function(){
        var Demo = Java.use("com.zj.wuaipojie.Demo");
        //getDeclaredMethods枚举所有方法
        var methods =Demo.class.getDeclaredMethods();
        for(var j=0; j < methods.length; j++){
            var methodName = methods[j].getName();
            console.log(methodName);
            for(var k=0; k<Demo[methodName].overloads.length;k++){
                Demo[methodName].overloads[k].implementation = function(){
                    for(var i=0;i<arguments.length;i++){
                        console.log(arguments[i]);
                    }
                    return this[methodName].apply(this,arguments);
                }
            }
        }
    })
}
```

### 8.主动调用

对于静态方法和动态方法，动态方法需要这个实例有创建才能hook调用，静态则是已经存在的方法。

- 静态方法

```js
var ClassName=Java.use("com.zj.wuaipojie.Demo");
ClassName.privateFunc("传参");
```

- 动态方法

```js
var ret = null;
Java.perform(function () {
    Java.choose("com.zj.wuaipojie.Demo",{    //要hook的类
        onMatch:function(instance){//找到对应的类就会使用。
            ret=instance.privateFunc("aaaaaaa"); //要hook的方法
        },
        onComplete:function(){
                //console.log("result: " + ret);
        }
    });
})
//return ret;
```
