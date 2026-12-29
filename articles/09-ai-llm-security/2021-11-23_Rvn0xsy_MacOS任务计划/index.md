---
title: MacOS任务计划
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2021-11-23/1
published_at: '2021-11-23'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags: []
summary: 0x00 launchctl launchctl是一个统一的服务管理框架，启动、停止和管理守护进程、应用程序、进程和脚本。 launchctl 将根据这个plist文件的信息来启动任务，具体可以参考：Creating Launch
  Daemons and Agents 以下示例创建一个每五分钟（300 秒）运行一次的作...
license: 版权归原作者所有
content_hash: sha256:5182410830cf8c189b47f978c9e75103417a859e78eecc4a1376d88a3a20faf3
---

> **原文标题**：MacOS任务计划
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2021-11-23/1>
> **发布日期**：2021-11-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2021.11.23·
倾旋

本文目录

- - [0x00 launchctl](#0x00-launchctl)
  - [0x01 守护进程服务文件路径](#0x01-守护进程服务文件路径)
  - [0x02 定义运行周期](#0x02-定义运行周期)
  - [0x03 每隔2小时提醒喝水](#0x03-每隔2小时提醒喝水)
  - [0x04 思考](#0x04-思考)

## 0x00 launchctl

> launchctl是一个统一的服务管理框架，启动、停止和管理守护进程、应用程序、进程和脚本。

launchctl 将根据这个plist文件的信息来启动任务，具体可以参考：[Creating Launch Daemons and Agents](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html)

[![2021-11-23-13-58-52](./images/01.webp)](https://images.payloads.online/bcdcab96-4f5f-11ec-87b3-00d861bf4abb.png)

以下示例创建一个每五分钟（300 秒）运行一次的作业：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.example.touchsomefile</string>
    <key>ProgramArguments</key>
    <array>
        <string>touch</string>
        <string>/tmp/helloworld</string>
    </array>
    <key>StartInterval</key>
    <integer>300</integer>
</dict>
</plist>
```

## 0x01 守护进程服务文件路径

plist按照如下优先级排列（由低到高）：

- ~/Library/LaunchAgents 由用户自己定义的任务项
- /Library/LaunchAgents 由管理员为用户定义的任务项
- /Library/LaunchDaemons 由管理员定义的守护进程任务项
- /System/Library/LaunchAgents 由Mac OS X为用户定义的任务项
- /System/Library/LaunchDaemons 由Mac OS X定义的守护进程任务项

一般情况下，大部分都只用到`~/Library/LaunchAgents`。

## 0x02 定义运行周期

特殊关键字：

- StartInterval: 指定脚本每间隔多长时间（单位：秒）执行一次；
- StartCalendarInterval: 可以指定脚本在多少分钟、小时、天、星期几、月时间上执行，类似如crontab的中的设置；
- StartCalendarInterval: 执行周期；
- RunAtLoad: 加载时执行一次；
- StandardOutPath: 标准输出路径；
- StandardErrorPath: 错误输出路径；

StartCalendarInterval可以按照如下格式制定周期：

```
Minute <integer>
The minute on which this job will be run.

Hour <integer>
The hour on which this job will be run.

Day <integer>
The day on which this job will be run.

Weekday <integer>
The weekday on which this job will be run (0 and 7 are Sunday).

Month <integer>
The month on which this job will be run.
```

## 0x03 每隔2小时提醒喝水

创建一个plist文件命名为：com.drink.water.launchctl.plist，将下面内容保存到：`~/Library/LaunchAgents/com.drink.water.launchctl.plist`

```bash
$ cd ~/Library/LaunchAgents
$ launchctl load com.drink.water.launchctl.plist #加载并运行任务
```

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.drink.water.launchctl.plist</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/say</string>
        <string>该喝水了！</string>
    </array>
    <key>StartInterval</key>
    <dict>
        <key>Hour</key>
        <integer>2</integer>
    </dict>
    <key>KeepAlive</key>
    <false/>
    <key>RunAtLoad</key>
    <true/>
    <key>StandardOutPath</key>
    <string>/tmp/water.log</string>
    <key>StandardErrorPath</key>
    <string>/tmp/water.err</string>
</dict>
</plist>
```

launchctl其他操作：

```bash
$ launchctl unload com.drink.water.launchctl.plist # 卸载任务
$ launchctl start com.drink.water.launchctl.plist # 立即执行任务
$ launchctl stop com.drink.water.launchctl.plist # 停止任务
```

## 0x04 思考

Mac下具有和Linux相似的任务计划和守护进程服务，这都是可能会被作为权限维持的办法，并且MacOS的手动软件卸载方式总会残留一些垃圾文件或者目录在文件夹中，经过本篇文章的实践学习，我清理了一部分系统残留的无用plist文件&mldr;（有一些软件具有清理启动项的功能，这里不做推荐了。）

[←某系统 - Java Filter内部反射功能完成远程代码执行](https://payloads.online/archivers/2021-12-01/1/)[BeingDebugged反调试技巧→](https://payloads.online/archivers/2021-09-13/1/)
