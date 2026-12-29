---
title: 2023蓝帽杯初赛取证wp
author: w3nx1z1
blog_name: w3nx1z1
blog_url: https://w3nx1z1.github.io/
source_url: https://w3nx1z1.github.io/posts/96c5cf9c.html
published_at: '2023-09-13'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- w3nx1z1
summary: 2023年蓝帽杯初赛取证wp手机06.该镜像是用的什么模拟器？[答题格式:天天模拟器]一眼雷电 雷电模拟器 07.该镜像中用的聊天软件名称是什么？[答题格式:微信]将三个vmdk文件拖进火眼进行分析 找到一个聊天软件 与你 08.聊天软件的包名是？[答题格式:com.baidu.ces]直接搜hhh
  com.uneed...
license: 版权归原作者所有
content_hash: sha256:902f9b203cc3fc1fe2071ce5c24a94203ed4f7c660685ebf8ca182822de287e8
---

> **原文标题**：2023蓝帽杯初赛取证wp
> **作者 / 博客**：w3nx1z1（[w3nx1z1](https://w3nx1z1.github.io/)）
> **原文链接**：<https://w3nx1z1.github.io/posts/96c5cf9c.html>
> **发布日期**：2023-09-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 2023年蓝帽杯初赛取证wp

## 手机

### 06.该镜像是用的什么模拟器？[答题格式:天天模拟器]

一眼雷电

![image-20230919232830871](./images/01.webp)

```
雷电模拟器
```

### 07.该镜像中用的聊天软件名称是什么？[答题格式:微信]

将三个vmdk文件拖进火眼进行分析 找到一个聊天软件

![image-20230920223249341](./images/02.webp)

```
与你
```

### 08.聊天软件的包名是？[答题格式:com.baidu.ces]

直接搜hhh

![image-20230920225745076](./images/03.webp)

```
com.uneed.yuni
```

### 09.投资理财产品中，受害人最后投资的产品最低要求投资多少钱？[答题格式:1万]

![image-20230920230536139](./images/04.webp)

```
5万
```

### 10.受害人是经过谁介绍认识王哥？[答题格式:董慧]

![image-20230920230623912](./images/05.webp)

```
华哥
```

## 计算机

### 11.请给出计算机镜像pc.e01的SHA-1值？[答案格式：字母小写]

![image-20230915153259619](./images/06.webp)

```
ea9dcc3d43df4c6448bb56e7ac820619d66fe821
```

### 12.给出pc.e01在提取时候的检查员？[答案格式：admin]

![image-20230917231807642](./images/07.webp)

```
pgs
```

### 13.请给出嫌疑人计算机内IE浏览器首页地址？[答案格式：<http://www.baidu.com]>

```
http://global.bing.com/?scope=web&mkt=en-US&FORM=QBRE
```

![image-20230917225110469](./images/08.webp)

### 14.请给出嫌疑人杨某登录理财网站前台所用账号密码？[答案格式：root/admin]

### 15.请给出嫌疑人电脑内pdf文件默认打开程序的当前版本号？[答案格式：xxxx(xx)]

![image-20230917231314046](./images/09.webp)

```
2023春季更新(14309)
```

### 16.请给出嫌疑人计算机内文件名为“C盘清理.bat”的SHA-1？[答案格式：字母小写]

先将这个文件 从虚拟机中提取出来

直接放在火眼中进行分析 找到`C盘清理.bat` 直接计算哈希

![image-20230919222021755](./images/10.webp)

```
24CFCFDF1FA894244F904067838E7E01E28FF450
```

### 17.请给出嫌疑人Vera Crypt加密容器的解密密码？[答案格式：admin!@#]

取证大师 直接全剧搜索密码 可以找到一个`密码.txt`

![image-20230919223305940](./images/11.webp)

### 18.请给出嫌疑人电脑内iSCSI服务器对外端口号？[答案格式：8080]

之后看wp才明白 仿真起的计算机中有一个`starwind` 软件

![image-20230919225344826](./images/12.webp)

与服务器的端口号有关系 找到这个软件并运行 就可以看到端口号

![image-20230919225501908](./images/13.webp)

```
3261
```

### 19.请给出嫌疑人电脑内iSCSI服务器CHAP认证的账号密码？[答案格式：root/admin]

![image-20230919230706961](./images/14.webp)

从软件中看出 CHAP认证的账户名是`user` 导出starwind的文件夹 直接全局搜索账户名 找到密码

![image-20230919230645883](./images/15.webp)

```
panguite.com
```

### 20.分析嫌疑人电脑内提现记录表，用户“mi51888”提现总额为多少？[答案格式：10000]

17题找到了 vc容器密码 接下来找一下vc容器 发现`20134133datqwer.txt`的大小是2gb 很可能是vc容器

尝试进行挂载

![image-20230919232540905](./images/16.webp)

挂载出很多excel表格 找到提现记录表格 在里面筛选出`mi518888`的提现记录 在求和即可

![image-20230919232701378](./images/17.webp)

```
1019
```

## 内存

### 21.请给出计算机内存创建北京时间？[答案格式：2000-01-11 00:00:00]

```
.\volatility.exe -f .\memdump.mem imageinfo
```

![image-20230915141725330](./images/18.webp)

```
2023-06-21 01:02:27
```

### 22.请给出计算机内用户yang88的开机密码？[答案格式：abc.123]

![image-20230915142218823](./images/19.webp)

```
3w.qax.com
```

### 23.提取内存镜像中的USB设备信息，给出该USB设备的最后连接北京时间？[答案格式：2000-01-11 00:00:00]

两种方法

#### 法一：直接取证软件梭

![image-20230915143329000](./images/20.webp)

但是这里需要注意 内存镜像制作完的时间是`2023-06-21 01:02:27` 因此对于内存镜像来说 usb插拔的时间不能超过这个内存镜像制作好的时间

所以 usb最后连接的北京时间是

```
2023-06-21 01:01:25
```

#### 法二：vol进行查取

```
.\volatility.exe -f .\memdump.mem --profile=Win7SP1x64  printkey -K "ControlSet001\Enum\USBSTOR"
```

![image-20230915143942225](./images/21.webp)

但是这里需要注意 `UTC` 是世界统一时间 而北京时间是`UTC +0800` 这里的时间表示法是`UTC +0000` 所以北京时间要在查取到的时间的基础上加8h 也就是

```
2023-06-21 01:01:25
```

### 24.请给出用户yang88的LMHASH值？

![image-20230915144924733](./images/22.webp)

![image-20230915144938875](./images/23.webp)

```
aad3b435b51404eeaad3b435b51404ee
```

### 25.请给出用户yang88访问过文件“提现记录.xlsx”的北京时间？[答案格式：2000-01-11 00:00:00]

```
.\volatility.exe -f .\memdump.mem --profile=Win7SP1x64  hashdump
```

![image-20230826115350136](./images/24.webp)

```
2023-06-21 00:29:16
```

### 26.请给出“VeraCrypt”最后一次执行的北京时间？[答案格式：2000-01-11 00:00:00]

```
.\volatility.exe -f .\memdump.mem --profile=Win7SP1x64  pslist | findstr "Vera"
# 列出该内存的所有进程信息
或
.\volatility.exe -f .\memdump.mem --profile=Win7SP1x64 userassist
# 提取出内存中记录的 当时正在运行的程序有哪些，运行过多少次，最后一次运行的时间等信息
```

![image-20230915145823193](./images/25.webp)

![image-20230915150248535](./images/26.webp)

同样 因为是北京时间 所以要加8h

```
2023-06-21 00:47:41
```

### 27.分析内存镜像，请给出用户在“2023-06-20 16:56:57 UTC+0”访问过“维斯塔斯”后台多少次？[答案格式:10]

使用AXIOM对内存镜像进行分析

![image-20230826131337118](./images/27.webp)

可以发现是访问了后台url两次

```
2
```

### 28.请给出用户最后一次访问chrome浏览器的进程PID？[答案格式：1234]

```
.\volatility.exe -f .\memdump.mem --profile=Win7SP1x64  pslist | findstr "chrome"
```

![image-20230915152827252](./images/28.webp)

看时间 最后一次访问的PID是

```
2456
```

## 服务器

### 29.分析涉案服务器，请给出涉案服务器的内核版本？[答案格式：xx.xxx-xxx.xx.xx]

![image-20230920231522483](./images/29.webp)

```
3.10.0-957.el7.x86_64
```

### 30.分析涉案服务器，请给出MySQL数据库的root账号密码？[答案格式：Admin123]

仿真起服务器 连上xshell 先看一下有无宝塔

![image-20230922113038389](./images/30.webp)

有 改下密码 等宝塔看看

在`/www/wwwroot/v9.licai.com/config` 下找到一个`database.php` 其中的所有数据库信息都是用env这个函数表示的 在宝塔文件夹中找一找有关env的文件

![image-20230922113203692](./images/31.webp)

在`/www/wwwroot/v9.licai.com` 下有个`.env`

![image-20230922113616597](./images/32.webp)

找到密码

```
ff1d923939ca2dcf
```

### 31.分析涉案服务器，请给出涉案网站RDS数据库地址？[答题格式: xx-xx.xx.xx.xx.xx]

RDS数据库其实就是阿里云的数据库

```
阿里云关系型数据库RDS（Relational Database Service）是一种可弹性伸缩的在线数据库服务，基于阿里云分布式文件系统和SSD盘高性能存储，采用双机热备，数据多副本冗余及自动备份机制。
RDS支持MySQL、SQL Server、PostgreSQL、PPAS（Postgre Plus Advanced Server，高度兼容Oracle数据库）和MariaDB TX引擎，并且提供了容灾、备份、恢复、监控、迁移等方面的全套解决方案。
```

所以答案就在 上一题找到的有关数据库的信息中

```
pc-uf6mmj68r91f78hkj.rwlb.rds.aliyuncs.com
```

### 32.请给出涉网网站数据库版本号? [答题格式: 5.6.00]

在`/www/server`下 有很多有关数据库的文件夹 在里面找到mysql的 在`version.pl`中 找到版本

![image-20230922115027774](./images/33.png)

```
5.7.40
```

或者直接命令行

```
mysql -Version
```

### 33.请给出嫌疑人累计推广人数？[答案格式：100]

大体思路是使用火眼的数据库工具还原数据库 建立本地连接——使用navicat将viplicai数据库保存为sql格式数据库——仿真服务器——navicat使用ssh连接服务器——将还原出的数据库部署到服务器上——在宝塔中建立域名规则访问网站

![image-20230923195955857](./images/34.webp)

将给出的xb后缀阿里云数据库文件放到火眼的数据库分析工具中 成功还原出数据库信息 找到重构网站所需的viplicai数据库 进行解析 建立本地连接

![image-20230923200230469](./images/35.webp)

![image-20230923200329467](./images/36.webp)

得到建立了本地连接的端口 用户名 密码

![image-20230923200527014](./images/37.webp)

成功使用navicat建立本地连接 再将viplicai数据库 转储为sql文件`viplicai.sql`

这里学到一个点 mysql数据库绕过密码

[linux mysql8免密登录](https://blog.csdn.net/weixin_44156366/article/details/104960518?ops_request_misc=&request_id=&biz_id=102&utm_term=linux%E7%BB%95%E8%BF%87mysql8%E5%AF%86%E7%A0%81&utm_medium=distribute.pc_search_result.none-task-blog-2~all~sobaiduweb~default-3-104960518.142%5Ev94%5Einsert_down28v1&spm=1018.2226.3001.4187)

![image-20230923203822975](./images/38.webp)

```
vim /etc/my.cnf
```

![image-20230923203944160](./images/39.png)

再加上一个小点 因为我们后面需要ssh连上服务器 再将刚刚保存的viplicai.sql文件 迁移到服务器中 在这个服务器中 又是mysql8的高版本 需要注意在数据迁移过程中的大小写敏感问题

因此 在`my.cnf`文件配置中再加上一条

```
lower_case_table_names = 1
```

[MySQL 数据迁移中 lower_case_table_names 参数影响](https://blog.csdn.net/qq_42768234/article/details/125002150?ops_request_misc=&request_id=&biz_id=102&utm_term=lower_case_table_names=1%E7%9A%84%E4%BD%9C%E7%94%A8&utm_medium=distribute.pc_search_result.none-task-blog-2~all~sobaiduweb~default-2-125002150.142%5Ev94%5Einsert_down28v1&spm=1018.2226.3001.4187)

接下来 navicat中使用ssh连接服务器 在将运行sql文件 将viplicai.sql转移到服务器上

![image-20230923211014078](./images/40.webp)

![image-20230923211030336](./images/41.webp)

在登陆mysql服务 就可以看到vip.licai.com数据库了

再次修改`.env`的内容 将网站使用的数据库改成我们添加的vip.licai.com数据库 host改为localhost

在分析计算机时 在嫌疑人浏览器的历史记录中 找到了目标网站的后台登陆网址(其实在内存镜像中也有)

![image-20230923212116486](./images/42.webp)

在宝塔中新建一个域名规则

![image-20230923214827915](./images/43.webp)

访问成功

![image-20230923214911758](./images/44.webp)

但是密码是处于加密状态 找到登陆的源码

```
/www/wwwroot/v9.licai.com/app/Http/Controllers/Admin/LoginController.php
```

直接将验证密码这一部分的源码注释掉 改成任意密码登陆

![image-20230923221500578](./images/45.webp)

但还会有一个登陆时间的限制

![image-20230923221640050](./images/46.webp)

直接将这一部分代码 删掉就好

![image-20230923221726830](./images/47.webp)

成功登陆

![image-20230923221849390](./images/48.webp)

直接搜yang88(嫌疑人)

![image-20230924195955022](./images/49.webp)

```
69
```

### 34.请给出涉案网站后台启用的超级管理员?[答题格式:abc]

![image-20230924181112325](./images/50.webp)

```
admin
```

### 35.投资项目“贵州六盘水市风力发电基建工程”的日化收益为？[答题格式:1.00%]

![image-20230924193137000](./images/51.webp)

```
4.00%
```

### 36.最早访问涉案网站后台的IP地址为[答题格式:8.8.8.8]

![image-20230924193441618](./images/52.webp)

```
183.160.76.194
```

### 37.分析涉案网站数据库或者后台VIP2的会员有多少个[答案格式:100]

![image-20230924194259413](./images/53.webp)

由图可知 VIP2的会员等级是3

![image-20230924194438213](./images/54.webp)

一共是20个

### 38.分析涉案网站数据库的用户表中账户余额大于零且银行卡开户行归属于上海市的潜在受害人的数量为[答题格式:8]

搜索上海 找到两个人 在查看具体信息 账户中的余额都大于0

![image-20230924194743782](./images/55.webp)

```
2
```

### 39.分析涉案网站数据库或者后台，统计嫌疑人的下线成功提现多少钱？[答题格式:10000.00]

![image-20230924200016232](./images/56.webp)

```
128457.00
```

### 40.分析涉案网站数据库或者后台受害人上线在平台内共有下线多少人？[答题格式:123]

由案情可知 上线就是嫌疑人yang88 其邀请码是513935

![image-20230924200244616](./images/57.webp)

将成员表导出 对邀请码进行排序 选出邀请码为`513935`的人员 一共17个

```
17
```

### 41.分析涉案网站数据库或者后台网站内下线大于2的代理有多少个？[答题格式:10]

在member.xlsx中邀请码那一列导出 先算出重复出现的次数

要用到countif函数

[excel算出重复次数](https://blog.csdn.net/en_joker/article/details/106634116?ops_request_misc=&request_id=&biz_id=102&utm_term=%E5%A6%82%E4%BD%95%E4%BD%BF%E7%94%A8excel%E8%AE%A1%E6%95%B0%20%E8%BF%94%E5%9B%9E%E6%AF%8F%E4%B8%AA%E6%95%B0%E5%AD%97%E5%87%BA%E7%8E%B0%E7%9A%84%E6%AC%A1%E6%95%B0&utm_medium=distribute.pc_search_result.none-task-blog-2~all~sobaiduweb~default-5-106634116.142%5Ev94%5Einsert_down28v1&spm=1018.2226.3001.4449)

![image-20230924205535455](./images/58.webp)

在对次数这一列 进行排序 可以看到次数大于3的邀请码一共有60个

![image-20230924205628233](./images/59.webp)

所以满足条件的代理一共有60个

### 42.分析涉案网站数据库或者后台网站内下线最多的代理真实名字为[答题格式:张三]

接上一题 由上表可以知道使用次数最多的邀请码是617624 也就是说下线最多的代理的邀请码是617624 直接在数据库中搜索 找到对应代理

![image-20230924210022304](./images/60.webp)

```
骆潇原
```

### 43.分析涉案网站数据库或者后台流水明细，本网站总共盈利多少钱[答题格式:10,000.00]

使用sql语句直接在数据库中进行查询

```
select (SELECT sum(moneylog_money) FROM moneylog WHERE moneylog_status='+')-(SELECT sum(moneylog_money) FROM moneylog WHERE moneylog_status='-')
```

![image-20230924212640350](./images/61.webp)

```
15078796.38
```
