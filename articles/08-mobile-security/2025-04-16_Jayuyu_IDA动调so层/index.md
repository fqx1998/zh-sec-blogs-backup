---
title: IDA动调so层
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/fee6
published_at: '2025-04-16'
archived_at: '2026-12-29'
category: 08-mobile-security
tags: []
summary: so文件的逆向一直是我的痛点，因为so层反编译出来太难看了，这里结合前面学习的APK反编译，修改，重签名的知识，为这里ida动调做准备 1.确认APK是可调试的状态 如果没有这个选项，默认是不能调试的，有些文件没有，说明是 Release
  构建，默认就是 false。 2.将ida的android_server文件拖进...
license: 版权归原作者所有
content_hash: sha256:94cd0399aef3a187e027a2593b05db2a47feacf949ad8e0a1b08aec835a94ff4
---

> **原文标题**：IDA动调so层
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/fee6>
> **发布日期**：2025-04-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

so文件的逆向一直是我的痛点，因为so层反编译出来太难看了，这里结合前面学习的APK反编译，修改，重签名的知识，为这里ida动调做准备

## 1.确认APK是可调试的状态

![](./images/01.webp)

如果没有这个选项，默认是不能调试的，有些文件没有，说明是 Release 构建，默认就是 `false`。

## 2.将ida的android_server文件拖进/data/local/tmp

拖进去继续设置权限

```
adb push <IDA路径>/dbgsrv/android_server /data/local/tmp/
adb shell
su
chmod 777 /data/local/tmp/android_server
./android_server
```

注意选择位数，9.0的是android_server9，7.7的是android_server64或32位的

## 3.设置端口转发

```
>adb forward tcp:23946 tcp:23946
23946
```

## 4.设置调试选项

![](./images/02.webp)

ida的动调选项选择上图，之后如下去选择要动调的进程

```
Debugger -> Attach to process -> Select process -> OK
```

![](./images/03.webp)

设置端口和hostname

## 5.以调试启动应用

```
adb shell am start -D -n "com.example.createso"/.MainActivity
```

注意一定要把这个”com.example.createso”换成你想要调试的app的包名

## 6.打开DDMS查看端口号

有很多人会卡在这一步，因为他们的java版本太高了导致这个DDMS无法打开，这里我给出解决办法

1.首先打开AndoridStudio的SDK目录

2.再打开tools，会看到这个monitor.bat

3.在记事本中编辑这个monitor.bat

![](./images/04.webp)

添加最后一行我的这个内容

```
rem Use specific Java version to run the monitor program (replace with your JDK path)
"D:\Android\JDK8\bin" -jar lib\monitor-%vmarch%\monitor.jar
```

记得把引号里面的内容换成Java8的路径

之后再次双击，就可以正常打开了

![](./images/05.webp)

这里如果你手机显示等待调试的话，这个虫会变红，看旁边那个11下面的就是这个app的端口号了

```
jdb -connect com.sun.jdi.SocketAttach:hostname=localhost,port=8700
```

输入以上命令，记得端口就是上面叫你弄的端口

如果成功的话会输出以下内容

这一步其实就是让jdb（java虚拟机）远程连接到一个已经运行的Android Java虚拟机（ART/Dalvik）进程上，具体是基于JDWP

![](./images/06.webp)

## 7.直接启动IDA调试

这个时候去附加

![](./images/07.webp)

![](./images/08.webp)

选择调试的app

![](./images/09.webp)

这里一直F9到断点处

如果上一步正确的话，这个时候我们会发现这个主界面已经加载出来了，而且可以输入了，记得在调试前在ida里面下断点，之后一直F9，会断在我们的断点，调试成功

![](./images/10.webp)

#

# 如果不能调试

<http://www.qfrost.com/posts/android/%E5%AE%89%E5%8D%93ida%E8%B0%83%E8%AF%95so%E4%B8%8Ejni_load/>

<https://www.yuque.com/luositu/rea1/kghgieb56tzkhv4n#WDvJW>

<https://blog.csdn.net/jinmie0193/article/details/111355867>

第一种方式就是apktool修改代码重打包，但是这样的话如果有自检验就会露馅

第二种方式就是修改 boot.img 中的 ro.debuggable 为 1。

详见安卓系统知识里面的调试原理

![](./images/11.webp)

<https://blog.lleavesg.top/article/IDA-Androidso>
