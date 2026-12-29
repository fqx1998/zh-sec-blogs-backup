---
title: 为hexo文章加密
author: piiick
blog_name: piiick的博客
blog_url: https://piiick.github.io/
source_url: https://piiick.github.io/2025/06/16/hexo%E6%B7%BB%E5%8A%A0%E5%AF%86%E7%A0%81
published_at: '2025-06-15'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 第一步安装开源插件hexo-blog-encrypt npm install --save hexo-blog-encrypt 安装完成后，在package.json文件的dependecies依赖中可以看到encrypt插件，证明安装成功
  第二步配置hexo中的_config.yml文件，在文件末尾添加如下代码 12...
license: 版权归原作者所有
content_hash: sha256:15f36e15977ead5bf5ae7ec3dc0045890620412070ea629dc8bf50e84a09b4c3
---

> **原文标题**：为hexo文章加密
> **作者 / 博客**：piiick（[piiick的博客](https://piiick.github.io/)）
> **原文链接**：<https://piiick.github.io/2025/06/16/hexo%E6%B7%BB%E5%8A%A0%E5%AF%86%E7%A0%81>
> **发布日期**：2025-06-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 第一步

安装开源插件[hexo-blog-encrypt](https://github.com/D0n9X1n/hexo-blog-encrypt)

`npm install --save hexo-blog-encrypt`

安装完成后，在package.json文件的dependecies依赖中可以看到encrypt插件，证明安装成功

### 第二步

配置hexo中的_config.yml文件，在文件末尾添加如下代码

```yaml
# 安全设置
encrypt:
  # 启用插件
  enable: true
  # 自定义加密相关设置
  abstract: "这里的内容加密了，需要密码哦。"
  message: "请输入密码查看本文。"
  # 可以在这里设定特定标签对应的默认密码
  tags:
    - [name: "encryptAsSecret", password: "yoursecret"]
  # 错误消息设置
  wrong_pass_message: "密码错误，请重试。"
  wrong_hash_message: "内容认证失败，但仍可尝试查看。"
  # 是否禁用日志记录
  silent: false
```

配置项说明：

- enable: 是否启用加密功能，设置为 true 启用。
- abstract: 加密文章的摘要，显示在文章列表页。
- message: 密码输入框上方的描述性文字。
- tags: 标签配置，可以为不同标签设置不同的密码。
- wrong_pass_message: 密码错误时的提示信息。
- wrong_hash_message: 解密内容无法验证时的提示信息。

### 第三步

使用

在需要加密文章的YAML头部添加如下设置：

```yaml
---
title: ###
date: XXXX-XX-XX XX:XX:XX
password: mima 如果设为""则为空
abstract: 这里有东西被加密了，需要输入密码查看哦。
message: 您好，这里需要密码。
wrong_pass_message: 抱歉，这个密码看着不太对，请再试试。
wrong_hash_message: 抱歉，这个文章不能被纠正，不过您还是能看看解密后的内容
---
```

参考：[hexo博客加密设置 - 安知命](https://oceanphy.github.io/2024/11/08/hexo%E5%8D%9A%E5%AE%A2%E5%8A%A0%E5%AF%86%E8%AE%BE%E7%BD%AE/)
