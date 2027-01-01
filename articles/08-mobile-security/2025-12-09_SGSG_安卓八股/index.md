---
title: 安卓八股
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/ctf/Android/android-basic
published_at: '2025-12-09'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- Android
summary: 八股
license: 版权归原作者所有
content_hash: sha256:fa7fa4c3b53caf3b3d7961831e5c6d20859a80796a1da7e8410385826e3592f0
---

> **原文标题**：安卓八股
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/ctf/Android/android-basic>
> **发布日期**：2025-12-09 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-12-09Updated 2025-12-11[Reverse](/categories/Reverse/) / [Android](/categories/Reverse/Android/)6 minutes read (About 909 words)

八股

### 安卓四大组件

#### Activity

负责创建页面和相关组件，用户和app的交互门户
`Activity`有四种启动模式`Standard`,`SingleTop`,`SingleTask`,`SingleInstance`，分别对应AMS对`Activity`栈的不同管理方式，

启动`Activity`通过`Intent`对象，`Intent`中设置包名类名等数据然后调用`startActivity`方法，用来实现`Activity`跳转或者生成新`Activity`
`Activity`启动后依次调用`onCreate`,`onStart`,`onResume`回调

#### Serivce

后台逻辑线程，通常用于处理耗时任务，在`Activity`销毁后仍可以继续运行

#### BroadcastReceiver

监听系统广播信号，通过注册`IIntentReciver`到AMS后开启监听，AMS收到信号匹配回调列表，然后触发`onReceive`回调

如果配置在`AndroidManifest`中，当接收到信号时会先拉起进程（如果进程此时还未启动）

#### ContentProvider

在`AndroidManifest`中设置的一套接口，用于向别的App提供数据
假设应用A需要向应用B请求数据
应用A先通过向AMS请求应用B的Binder句柄，AMS从B获取句柄后再传给A
A在获取句柄后，和B直接进行通信，数据传输并不直接使用Binder，而是B会初始化一块共享内存，将结果写入在共享内存中，然后这个内存的FD会被传给A，A直接从这个内存读结果

### Binder通信

`Binder`是安卓系统中与系统服务通信的方式，`Binder`通过一种称为`Parcel`的二进制数据包传递数据，比如KeyStore服务中的证书句柄就是序列化为`Pracel`后传递的

### App启动流程

1. `Launcher`服务通过`binder`向AMS发送`startActivity`请求
2. AMS向`Zygote`创建新进程的请求，这里通过`Socket`通信（可能是历史遗留原因）
3. `Zygote`通过`fork`复制自身产生一个新进程
4. 调用`ActivityThread.main()`，主线程启动
5. 由AMS发送`Binder`信号初始化`Application`，然后再初始化`MainActivity`
6. 调用`onCreate`,`onStart`,`onResume`回调

### TEE机制

安卓中的可信计算环境由`KeyStore`服务提供，负责管理所有和系统根证书相关的服务，其中私钥经过设计绝无可能从`TEE`环境外读取，用户通过`Binder`句柄来调用证书进行通信加密等操作

### selinux的权限管理机制

`selinux`的核心机制是安全上下文，其通过对系统中的用户（访问者）和资源（被访问者）打上标签的方式管理权限
标签有四个部分，分别是`User`,`Role`,`Type`,`Sensitivity`
对于进程来说，`Type`叫做域，对于文件`Type`是类型，`selinux`通过管理原类型的用户对目标类型的资源的访问策略来管理权限

### 设备指纹相关

#### 系统服务获取

Android ID,IMEI,Apk包列表，蓝牙信息，wifi信息
这些都通过系统服务获取的，也就是在java层获取的，根据安卓版本不同申请方法不同，由`AndroidManifest`静态申请权限，或者运行时动态向`systemService`申请权限

#### ContentProvider

某些特殊机型的OS可能会通过`ContentProvider`提供一些设备指纹

#### prop

主要通过`getprop`获取或`android.os`包里面的方法，一些内核层的字段信息

#### 内核相关

主要在`/proc`和`/sys`路径下的一些文件，里面可能会有一些序列号之类的,比如`/proc/sys/kernel/random/boot_id`

安卓八股

<https://sgsgsama.github.io/ctf/Android/android-basic/>

###### Author

SGSG

###### Posted on

2025-12-09

###### Updated on

2025-12-11

###### Licensed under

#[Android](/tags/Android/)
