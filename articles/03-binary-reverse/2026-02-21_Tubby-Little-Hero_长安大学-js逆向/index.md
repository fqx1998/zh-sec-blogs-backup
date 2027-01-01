---
title: “长安大学”js逆向
author: Tubby Little Hero
blog_name: Tubby Little Hero
blog_url: https://tubby-little-hero.github.io/
source_url: https://tubby-little-hero.github.io/2026/02/21/%E2%80%9C%E9%95%BF%E5%AE%89%E5%A4%A7%E5%AD%A6js%E9%80%86%E5%90%91%E2%80%9D
published_at: '2026-02-21'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- js逆向
- 实战
summary: js逆向
license: 版权归原作者所有
content_hash: sha256:4568ce58583dbf2c25c8955261c2f6633fed02cd2211f03a0c4831cd0c91c779
---

> **原文标题**：“长安大学”js逆向
> **作者 / 博客**：Tubby Little Hero（[Tubby Little Hero](https://tubby-little-hero.github.io/)）
> **原文链接**：<https://tubby-little-hero.github.io/2026/02/21/%E2%80%9C%E9%95%BF%E5%AE%89%E5%A4%A7%E5%AD%A6js%E9%80%86%E5%90%91%E2%80%9D>
> **发布日期**：2026-02-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

长安大学JS 逆向

## 一、报告概述

### 1.1 分析目标

本次分析针长安大学统一身份认证平台登录接口的密码加密逻辑进行 JS 逆向，还原前端密码加密流程，验证加密

### 1.2 分析环境

- 浏览器调试工具：Chrome DevTools（断点调试、控制台执行）
- 运行环境：Node.js v16+
- 依赖库：CryptoJS（前端加密核心库）

## 二、加密逻辑逆向过程

### 2.1 加密入口定位

通过查找 `encrypt` 关键字找到密码加密的 js 文件

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=OTU4ZTZjZDM2ZmQ5Mjc3ZjA0NTg1NTBmYTY5M2VkZDRfSVlkTnZoN3lCdHFob24xbnY0aFJ5UjRoTWtuQVYwVVRfVG9rZW46WEtZVmJma2xyb0drSFh4R3RmVWNGTlRpbldmXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)

在该位置截断，发现登录停下来了说明找对了

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=MTVkZDQyZmViZjk2ZmJlZmNkZWRkZTk4MTEyYWFiMDlfNURFUmYzRk9pTzlFd3o0R2lZbXpOZ3NGdUlOOEo1SWVfVG9rZW46VWsyZ2JicVp3b25QUXF4NDdCYWNVRXRKbm1nXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)

继续跟进函数

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=NjU1YWQ4MjZkM2Y0ZmRhZDBmZjE0MTNmZDY5NDdhMzhfNFNGRDZRcTZ5REIzbGlFaDU0eW5NZGV0NVJFSmlONW9fVG9rZW46UkRFTWJiaXNab3lwYml4eGhJeWNOUGVXblVmXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)

定位到密码加密的核心入口函数为 `encryptPassword(n, f)`：

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=N2EyNGNkZjU5NzI0ZWJkZTEwYmU0Zjg0Njg5YjVlYzNfM2xldlNCNFE2VUo5bFM5WU44WDBCNXBVMldOdDB4a0dfVG9rZW46S3Z1Y2JTMEpQbzAySGJ4a2d5VGNLeGJMbmRjXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)

- 参数 `n`：原始密码（示例值：`1111`）
- 参数 `f`：加密盐值（示例值：`TMLE9qDpvBaRKnVt`）
- 函数作用：调用底层 `encryptAES` 函数完成最终加密，包含异常捕获逻辑，加密失败时直接返回原始密码。

### 2.2 核心函数拆解

#### （1）随机字符串生成函数 `randomString(n)`

```
const $aes_chars = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefhijkmnprstwxyz2345678";const aes_chars_len = $aes_chars.length;function randomString(n) {var f = "";for (i = 0; i < n; i++) {
    f += $aes_chars.charAt(Math.floor(Math.random() * aes_chars_len));}return f;}
```

