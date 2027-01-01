---
title: 第一章-应急响应-Linux日志分析
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/03/19/%E7%AC%AC%E4%B8%80%E7%AB%A0-%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94-Linux%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90
published_at: '2024-03-19'
archived_at: '2027-01-02'
category: 07-blueteam-defense
tags: []
summary: 简介12345678by:https://xj.edisec.net/challenges/24账号root密码linuxrzssh root@IP1.有多少IP在爆破主机ssh的root帐号，如果有多个使用","分割2.ssh爆破成功登陆的IP是多少，如果有多个使用","分割3.爆破用户名字典是什么？如果有多个使用"...
license: 版权归原作者所有
content_hash: sha256:f23ab00790f4f8ec437a143936da1f5d6c28e5121035982165b4fc8850abaac9
---

> **原文标题**：第一章-应急响应-Linux日志分析
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/03/19/%E7%AC%AC%E4%B8%80%E7%AB%A0-%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94-Linux%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90>
> **发布日期**：2024-03-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/24
账号root密码linuxrz
ssh root@IP
1.有多少IP在爆破主机ssh的root帐号，如果有多个使用","分割
2.ssh爆破成功登陆的IP是多少，如果有多个使用","分割
3.爆破用户名字典是什么？如果有多个使用","分割
4.登陆成功的IP共爆破了多少次
5.黑客登陆主机后新建了一个后门用户，用户名是多少
```

> ssh日志存在于/var/log/auth.log

> 题目分析/var/log/auth.log.1

### 1.有多少IP在爆破主机ssh的root帐号，如果有多个使用”,”分割

原本想查看ssh登陆日志后过滤包含root的内容

但是`grep "root"`报错

搜报错信息 我们可以使用 `grep -a "root"`

![image-20240319202248197](./images/01.webp)

根据**Failed password for root**我们可以跟进过滤

![image-20240319202848839](./images/02.png)

```
可知有 192.168.200.32,192.168.200.2,192.168.200.31

flag{192.168.200.2,192.168.200.32,192.168.200.31}
flag提交顺序居然要这样
```

### 2.ssh爆破成功登陆的IP是多少，如果有多个使用”,”分割

直接过滤 **Accepted password**

![image-20240319203641751](./images/03.png)

```
flag{192.168.200.2}
```

### 3.爆破用户名字典是什么？如果有多个使用”,”分割

![image-20240319212743438](./images/04.webp)

> 这里我的思考点是错的 一开始 想的爆破字典
> 就直接过滤了192.168.200.2
> 然后交了多次 然后全局看ssh日志文件

```
flag{user,hello,root,test3,test2,test1}
```

### 4.登陆成功的IP共爆破了多少次

- 查连接断开次数 **Connection closed by authenticating**

![image-20240319203537545](./images/05.webp)

```
flag{4}
```

### 5.黑客登陆主机后新建了一个后门用户，用户名是多少

- 查看/etc/passwd

![image-20240319204325663](./images/06.png)

能进行登陆的就只有 root、debian、test2

```
最终确定 主机后新建了一个test2后门用户
```

- 直接查看auth.log 过滤 **new user**亦可

![image-20240319205607646](./images/07.webp)

> 这题挺不错的 就是 美中不足的点是 flag的提交的顺序真的难受，
> 要按一定的顺序且是awk排的顺序

---

> 接下来就是跟着师傅使用awk、pwel环节

### 1.有多少IP在爆破主机ssh的root帐号，如果有多个使用”,”分割

`cat /var/log/auth.log.1 | grep -a "Failed password for root" | awk '{print $11}' | sort | uniq -c | sort -nr | more`

![image-20240319211908550](./images/08.webp)

### 2.ssh爆破成功登陆的IP是多少，如果有多个使用”,”分割

`cat /var/log/auth.log.1 | grep -a "Accepted " | awk '{print $11}' | sort | uniq -c | sort -nr | more`

![image-20240319212119501](./images/09.webp)

### 3.爆破用户名字典是什么？如果有多个使用”,”分割

`cat /var/log/auth.log.1 | grep -a "Failed password" |perl -e 'while($_=<>){ /for(.*?) from/; print "$1\n";}'|uniq -c|sort -nr`

![image-20240319212322450](./images/10.webp)

### 4.登陆成功的IP共爆破了多少次

`cat /var/log/auth.log.1 | grep -a "Failed password for root" | awk '{print $11}' | sort | uniq -c | sort -nr | more`

![image-20240319212520695](./images/11.webp)

---

#### 解释

`grep -a "Failed password for root" /var/log/auth.log.1`
该部分使用 grep 命令在文件 /var/log/auth.log.1 中查找包含字符串 “Failed password for root” 的行
 -a 选项表示以二进制模式处理文件，通常用于处理非文本文件

`awk '{print $11}'`
该部分使用 awk 命令从匹配到的行中提取出第11个字段，即IP地址
默认情况下，awk 以空格为字段分隔符，因此这里假设IP地址是在日志中的第11个字段

`sort`
 该部分使用 sort 命令对提取出的IP地址进行排序。这是为了让相同的IP地址相邻，以便后面的统计。

`uniq -c`
该部分使用`uniq -c`命令进行唯一性和计数，它会显示每个唯一的IP地址及其出现的次数
-c 选项用于显示每行重复出现的次数。

`sort -nr`
该部分使用 sort -nr 命令对计数结果进行排序，其中 -n 表示按数字顺序排序，-r 表示逆序（从高到低）排序
