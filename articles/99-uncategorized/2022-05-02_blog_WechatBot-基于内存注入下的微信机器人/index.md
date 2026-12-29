---
title: 【WechatBot】基于内存注入下的微信机器人
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2022/05/%E3%80%90wechatbot%E3%80%91%E5%9F%BA%E4%BA%8E%E5%86%85%E5%AD%98%E6%B3%A8%E5%85%A5%E4%B8%8B%E7%9A%84%E5%BE%AE%E4%BF%A1%E6%9C%BA%E5%99%A8%E4%BA%BA
published_at: '2022-05-02'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Windows
- 脚本
summary: 本文仅作技术分享，提醒各位注意网络应用安全性，请勿用于其他用途，否则后果自负。 前几天写过一篇这样的文章，但是…
license: 版权归原作者所有
content_hash: sha256:65a1aa11536a117e8d8a0aacba436be44f397b6882257cf5bd2f3adfa8773b0b
---

> **原文标题**：【WechatBot】基于内存注入下的微信机器人
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2022/05/%E3%80%90wechatbot%E3%80%91%E5%9F%BA%E4%BA%8E%E5%86%85%E5%AD%98%E6%B3%A8%E5%85%A5%E4%B8%8B%E7%9A%84%E5%BE%AE%E4%BF%A1%E6%9C%BA%E5%99%A8%E4%BA%BA>
> **发布日期**：2022-05-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**本文仅作技术分享，提醒各位注意网络应用安全性，请勿用于其他用途，否则后果自负。**
前几天写过一篇这样的文章，但是耐不住WgpSecBot总是崩溃，于是打算自己写一个
[【脚本】基于WgpSecBot的比赛推送](/2022/04/%E3%80%90%E8%84%9A%E6%9C%AC%E3%80%91%E5%9F%BA%E4%BA%8Ewgpsecbot%E7%9A%84%E6%AF%94%E8%B5%9B%E6%8E%A8%E9%80%81/)
但是问题又来了，自从腾讯封了Web和UOS协议后，就再也弄不到机器人了。
但是苍天不负有心人，我找到了这个[Github-wechat-bot](https://github.com/cixingguangming55555/wechat-bot)
这个版本是基于对Windows下的微信进行内存注入实现的

[WechatBot所需文件](https://www.aliyundrive.com/s/ymyW5x17Pex)
首先安装包里面的分别是

1. WeChatSetup_3.3.0.115（微信3.3.0.115版本）
2. npp（notepad++）
3. Python3.7.9

安装完之后外面的几个文件分别是

1. bot.py（机器人本体）
2. wxinject.exe（自动注入器）
3. handleinjuct.exe（手动注入器）
4. autoinject.bat（自动注入脚本）
5. wxapi.dll（注入拓展文件3.3.0.115版本）

其实建议使用112版本，115版本好像问题挺多的
首先安装个拓展

```
pip install requests websocket websocket-client bs4 lxml -i https://pypi.tuna.tsinghua.edu.cn/simple
```

然后打开微信，扫码登录
**登陆后记得把自动更新关掉！！**

![file](./images/01.webp)

运行autoinject.bat，或者运行handleinjuct.exe手动注入
然后打开你的机器人跑就完了！

![file](./images/02.webp)

### 拓展

2022/8/16更新：[RSTBot-wechatdocs](https://babyqdoc.gitbook.io/wechatdocs/)，可以完成绝大部分在电脑微信完成的操作，支持IPAD协议，20r/bot/m，价格还是可以接受的，主要就是注意下风控问题
