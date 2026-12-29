---
title: MeterSphere PluginController Pre-Auth RCE | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/metersphere-plugincontroller-pre-auth-rce
published_at: '2022-01-07'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- RCE
- Java
summary: 文件名形如/opt/metersphere/data/body/plugin/490fb08a-eae3-4414-a991-09f16f5b8f5etest.jar。
license: 版权归原作者所有
content_hash: sha256:e2f5f7e87ee16a9d9dff1ff7ebf5aa0b785cf58b13cf3cb7106dd34c9e789d1a
---

> **原文标题**：MeterSphere PluginController Pre-Auth RCE | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/metersphere-plugincontroller-pre-auth-rce>
> **发布日期**：2022-01-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# MeterSphere PluginController Pre-Auth RCE

文件名形如/opt/metersphere/data/body/plugin/490fb08a-eae3-4414-a991-09f16f5b8f5etest.jar。

Y4er2022年1月7日2 分钟阅读

[#RCE](/tags/RCE/)[#Java](/tags/Java/)

文章目录

[搭建环境](#搭建环境)[分析漏洞](#分析漏洞)[复现截图](#复现截图)

chybeta又发预警了

## 搭建环境

```bash
wget https://github.com/metersphere/metersphere/releases/download/v1.16.3/metersphere-online-installer-v1.16.3.tar.gz
tar zxvf metersphere-online-installer-v1.16.3.tar.gz
cd metersphere-online-installer-v1.16.3/
MSVERSION="v1.16.3"
echo $MSVERSION
sed -i -e "s#MS_IMAGE_TAG=.*#MS_IMAGE_TAG=${MSVERSION}#g" install.conf
sed -i -e "s#MS_IMAGE_PREFIX=.*#MS_IMAGE_PREFIX=registry.cn-qingdao.aliyuncs.com\/metersphere#g" install.conf
/bin/bash install.sh
```

搭建完运行在<http://172.16.16.129:8081/> docker中 `msctl status`可以看到状态。

## 分析漏洞

根据diff `https://github.com/metersphere/metersphere/compare/v1.16.3...v1.16.4`

![image.png](./images/01.webp)

删除了`/plugin/**`路由的anon权限，也就是说原来访问`/plugin/`是不需要授权的。

找到路由对应的controller `io.metersphere.controller.PluginController`

![image.png](./images/02.webp)

主要关注两个函数 `add` 和 `customMethod`

add函数中上传文件跟进到`io.metersphere.service.PluginService#editPlugin`

![image.png](./images/03.webp)

`io.metersphere.commons.utils.FileUtils#create`将上传的文件拼接写入到 `/opt/metersphere/data/body/plugin` 目录下

![image.png](./images/04.webp)

文件名形如`/opt/metersphere/data/body/plugin/490fb08a-eae3-4414-a991-09f16f5b8f5e_test.jar`

写入之后进入`io.metersphere.service.PluginService#getMethod`

![image.png](./images/05.webp)

继续跟进`this.loadJar()`

![image.png](./images/06.webp)

这里将上传的文件通过URLClassLoader加载进来，那么我们可以通过上传jar包，向内存中注册任意类。

接下来再看`io.metersphere.controller.PluginController#customMethod`

跟进到`io.metersphere.service.PluginService#customMethod`

![image.png](./images/07.webp)

Class.forName参数可控，我们可以在上文的jar包中写一个customMethod函数，这样就可以执行任意java代码了。

整个流程就是写一个Evil类，类中定义一个customMethod函数，打成jar包上传来向内存中注册class，然后通过customMethod路由调用jar包中的Evil类customMethod函数。

## 复现截图

![image.png](./images/08.webp)

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**CVE-2021-45456 Apache Kylin 命令注入**](/posts/cve-2021-45456-apache-kylin-command-injection/)

[下一篇 →**CVE-2021-45232 Apache APISIX Dashboard Unauthorized Access Vulnerability**](/posts/cve-2021-45232-apache-apisix-dashboard-unauthorized-access-vulnerability/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年6月8日4 分钟阅读

## [VMware VRealize Network Insight 命令注入和目录穿越及补丁绕过](/posts/vmware-vrealize-network-insight-command-inject-and-directory-traversal/)

本文分为两部分，前半部分主要是对VMSA-2022-0031的分析，后半部分是我挖的补丁绕过，官方公告是VMSA-2023-0012。

[#vRNI](/tags/vRNI/)[#Java](/tags/Java/)[#RCE](/tags/RCE/)

[→](/posts/vmware-vrealize-network-insight-command-inject-and-directory-traversal/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年6月8日4 分钟阅读

## [Nacos Hessian 反序列化 RCE](/posts/nacos-hessian-rce/)

漏洞概述 由于7848端口采用hessian协议传输数据，反序列化未设置白名单导致存在RCE漏洞。

[#nacos](/tags/nacos/)[#Java](/tags/Java/)[#RCE](/tags/RCE/)

[→](/posts/nacos-hessian-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年4月12日3 分钟阅读

## [VMware vROPS RCE of java bean](/posts/vmware-vrops-rce-of-java-bean/)

前言 这个漏洞是看了mrme的文章之后 顺手看了看vROPS，发现也存在这个漏洞，于是有此文，漏洞比较简单，下面简单写一下。这是一个授权后的RCE漏洞。

[#Java](/tags/Java/)[#bean](/tags/bean/)[#RCE](/tags/RCE/)[#vROPS](/tags/vROPS/)

[→](/posts/vmware-vrops-rce-of-java-bean/)
