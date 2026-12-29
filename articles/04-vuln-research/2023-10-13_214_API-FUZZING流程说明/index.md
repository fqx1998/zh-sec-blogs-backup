---
title: API FUZZING流程说明
author: '214'
blog_name: 貳壹肆の博客
blog_url: https://www.214polaris.top/
source_url: https://www.214polaris.top/2023/10/13/API-FUZZING%E6%B5%81%E7%A8%8B%E8%AF%B4%E6%98%8E
published_at: '2023-10-13'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- API安全
summary: 'REST API FUZZING 实验流程我的设备：windows11 + 谷歌pixel + 安卓9环境：adb + AppUIAutomator + mitmproxy adb调试建议有线连接，不用频繁的debug而且数据传输快，USB连接之后：
  adb dedvices #查看当前连接的adb设备 mitm抓包部...'
license: 版权归原作者所有
content_hash: sha256:b91b2613c3dc27830873cdcbde80ab14a28bd356b876b1ef6526204cd3de948a
---

> **原文标题**：API FUZZING流程说明
> **作者 / 博客**：214（[貳壹肆の博客](https://www.214polaris.top/)）
> **原文链接**：<https://www.214polaris.top/2023/10/13/API-FUZZING%E6%B5%81%E7%A8%8B%E8%AF%B4%E6%98%8E>
> **发布日期**：2023-10-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# REST API FUZZING 实验流程

我的设备：
windows11 + 谷歌pixel + 安卓9
环境：
adb + AppUIAutomator + mitmproxy

## adb调试

建议有线连接，不用频繁的debug而且数据传输快，USB连接之后：

```
adb dedvices       #查看当前连接的adb设备
```

## mitm抓包部分

1. 如果使用校园网抓包，要在电脑打开**移动热点**，确保手机和电脑在一个网段内，才能成功抓包。
2. 连上热点后，电脑输入ipconfig，获取**WLAN的ipv4**地址
3. 打开手机，在wifi那里配置代理，ip地址输入上一步抓到的，端口号默认为8080。

## adb 获取APK包名

可以使用adb来为手机安装APK：

```
adb install -d xxx.apk
```

安装完成后，打开该apk，然后运行：

```
adb shell dumpsys window | findstr mCurrentFocus
```

获取手机当前正在运行activity的包名，包名为从左到右数**第一个com开头的字段**：

![](./images/01.webp)

上图中包名为**com.wuba**

## AppUIAutomator

AppUIAutomator在使用前，要把所有要运行的app的**包名**放在根目录的**apk_pkgName.txt**文件中，格式为 包名 | APK名字，如：

```
com.wuba | 58同城
```

放好后在当前文件夹打开终端，输入：

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass   #开放权限，windows必做
python test_integrate.py    #运行
```

## mitmproxy

在script.py文件夹打开终端，直接运行：

```cmd
mitmdump -s script_json.py
```

如果没抓到包可能有以下情况：

1. 不在一个网段
2. 证书没配置好
3. 代理的ip地址或端口号不对

## 对比脚本部分

为了方便，统一将对比的两个文件命名为 a.json 和 b.json，然后直接在compare.py所在文件夹打开终端，执行：

```cmd
python compare.py
```

即可，会在当前目录下生成两个文件：

1. cleaned_a.json: 仅保留了和 b 文件 domain+path 相同, 但是 params 不同的 api
2. cleaned_b.json 同上

在运行完脚本后, 请自行在文本对比器里找出哪些 params 不同。
