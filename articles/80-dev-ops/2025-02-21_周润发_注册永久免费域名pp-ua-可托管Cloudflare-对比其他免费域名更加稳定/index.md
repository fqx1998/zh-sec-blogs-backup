---
title: 注册永久免费域名pp.ua 可托管Cloudflare 对比其他免费域名更加稳定
author: 周润发
blog_name: 周润发博客
blog_url: https://blog.zrf.me/
source_url: https://blog.zrf.me/p/notes-pp-ua
published_at: '2025-02-21'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Cloudflare
- Telegram
- US.KG
- VISA信用卡
- pp.ua
- 信息安全
- 免费域名
- 域名托管
- 域名注册
- 最新资讯
- 白嫖域名
summary: 注册永久免费域名pp.ua昨晚发现免费域名提供商US.KG又翻车了，我知道的是已经翻车3次了好像，其稳定性较差，门槛低易被滥用，但不得不承认其提供了一个非常便捷的免费域名注册服务，也非常感谢其提供的服务。但是相比之下，pp.ua
  域名的注册门槛较高，但更加稳定。完成注册每年续订一次。与 US.KG 续订一样。稳定运行很...
license: 版权归原作者所有
content_hash: sha256:a16508479ea68a4a6eaf31c6e4d48cdeee1077a8cea78474585cac8188e8ec39
---

> **原文标题**：注册永久免费域名pp.ua 可托管Cloudflare 对比其他免费域名更加稳定
> **作者 / 博客**：周润发（[周润发博客](https://blog.zrf.me/)）
> **原文链接**：<https://blog.zrf.me/p/notes-pp-ua>
> **发布日期**：2025-02-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 注册永久免费域名pp.ua

昨晚发现免费域名提供商[US.KG](https://nic.us.kg/)又翻车了，我知道的是已经翻车3次了好像，其稳定性较差，门槛低易被滥用，但不得不承认其提供了一个非常便捷的免费域名注册服务，也非常感谢其提供的服务。但是相比之下，pp.ua 域名的注册门槛较高，但更加稳定。完成注册每年续订一次。与 US.KG 续订一样。稳定运行很多年了。

![20250222063637699.webp](./images/01.webp)

---

## 事前准备

- 一个有效的电子邮件地址（**必须**，用于注册和验证）
- [Telegram](https://telegram.org/)（**必须**，需要注册一个Telegram帐号，用于域名激活）
- 一张支持VISA的信用卡（**必须**，会消费1乌克兰币，但是马上回撤销交易给你退回，不收费的，仅用域名验证）

## 注册域名

1. 打开 [nic.ua](https://nic.ua/en/signup/tqczmwiu) 注册账号

   ![注册账号](./images/02.webp)
2. 进入注册的邮箱，进行邮箱验证

   ![邮箱验证](./images/03.webp)
3. 回到主页，搜索你想要注册的域名，我想要的是 `zrf.pp.ua` **在30天内一个账号，可最多注册3个.PP.UA后缀的域名**

   ![搜索域名](./images/04.webp)
4. 加入购物车，并点击结算

   ![加入购物车](./images/05.webp)

   ![点击结算](./images/06.webp)
5. 填写信息，建议生成不要填写真实信息。**唯一注意的是手机号需要填写你TG绑定的号码，后续要进行验证。**

   ![填写信息](./images/07.webp)
6. 看到你的域名了，需要验证XYK信息，需要支持VISA的卡

   ![验证信息](./images/08.webp)
7. 完成验证后返回网站，完成域名注册，但是需要进行激活

   ![完成注册](./images/09.webp)

## 激活域名

1. 打开 [TG机器人](https://telegram.me/ppuabot)，点击机器人菜单 **/start**

   ![TG机器人](./images/10.webp)
2. 分享你的名片给他用于验证手机号码

   ![分享名片](./images/10.webp)
3. 按照图片顺序点击卡片菜单，输入你的域名，同意政策，选 **YES**，获取激活码

   ![获取激活码](./images/11.webp)
4. 打开 [apu.drs.ua](https://apu.drs.ua/en/index.jsp)，输入激活码

   ![输入激活码](./images/12.webp)
5. 激活成功

   ![激活成功](./images/13.webp)

## 域名托管在 Cloudflare

1. 账户主页，添加域名

   ![添加域名](./images/14.webp)
2. 选择免费计划

   ![选择免费计划](./images/15.webp)
3. 删除之前的记录（如果你有的话），并点击激活

   ![删除记录](./images/16.webp)
4. 复制 Cloudflare 名称服务器 `piper.ns.cloudflare.com` 与 `pranab.ns.cloudflare.com` ,不要照抄，每个人的不一样。

   ![复制名称服务器](./images/17.webp)
5. 打开 [nic.ua](https://nic.ua/en/my/domains) 进入设置，设置你的 NS 服务器，选择自定义服务器，粘贴并保存

   ![设置NS服务器](./images/18.webp)

   ![粘贴并保存](./images/19.webp)
6. 等待绑定成功，成功后会收到邮件通知

   ![绑定成功](./images/20.webp)

   ![邮件通知](./images/21.webp)

## 总结

1. 在30天内一个账号，可最多注册3个.PP.UA后缀的域名
2. 新注册域名有效期都是一年，可以在域名到期前3-4个月申请免费续订，跟us.kg基本一样。
3. pp.ua中注册的域名WHOIS信息是公开的，无法开启隐私保护。也就是你的注册信息都可以查到。

---

## 相关链接

> [PP.UA](https://nic.ua/)

> [us.kg](https://nic.us.kg/)
