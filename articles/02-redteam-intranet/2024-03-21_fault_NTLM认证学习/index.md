---
title: NTLM认证学习
author: fault
blog_name: fault's blog - 风起青萍末，云梦烟水间
blog_url: https://fault.thisis.host/
source_url: https://fault.thisis.host/2024/03/21/ntlm%E8%AE%A4%E8%AF%81%E5%AD%A6%E4%B9%A0
published_at: '2024-03-21'
archived_at: '2027-01-02'
category: 02-redteam-intranet
tags:
- 总结 1
- 年终总结 1
- 比赛wp 4
- 渗透测试 4
- Web 2
- Java各种注入 1
- Java 10
- 春秋云境 3
- IOT 1
- 域相关 4
- 日常 1
- Crypto 2
summary: 系统版本对LM和NTLM的支持 NTLM 认证 简介 NTLM是NT LAN Manager的缩写，NTLM是指telnet的一种验证身份方式，即问询/应答身份验证协议 认证流程 进行一个嫌弃自己的字好丑 这就是我理解的并且画的流程图
  用户登录客户端，进行本地认证 客户端首先在本地将当前用户的
license: 版权归原作者所有
content_hash: sha256:eddea233c54ef08b465156ccef6b592e477ddf4426bd28e7561fb3fcbef6afa0
---

> **原文标题**：NTLM认证学习
> **作者 / 博客**：fault（[fault's blog - 风起青萍末，云梦烟水间](https://fault.thisis.host/)）
> **原文链接**：<https://fault.thisis.host/2024/03/21/ntlm%E8%AE%A4%E8%AF%81%E5%AD%A6%E4%B9%A0>
> **发布日期**：2024-03-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 系统版本对LM和NTLM的支持

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240118194641.png)

## NTLM 认证

### 简介

NTLM是NT LAN Manager的缩写，NTLM是指telnet的一种验证身份方式，即问询/应答身份验证协议

### 认证流程

进行一个嫌弃自己的字好丑

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240117225706.png)

这就是我理解的并且画的流程图

1. 用户登录客户端，进行**本地认证**
2. 客户端首先在本地将当前用户的密码加密为HTLM Hash
3. 确认双方协议版本，客户端向服务器明文发送自己的账号
4. 服务器返回一个十六位随机数，也就是图中的challenge
5. 客户端需要使用本地的NTLM Hash来加密这个challenge并发回给服务器，也就是图中的response
6. 服务器将明文的用户名、challenge、response发给域控制器（DC
7. 域控制器用这个用户名在SAM密码管理库中找此用户对应的NTLM Hash
8. 用这个NTLM Hash来加密服务器发过来的与发给用户端一样的challenge，与服务器端传过来的response进行对比，如果相同，那么就认证成功

#### 本地认证

Windows不会储存用户的明文密码，而是将明文密码加密后储存在SAM中

本地认证的过程中，用户登录时，系统会自动将用户输入的明文密码加密为NTLM Hash，然后和SAM中的NTLM Hash进行比较

### NTLM Hash的生成

hhhh这个过程还算好吧，无非就是代码写了好多行突然发现可以五行之内解决）

```python
import hashlib,binascii

hash = hashlib.new('md4', "fault".encode('utf-16le')).digest()

print(hash)

print(binascii.hexlify(hash))
```

之前很迫切的没有用内置的方法去搞它，一直在那里进行一个手搓，嘛，最后的脚本在上面辣
]()
