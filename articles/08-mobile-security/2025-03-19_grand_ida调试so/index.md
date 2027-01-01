---
title: ida调试so
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/03/20/%E8%B0%83%E8%AF%95so
published_at: '2025-03-19'
archived_at: '2027-01-02'
category: 08-mobile-security
tags: []
summary: 声明这篇文章纯纯就是水 环境配置adb 不同版本ida的android_server 真机或者模拟器 流程解压获取so文件 安装apk 启动android server 启动ddms 一般sdk目录下面就有 找到对应的进程 ida打开对应的so
  断点 也可以ctrl+f7找到对应的内容
license: 版权归原作者所有
content_hash: sha256:27a7bf2cb5420e8aca93ce50c1024f383c72f882741fbc3c055906f5777fddd0
---

> **原文标题**：ida调试so
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/03/20/%E8%B0%83%E8%AF%95so>
> **发布日期**：2025-03-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-03-202025-04-30

# 声明

这篇文章纯纯就是水

# 环境配置

adb

不同版本ida的android_server

![image-20250320163434823](./images/01.webp)

真机或者模拟器

# 流程

解压获取so文件

安装apk

启动android server

## 启动ddms

![image-20250320164009639](./images/02.webp)

一般sdk目录下面就有

![image-20250320164232291](./images/03.webp)

找到对应的进程

## ida打开对应的so

![image-20250320164410438](./images/04.webp)

断点

![image-20250320164440302](./images/05.webp)

也可以ctrl+f7找到对应的内容

![image-20250320164748066](./images/06.webp)

## adb

进入adb shell 启动android server

如果要进行一些端口的选择可以

```
./as -p[端口]
```

adb 端口转发

```
adb forward tcp:23946 tcp:23946
```

adb启动应用

```
adb shell am start -D -n [apk包名]/[主活动]
```

![image-20250320165317408](./images/07.webp)

## ida附加

![image-20250320165504692](./images/08.webp)

![image-20250320165514360](./images/09.webp)

![image-20250320170211707](./images/10.webp)

选择进程 附加 cmd port可以在monitor找到

```
jdb -connect com.sun.jdi.SocketAttach:hostname=127.0.0.1,port=8600
```

![image-20250320171216085](./images/11.webp)

wait for debug就没了 这里建议真机调 因为我模拟器 断点老是出问题
