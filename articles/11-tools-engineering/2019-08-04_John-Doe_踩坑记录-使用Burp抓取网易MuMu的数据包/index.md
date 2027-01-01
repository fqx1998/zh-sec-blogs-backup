---
title: 踩坑记录——使用Burp抓取网易MuMu的数据包
author: John Doe
blog_name: MengChen's Blog
blog_url: https://mengsec.com/
source_url: https://mengsec.com/2019/08/04/use-burp-grab-netease-mumu-packets
published_at: '2019-08-04'
archived_at: '2027-01-01'
category: 11-tools-engineering
tags:
- 折腾
summary: 最近有分析APP数据包的需求，在配置环境过程中踩了几个坑，在此记录一下。 默认配置安装即可。 ADB其实就是安卓调试桥，在后面我们导入证书要用到。安装也很简单，一条命令就好了。 配置Burp抓取所有网卡，此处我们将监听端口设置在23333。
  在设置-WLAN中长按，进入配置界面。 如图所示进行配置，其中代理服务器主机名...
license: 版权归原作者所有
content_hash: sha256:082cdfad56c7f1bd9a69cf467e914f28e156e6ea14429de3dda761491b808cab
---

> **原文标题**：踩坑记录——使用Burp抓取网易MuMu的数据包
> **作者 / 博客**：John Doe（[MengChen's Blog](https://mengsec.com/)）
> **原文链接**：<https://mengsec.com/2019/08/04/use-burp-grab-netease-mumu-packets>
> **发布日期**：2019-08-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近有分析APP数据包的需求，在配置环境过程中踩了几个坑，在此记录一下。

## 1. 环境准备

### 1.1 安装网易MuMu

默认配置安装即可。

```awk
https://mumu.163.com/
```

### 1.2 安装ADB

ADB其实就是安卓调试桥，在后面我们导入证书要用到。安装也很简单，一条命令就好了。

```mipsasm
brew cask install android-platform-tools
```

## 2. 代理配置

### 2.1 配置Burp代理

配置Burp抓取所有网卡，此处我们将监听端口设置在`23333`。

![](./images/01.webp)

### 2.2 配置模拟器的代理

在设置-WLAN中长按，进入配置界面。

![](./images/02.webp)

如图所示进行配置，其中代理服务器主机名就是本机IP，默认为`10.0.3.2`，代理服务器端口就是我们在前面设置Burp的监听端口。第三个一定要配置，否则会导致整个模拟器不可用，比如无法进行输入、标签页卡死、卡99%等。

> <https://coder.lufer.cc/2019/07/21/%E7%BD%91%E6%98%93Mumu%E4%BB%A3%E7%90%86%E8%AE%BE%E7%BD%AE/>

## 3. 导入根证书

首先下载根证书，直接在浏览器访问Burp监听端口即可看到下载链接，点击即可。

![](./images/03.webp)

将Burp证书用openssl将DER转换为PEM，然后输出subject_hash_old值并重命名该文件

```shell
openssl x509 -inform DER -in cacert.der -out cacert.pem
openssl x509 -inform PEM -subject_hash_old -in cacert.pem|head -1
cp cacert.pem 9a5ba575.0
```

使用ADB连接安卓模拟器

```shell
sudo adb kill-server
sudo adb server
```

将生成好的证书传入系统文件夹下

```apache
adb root
adb remount
adb push 9a5ba575.0 /sdcard/
```

然后进入`shell`

```shell
adb shell
#在shell中
mv /sdcard/9a5ba575.0 /system/etc/security/cacerts/9a5ba575.0
chmod 644 /system/etc/security/cacerts/9a5ba575.0
```

最后重启模拟器，在设置-安全-信任的凭据可以找到已导入的根证书。

![](./images/04.webp)

到此，整个环境就配置完了。
