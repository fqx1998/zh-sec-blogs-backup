---
title: PKU Geekgame 4th Write Up
author: Tianz
blog_name: Tianz's Blog
blog_url: https://gendo.dpdns.org/
source_url: https://gendo.dpdns.org/PKU-Geekgame-4th-Write-Up
published_at: '2025-10-02'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF
summary: 时隔一年的wp，谨记过往的高中生活，今年5th居然还没通知(lll￢ω￢) 官方wp 签到81个txt里慢慢找flag. Misc清北问答Q1 直接搜索引擎里找就有照片 贺清华大学建校100周年Q2 同样搜索引擎，随便张图看看链接就行
  pku-lostangel.oss-cn-beijing.aliyuncs.comQ...
license: 版权归原作者所有
content_hash: sha256:4eece13dbcea96935d0120b3a8c941380914f18d6eacd7bec17bce9c6480ce4e
---

> **原文标题**：PKU Geekgame 4th Write Up
> **作者 / 博客**：Tianz（[Tianz's Blog](https://gendo.dpdns.org/)）
> **原文链接**：<https://gendo.dpdns.org/PKU-Geekgame-4th-Write-Up>
> **发布日期**：2025-10-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

时隔一年的wp，谨记过往的高中生活，今年5th居然还没通知(lll￢ω￢)

[官方wp](https://github.com/PKU-GeekGame/geekgame-4th)

# 签到

81个txt里慢慢找flag.

# Misc

## 清北问答

Q1 直接搜索引擎里找就有照片 `贺清华大学建校100周年`
Q2 同样搜索引擎，随便张图看看链接就行 `pku-lostangel.oss-cn-beijing.aliyuncs.com`
Q3 Windows直接下一个德语键盘，数数 `12`
Q4 看仓库package-lock.json `5.2.1` 嘿嘿
Q5 知らない 其实是有pactl命令的，但不知道，但确实查到了按立方来确定强度，但声学里的dB定义居然和正常定义（强度）不一样所以这道题gg了,差了一半

功率/强度定义：
$$L_{dB}=10 \log_{10} {\frac{P_1}{P_0}}$$

声学定义：
$$L_p=20 \log_{10} {\frac{p_{rms}}{p_{ref}}}dB$$
其中$p_{ref}$为人类对声音能够感知的阈值下限，采用$20\mu Pa$
Q6 经典图寻，搜索七星公馆，慢慢看河桥找就行，没想到是从百度街景截的 `通州北关`

## 大模型模型虎视眈眈

也算是顺应新形势的题了，凑一下prompt，Flag1简单凑一下200就行，Flag2后面构造让llm输出Flag1的prompt就行。

## TAS概论大作业

直接找[录像](https://tasvideos.org/)，转写一下FM2格式就行
Flag2也一样
Flag3是pwn，不会ACE

## 新穷铁道

看HEX就可以看到拼了一段文本，就是email格式eml，拆出来eml
有quoted-printable编码，找工具处理一下，得到

```txt
The path twists and bends, like a pigpen that never ends.
```

猪圈密码，经典了
Encoded Flag 部分是quoted-printable编码和base64的混合
跳着编的，拆开组起来就行

```txt
jkcx{UXLVCNwrnaXowZpKHDNFRDanGIAsvzkc}
```

很flag了，不知道后面班次表有什么用
拿二阶段提示了
神奇车次图为猪圈密码，还有神奇分隔符，太有脑洞了……
解出来`vigenerekey||ezcrypto`
维吉尼亚密码,套一下密钥就行
flag{WISHYOuaplEasAnTJOURNEywITHerail}

## 熙熙攘攘我们的天才吧

串流，有pcap和log 看看就知道是sunshine
Flag1找keyboard的keycode手抄ASCII，解出
Flag2拿wireshark解码看看UDP流量，找到对应端口知道RTP协议，懒得解码了
Flag3是音频，差不多，都要看源码，但猜猜也知道纯数字是DTMF编码，玩无线电玩的

# Web

## 验证码

Flag1随便找个插件copy就行
Flag2还反调试，把breakpoints关了就行
把元素copy下来解析一下就行

没了，高中也就会点misc，不知道的还要用gpt查
