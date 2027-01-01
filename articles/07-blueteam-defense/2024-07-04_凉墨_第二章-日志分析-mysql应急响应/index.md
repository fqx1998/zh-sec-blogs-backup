---
title: 第二章-日志分析-mysql应急响应
author: 凉墨
blog_name: Liangmo_sec
blog_url: https://liangmosec.github.io/
source_url: https://liangmosec.github.io/2024/07/04/%E7%AC%AC%E4%BA%8C%E7%AB%A0-%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90-mysql%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94
published_at: '2024-07-04'
archived_at: '2027-01-01'
category: 07-blueteam-defense
tags: []
summary: 简介1234567by:https://xj.edisec.net/challenges/23mysql应急响应 ssh账号 root 密码 xjmysqlssh env.xj.edisec.net -p xxxxx1.黑客第一次写入的shell
  flag{关键字符串} 2.黑客反弹shell的ip flag{ip}3...
license: 版权归原作者所有
content_hash: sha256:3c669d66690d86d2b32c3f750a770c43aa9100ebc7762326e3866679c61074d5
---

> **原文标题**：第二章-日志分析-mysql应急响应
> **作者 / 博客**：凉墨（[Liangmo_sec](https://liangmosec.github.io/)）
> **原文链接**：<https://liangmosec.github.io/2024/07/04/%E7%AC%AC%E4%BA%8C%E7%AB%A0-%E6%97%A5%E5%BF%97%E5%88%86%E6%9E%90-mysql%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94>
> **发布日期**：2024-07-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 简介

```
by:https://xj.edisec.net/challenges/23
mysql应急响应 ssh账号 root  密码 xjmysql
ssh env.xj.edisec.net  -p xxxxx
1.黑客第一次写入的shell flag{关键字符串}
2.黑客反弹shell的ip flag{ip}
3.黑客提权文件的完整路径 md5 flag{md5} 注 /xxx/xxx/xxx/xxx/xxx.xx
4.黑客获取的权限 flag{whoami后的值}
```

### 1.黑客第一次写入的shell flag{关键字符串}

`find / -name "*.php"|xargs grep "eval("`

![image-20240704200347159](./images/01.png)

![image-20240704200407664](./images/02.png)

```
查看文件得到flag
flag{ccfda79e-7aa1-4275-bc26-a6189eb9a20b}
```

### 2.黑客反弹shell的ip flag{ip}

`cat /var/log/apache2/access.log`

探查日志

![image-20240704204029006](./images/03.webp)

可以看到 写了一个 1.sh 进去 且 bash运行了这个命令
解码或者直接查看文件，是一个反弹shell的payload

![image-20240704204203848](./images/04.png)

```
flag{192.168.100.13}
```

### 3.黑客提权文件的完整路径 md5 flag{md5}

#### udf提权

UDF（Userdefined function）可翻译为用户自定义函数，其为 mysql 的一个拓展接口，可以为 mysql 增添一些函数。比如 mysql 一些函数没有，我就使用 UDF 加入一些函数进去，那么我就可以在 mysql 中使用这个函数了

> 条件：
>
> 获取了MySQL控制权：获取到账号密码，并且可以远程连接
>
> 获取到的账户具有写入权限，即secure_file_priv值为空
>
> 什么情况下需使用mysql提权？
>
> 拿到了mysql的权限，但是没拿到mysql所在服务器的任何权限，通过mysql提权，将mysql权限提升到操作系统权限

提权 首先需要知道密码 尝试是否有文件泄露出密码

`find / -name "*.php" | xargs grep "root"`

![image-20240704204524180](./images/05.webp)

登录到数据库 探查是否具备条件

`show global variables like '%secure%';`

![image-20240704205408473](./images/06.png)

查到secure_file_priv字段为空，具有写入权限
一般进行了提权，一定会在/usr/lib/mysql/plugin/目录下留下痕迹

![image-20240704205809919](./images/07.webp)

```
flag{b1818bde4e310f3d23f1005185b973e7}
```

### 4.黑客获取的权限 flag{whoami后的值}

`ps -aux`

![image-20240704210545999](./images/08.webp)

![image-20240704211056716](./images/09.png)

```
查看进程权限 可知 黑客获取的权限为mysql
flag{mysql}
```
