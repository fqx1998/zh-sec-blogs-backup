---
title: 第二章-日志分析-apache日志分析
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/07/04/%E7%AC%AC%E4%BA%8C%E7%AB%A0-%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90-apache%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90
published_at: '2024-07-04'
archived_at: '2027-01-02'
category: 80-dev-ops
tags: []
summary: 简介12345678by:https://xj.edisec.net/challenges/29账号密码 root apacherizhissh root@IP1.提交当天访问次数最多的IP，即黑客IP2.黑客使用的浏览器指纹是什么，提交指纹的md53.查看index.php页面被访问的次数，提交次数4.查看黑客IP访...
license: 版权归原作者所有
content_hash: sha256:9bb58666d6e4aa784b9117449055a4ec675b3f07baf098758cf595a1f14400f2
---

> **原文标题**：第二章-日志分析-apache日志分析
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/07/04/%E7%AC%AC%E4%BA%8C%E7%AB%A0-%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90-apache%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90>
> **发布日期**：2024-07-04 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/29
账号密码 root apacherizhi
ssh root@IP
1.提交当天访问次数最多的IP，即黑客IP
2.黑客使用的浏览器指纹是什么，提交指纹的md5
3.查看index.php页面被访问的次数，提交次数
4.查看黑客IP访问了多少次，提交次数
5.查看2023年8月03日8时这一个小时内有多少IP访问，提交次数
```

Apache日志路径一般在：

- /var/log/apache/access.log
- /var/log/apache2/access.log
- /var/log/httpd/access.log

> 该题Apache日志在/var/log/apache2/access.log
> 我已经将其下载到本地进行分析

### 1.提交当天访问次数最多的IP，即黑客IP

`awk '{print $1}' access.log.1 |sort|uniq -c|sort -nr`

![image-20240704143245623](./images/01.webp)

```
访问了6555次 根据题意黑客ip为192.168.200.2
flag{192.168.200.2}
```

### 2.黑客使用的浏览器指纹是什么，提交指纹的md5

根据上题可知黑客IP

`grep "192.168.200.2" access.log.1|awk -F "\"" '{print $6}'|sort|uniq -c`

![image-20240704152149452](./images/02.webp)

```
过滤 然后去重 得到两个 md5即可获得flag
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.88 Safari/537.36
flag{2d6330f380f44ac20f3a02eed0958f66}
```

### 3.查看index.php页面被访问的次数，提交次数

`grep "/index.php" access.log.1|wc -l`

![image-20240704160414582](./images/03.webp)

```
flag{27}
```

### 4.查看黑客IP访问了多少次，提交次数

`grep -w "192.168.200.2" access.log.1|wc -l`

![image-20240704165145768](./images/04.webp)

```
第一题其实就已经有了
两次结果不同在于 直接grep 是模糊匹配 含有192.168.200.2
192.168.200.211 也会匹配到  -w 为完全匹配
flag{6555}
```

### 5.查看2023年8月03日8时这一个小时内有多少IP访问，提交次数

`awk '{print $4,$1}' access.log.1|grep 03/Aug/2023:08 |awk '{print $2}'|sort|uniq`

![image-20240704170039060](./images/05.webp)

```
flag{5}
```
