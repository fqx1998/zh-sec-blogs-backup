---
title: 暴力破解 弱口令
author: Tubby Little Hero
blog_name: Tubby Little Hero
blog_url: https://tubby-little-hero.github.io/
source_url: https://tubby-little-hero.github.io/2025/07/21/%E6%9A%B4%E5%8A%9B%E7%A0%B4%E8%A7%A3%20%E5%BC%B1%E5%8F%A3%E4%BB%A4
published_at: '2025-07-21'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- web渗透
- 学习
summary: web渗透的暴力破解与弱口令
license: 版权归原作者所有
content_hash: sha256:81f09c398c517bd3e39d613fc5f0237f7adf655ddea118b56858600374d72ace
---

> **原文标题**：暴力破解 弱口令
> **作者 / 博客**：Tubby Little Hero（[Tubby Little Hero](https://tubby-little-hero.github.io/)）
> **原文链接**：<https://tubby-little-hero.github.io/2025/07/21/%E6%9A%B4%E5%8A%9B%E7%A0%B4%E8%A7%A3%20%E5%BC%B1%E5%8F%A3%E4%BB%A4>
> **发布日期**：2025-07-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 暴力破解

## 适用情况

暴力无法有效抵抗 对于输入密码没有输入错误上上限等情况

## 使用暴力破解破解kali用户密码

### 首先使用主机远程控制kali（使用ssh协议）

使用的是xshell实现

![image-20250806174128337](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806174128337.png)

#### 详细步骤：

打开kali虚拟机，在命令行输入

```
systemctl start ssh  #打开ssh服务
```

```
systemctl status ssh #运行ssh
```

![image-20250806174611312](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806174611312.png)

在这个状态下打开xshell

新建一个窗口 名称随意但是主机必须是所需要连接的虚拟机的IP地址

**注：**IP地址通过ifconfig查看

![image-20250806174836119](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806174836119.png)

然后连接成功之后输入用户名和密码即可

![image-20250806175115658](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806175115658.png)

出现如下画面即成功

![image-20250806175141885](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806175141885.png)

### 接下来在kali里利用自带的hydra进行暴力破解

1.在kali里创建一个密码字典（因为我们确认攻击的主机的用户名所以只需要密码字典）

![image-20250806175421310](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806175421310.png)

其中有一个是我们的正确密码

2.使用hydra开始暴力破解

![image-20250806175736143](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806175736143.png)

**注：**具体hydra语法可以使用hydra -help查看

## 使用暴力破解破解win10虚拟机的账户密码

### 使用远程控制在主机控制win10（rdp协议）

只需打开win10的远程控制即可

![image-20250806181340904](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806181340904.png)

在本机win+r输入mstsc 打开：

![image-20250806181501547](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806181501547.png)

然后在虚拟机的cmd中输入ipconfig得到IP地址输入

![image-20250806181556974](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806181556974.png)

因为我已经连过并且保存了用户名和密码直接连接成功 第一次需要用户名密码

![image-20250806181708422](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806181708422.png)

### 使用hydra暴力破解

![image-20250806182014028](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806182014028.png)

结果是失败了 但是如果将密码本换成单个密码可以成功 像这样

![image-20250806182116765](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806182116765.png)

我怀疑可能因为Windows密码有试错上限 如果密码本数量再少一点可能可行 我依然使用的kali的密码包字典password.txt

## 使用弱口令破解工具

![image-20250806182435738](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806182435738.png)

使用方法超级简单 但是需要**VC++ 2010 32位**这个依赖

### 应用界面：

![image-20250806182623908](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806182623908.png)

### 假如使用他来破解我的kali

目标是IP地址 导入账户和导入密码就是自己创建两个字典 账号和密码 然后开始检查就行 记得要选择协议端口

kali远程控制是22端口 ssh

我创建的两个字典：

![image-20250806183031403](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806183031403.png)

导入开始检查 运行结果：

![image-20250806183147126](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806183147126.png)

成功 Windows同理

## John工具

### 作用

不仅可以完成暴力破解弱口令等 还可以对各种哈希加密破解MD5 SHA-1等

### 操作演示（以MD5为例）：

1.首先加密一串明文：123456 得到密文为E10ADC3949BA59ABBE56E057F20F883E

![image-20250806183652833](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806183652833.png)

2.写入kali的一个密码本中，再把明文写入一个字典

![image-20250806183838929](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806183838929.png)

![image-20250806183947306](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806183947306.png)

3.使用John破解 注意使用的语法即可

![image-20250806184211593](C:\Users\ASUS\AppData\Roaming\Typora\typora-user-images\image-20250806184211593.png)
