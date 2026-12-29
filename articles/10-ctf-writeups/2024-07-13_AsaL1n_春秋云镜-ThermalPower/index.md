---
title: 春秋云镜-ThermalPower
author: AsaL1n
blog_name: A day in AsaL1n
blog_url: https://asal1n.github.io/
source_url: https://asal1n.github.io/2024/07/14/%E6%98%A5%E7%A7%8B%E4%BA%91%E9%95%9C-ThermalPower
published_at: '2024-07-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 春秋云镜-ThermalPower外网使用nmap扫描所给的web服务 访问8080 使用dirsearch扫描泄露文件 确定是heapdump泄露 下载泄露文件 分析得到shirokey 1algMode = CBC, key
  = QZYysgMYhG6/CzIJlVpR2g==, algName = AES shi...
license: 版权归原作者所有
content_hash: sha256:6c43ec0a77bdae5775eb7b2aba554c12fa6607819b13c005e12349216f815835
---

> **原文标题**：春秋云镜-ThermalPower
> **作者 / 博客**：AsaL1n（[A day in AsaL1n](https://asal1n.github.io/)）
> **原文链接**：<https://asal1n.github.io/2024/07/14/%E6%98%A5%E7%A7%8B%E4%BA%91%E9%95%9C-ThermalPower>
> **发布日期**：2024-07-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 外网

使用nmap扫描所给的web服务

![image-20240714134403217](./images/01.webp)

访问8080

![image-20240714134451003](./images/02.webp)

使用dirsearch扫描泄露文件

![image-20240714134934556](./images/03.webp)

确定是heapdump泄露 下载泄露文件

![image-20240714135156293](./images/04.webp)

分析得到shirokey

```
algMode = CBC, key = QZYysgMYhG6/CzIJlVpR2g==, algName = AES
```

shiro attack一把梭

![image-20240714135335780](./images/05.webp)

![image-20240714135349224](./images/06.webp)

得到flag1

![image-20240714135425356](./images/07.webp)

弹shell出来 搭建代理

![image-20240714135815211](./images/08.webp)

走代理的扫描有点问题 还是上传之后扫描

![image-20240714141448245](./images/09.webp)

## 172.22.17.6:21

存在一个ftp服务 可以匿名登录

```
proxychains ftp 172.22.17.6
```

连接很不稳定 直接使用浏览器访问

![image-20240714142824089](./images/10.webp)

在SCADA 得到一个用户密码

```
WIN-SCADA: 172.22.26.xx
Username: Administrator
Password: IYnT3GyCiy3
```

fscan扫描 查看

![image-20240714143013331](./images/11.webp)

注意到有一个内部员工通讯录和一个火创能源内部通知

![image-20240714143210520](./images/12.webp)

注意到初始账号密码格式 scada工程师只有这些

![image-20240714143340836](./images/13.png)

也就是这些密码

```
chenhua/chenhua@0813
zhaoli/zhaoli@0821
wangning/wangning@0837
zhangling/zhangling@0871
zhangying/zhangying@0888
wangzhiqiang/wangzhiqiang@0901
chentao/chentao@0922
zhouyong/zhouyong@0939
lilong/lilong@1046
liyumei/liyumei@1048
```

尝试登录

```
chenhua/chenhua@0813
```

成功登录

![image-20240714143856308](./images/14.webp)

不过是低权限 需要提权到高权限

可惜不出网 没法直接用msf提权

![image-20240714144424090](./images/15.webp)

查看权限

![image-20240714150146895](./images/16.png)

需要提权 没啥思路 看看wp

### 注册表 SAM 转储

环境问题 我复现不成功

```
cd Desktop
Import-Module .\SeBackupPrivilegeUtils.dll
Import-Module .\SeBackupPrivilegeCmdLets.dll
Set-SeBackupPrivilege
Get-SeBackupPrivilege
Copy-FileSeBackupPrivilege C:\Users\Administrator\flag\flag02.txt C:\Users\chenhua\Desktop\flag02.txt -Overwrite
```

## 172.22.26.11

有账号密码 直接远程连接桌面

登上去开锅炉得到flag

![image-20240714153904289](./images/17.webp)

## 勒索加密文件

取出来里面几个被加密的文件

pem转成私钥[SSL在线工具-RSA公私钥PEM转换XML-RSA公私钥XML转换PEM-在线RSA格式转换-SSLeye官网](https://www.ssleye.com/ssltool/pem_xml.html)

![image-20240714155504061](./images/18.webp)

然后aes解密即可

![image-20240714160449137](./images/19.webp)

![image-20240714160455178](./images/20.webp)
