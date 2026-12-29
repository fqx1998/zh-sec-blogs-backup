---
title: 常用的adb命令记录
author: huanghunr
blog_name: huanghunr's Blog
blog_url: https://blog.huanghunr.top/
source_url: https://blog.huanghunr.top/2024/12/16/adb%E5%B8%B8%E7%94%A8%E6%93%8D%E4%BD%9C%E7%AC%94%E8%AE%B0
published_at: '2024-12-15'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- 工具
summary: 使用adb调试时会用到的adb命令
license: 版权归原作者所有
content_hash: sha256:7203ffb61f25200de5e5f844cdaf97d005d7159c1ca6ef3296d7ae079b33d44f
---

> **原文标题**：常用的adb命令记录
> **作者 / 博客**：huanghunr（[huanghunr's Blog](https://blog.huanghunr.top/)）
> **原文链接**：<https://blog.huanghunr.top/2024/12/16/adb%E5%B8%B8%E7%94%A8%E6%93%8D%E4%BD%9C%E7%AC%94%E8%AE%B0>
> **发布日期**：2024-12-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## adb命令

### 初始化

#### 查看设备

```
adb devices
```

#### 指定设备操作

```
adb -s 设备 指令
```

#### 查看Activity/包名

##### 查看运行中的包名

```
adb shell dumpsys activity top
```

第二种方法

```
adb shell
su
dumpsys activity top
```

##### 查看安装应用的包名

```
adb shell
su
pm list packages
```

##### 根据某个关键字查找包

```
pm list packages | grep ...
```

#### 端口转发(IDA)

```
adb forward tcp:23946 tcp:23946
```

#### 端口转发(frida)

```
adb forward tcp:27042 tcp:27043
```

#### root启动

```
adb root
```

#### 获取root

在shell下执行

```
su -c "resetprop ro.debuggable 1"
su -c "resetprop service.adb.root 1"
su -c "magiskpolicy --live 'allow adbd adbd process setcurrent'"
su -c "magiskpolicy --live 'allow adbd su process dyntransition'"
su -c "magiskpolicy --live 'permissive { su }'"
su -c "kill -9 `ps -A | grep adbd | awk '{print $2}' `"
```

再重新载入，下面的命令，在adb外执行

#### 重新载入

```
adb remount
```

#### 重启设备

```
adb reboot
```

### 功能

#### 传送文件(本机a，手机b)

```
adb push a b
```

```
adb pull b
```

#### 安装卸载应用

```
adb install -r -t xxx.apk
```

```
adb uninstall com.zhy.app
```

#### 启动Activity

正常启动

```
adb shell am start 包名/完整Activity路径
```

调试启动

```
adb shell am start -D -n 包名/.类名
```

//adb shell am start -D -n com.test.app/.MainActivity

### adbshell

使用到shell的命令都可以直接执行，adb shell 命令

如果执行出现问题就进入shell的su执行。

```
adb shell
su
```

#### 给与执行权限

```
chmod 777 filename
```

#### kill进程

```
am kill
```
