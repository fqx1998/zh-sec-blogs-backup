---
title: 第二章 日志分析-mysql应急响应
author: T1ng
blog_name: T1ngの摆烂日常
blog_url: https://t1ng-t1ng.github.io/
source_url: https://t1ng-t1ng.github.io/posts/450ee0b
published_at: '2025-03-14'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- 玄机
summary: T1ng‘s Blog
license: 版权归原作者所有
content_hash: sha256:3ce437ab69264fac8c74d618f7c50a39521377321dd2a6fe5ca53dcec908dce5
---

> **原文标题**：第二章 日志分析-mysql应急响应
> **作者 / 博客**：T1ng（[T1ngの摆烂日常](https://t1ng-t1ng.github.io/)）
> **原文链接**：<https://t1ng-t1ng.github.io/posts/450ee0b>
> **发布日期**：2025-03-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
mysql应急响应 ssh账号 root  密码 xjmysql
ssh env.xj.edisec.net  -p xxxxx
1.黑客第一次写入的shell flag{关键字符串}
2.黑客反弹shell的ip flag{ip}
3.黑客提权文件的完整路径 md5 flag{md5} 注 /xxx/xxx/xxx/xxx/xxx.xx
4.黑客获取的权限 flag{whoami后的值}
```

首先了解一下mysql的日志位于`/var/log/mysql`下

写入的shell位置应该为于`/var/www/html`，shell的关键词应该为`eval`

```
find ./ -name "*.php" | xargs grep "eval"
```

发现sh.php文件，cat查看一下

![/posts/450ee0b/images/51ff147b944eb8a82aeb1861fca0281f.png](./images/01.webp)

第一问：flag{ccfda79e-7aa1-4275-bc26-a6189eb9a20b}

进入`/var/log/mysql`位置，

![/posts/450ee0b/images/bc11bfb58613e0263d53bc970771ecc7.png](./images/02.webp)

发现只有一个错误文件，查看一下

![/posts/450ee0b/images/3b1b782347e6c39b8b19d9915da9b823.png](./images/03.webp)

发现在`/tmp`目录下还有一个`1.sh`文件，切换到`/tmp`目录查看一下

![/posts/450ee0b/images/beecca32f51555aad9cee9e1854ee1ed.png](./images/04.webp)

找到了反弹shell的ip地址
第二问：flag{192.168.100.13}

既然用户已经进行了提权，首先考虑mysql的账号密码是否泄露，尝试在`/var/www/html`目录下找一下

```
find ./ -name "*.php" | xargs grep "root"
```

![/posts/450ee0b/images/a5b57034955037ee97fd12e25ed6581f.png](./images/05.webp)

连接数据库

```
mysql -uroot -p334cc35b3c704593
```

首先检查一下是否是UDF提权，UDF提权的条件是`secure_file_priv`的值为空，检查一下环境变量

```gdscript3
show global variables like 'secure_file_priv';
```

![/posts/450ee0b/images/da31f11f3dbc2e9c7e327c50c416e275.png](./images/06.webp)

确认是UDF提权，UDF提权会在`/usr/lib/mysql/plugin`位置留下`def.so`文件，检查一下是否有

![/posts/450ee0b/images/221804ac859288709b9681d2883ac7f7.png](./images/07.png)

得到完整路径，计算一下md5

```
echo -n '/usr/lib/mysql/plugin/udf.so' | md5sum
```

第三问：flag{b1818bde4e310f3d23f1005185b973e7}

黑客进行了提权会写入自定义函数，再使用自定义函数进行命令执行，可知获得的权限
由上面的`error.log`日志可知，写入了`mysql.func`中

![/posts/450ee0b/images/2b476604a835475455f21efa71c9f507.png](./images/08.webp)

```
mysql -uroot -p334cc35b3c704593
select* from mysql.func;
select sys_eval('whoami');
```

![/posts/450ee0b/images/365782e312009c879e556316fb5df84d.png](./images/09.webp)

第四问：flag{mysql}
