---
title: HW OTA unpack
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2022/09/02/HW-OTA-unpack
published_at: '2022-09-02'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- EROFS
summary: 步骤unzip解开OTA包
license: 版权归原作者所有
content_hash: sha256:885356116434007ad345f94aa3efe264a996a14d5dc877a05b79bd72c3c0a8f4
---

> **原文标题**：HW OTA unpack
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2022/09/02/HW-OTA-unpack>
> **发布日期**：2022-09-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 步骤

### unzip解开OTA包

![image-20220825111641389](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220825111641389.png)

我们的目标在 update_sd_base.zip里，其他部分咨询了是一些出厂带的APP，比如里面就看到了今日头条 抖音啥的。

直接解开 update_sd_base.zip 到下一步

### 从UPDATE.APP提取SYSTEM

直接用 <https://github.com/jenkins-84/split_updata.pl/blob/master/splitupdate> 来分割就行

![image-20220825111723396](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220825111723396.png)

### unpack erofs

#### 方法1: simg2img然后挂在erofs(kernel 5.4)

```bash
~/android-simg2img/simg2img SYSTEM.img system1.img
sudo mount -t erofs system1.img 1 -oloop
```

尝试读文件的时候发现报错

![image-20220825111833524](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220825111833524.png)

dmesg发现 :

![image-20220825111906816](https://my-own-image.oss-cn-beijing.aliyuncs.com/note_pic/image-20220825111906816.png)

#### 方法2: 直接使用 extractor里的 erofs_tools.py 来直接把system镜像解开

```bash
~/extracotr/erofs_tool.py extract --verify-zip system1.img harmony_system
```

## 参考

<https://zhuanlan.zhihu.com/p/60617375>

<https://github.com/jenkins-84/split_updata.pl>

<https://github.com/srlabs/extractor>