- 字符集：排除易混淆字符（I、O、l、0），仅包含大小写字母和数字；
- 功能：生成指定长度（n）的随机字符串，核心用于构造加密明文前缀和备用密钥。

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=MDk1MTAzMjgxMWQ1MDlhYWRhMWM4OThmNjAwY2VhNDZfeU1kaXJ3UldkTUh6MDRyUmVtT1dtSG15UkF0TlE2c1ZfVG9rZW46WXpiNWJHVkdyb05Oa2N4YTFQdWNnWUZmbm1nXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)

#### （2）AES 加密实现函数 `getAesString(n, f)`

javascript

运行

```
function getAesString(n, f) {// 清理盐值：去除空格、换行符
  f = f.replace(/(\/r\n+)|(\n+)|(\s+)/g, "");// 编码转换：字符串转CryptoJS可识别的WordArray
  f = CryptoJS.enc.Utf8.parse(f);
  c = CryptoJS.enc.Utf8.parse(n);// AES-CBC加密核心逻辑return CryptoJS.AES.encrypt(c, f, {iv: c,  // 初始向量(IV)与明文编码结果一致（特殊实现）mode: CryptoJS.mode.CBC,  // 加密模式：CBCpadding: CryptoJS.pad.Pkcs7  // 填充方式：Pkcs7}).toString();}
```

也是在这一步找到了我们需要的所以参数

- 关键参数：
  - 明文：拼接后的完整字符串（64 位随机串 + 原始密码）；
  - 密钥：清理后的盐值 `f`；
  - IV：与明文编码结果相同（非标准随机 IV，属于定制化实现）；
  - 模式：CBC（分组加密模式）；
  - 填充：Pkcs7（满足 128 位分组长度要求）。
  - ![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=NDI3ZTliODdjZGIyYzM5ZjA3ZmRiNzk1ZTk5NTc4ZjJfbDhDaXVzMWpYdFF6SmRzWUZhVlQ4UFFlNkFVbjZsaThfVG9rZW46T1Qwb2I3WDFNb0F1a0t4N0JWNWNmWFFObndoXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)

#### （3）加密逻辑封装函数 `encryptAES(n, f)`

```javascript
function encryptAES(n, f) {// 构造明文：64位随机串 + 原始密码return getAesString(randomString(64) + n, f ? f : randomString(16));}
```

- 明文构造规则：固定 64 位随机字符串拼接原始密码；
- 密钥优先级：优先使用传入的盐值 `f`，无盐值时生成 16 位随机字符串作为密钥。

### 2.3 完整加密链路

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=NDAzNzM2MzZiNDViNmM1YjgxN2ZhYjg0ZTc0ZDNiZDRfa1pVZkYxaTVDSHVUZW4xRFcyT0Zrd2tTclV6TXdEcTVfVG9rZW46T0Q2UGJCdjZqbzhRTFB4VDRTT2NERU1EblhlXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)

## 三、验证过程与结果

### 3.1 断点验证

通过 Chrome DevTools 在 `getAesString` 返回行下断点，执行加密逻辑并获取结果：

- 调试器执行结果：`Cpw8xoQVA5faSTlNHJuhJPU+oD6ToGAk4pHiAjbU=`；
- 抓包获取密码值：`m/Tas7969+fMTKe4jx/SKHRaluz+LQ+fl2lcaG07d0HGKOTW4n3AdvIc7yLMD+TONgygHTDF2BfoQqbjm/A8124oau/JiWeDpBJqU=`；
- 差异原因：`randomString(64)` 生成的随机串每次不同，导致最终密文不一致，属于正常现象。

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=YWZhMDM4YjYyYzZhZGMyYzVmYWM5NDRmOTkyZDk4NzRfcWI5YWhvcGZFcUtBOGlvYmtzalREQ29HZ3gwMFlEUU5fVG9rZW46UDExVWJFR3Jwb2tzNm54OVBUVWN6U0RqbmhlXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)

![img](https://pcnm3h7ebxgf.feishu.cn/space/api/box/stream/download/asynccode/?code=NmIxNWViZWUxYWRjYjE0MmUyYThkYmE1OWU0YjBmZDVfQW5lUjNUTzBSUGJkUTVEYUxmMzc0aUNibW5FNXhWakVfVG9rZW46TnFQRWI3RHdxb2FIelF4anhXemNYRzF0bjBlXzE3NzM5MTc1OTk6MTc3MzkyMTE5OV9WNA)
