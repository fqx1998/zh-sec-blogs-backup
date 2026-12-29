---
title: ios学习篇(2)
author: Straw
blog_name: Straw
blog_url: https://straw-233.github.io/
source_url: https://straw-233.github.io/2024/04/18/ios%E5%AD%A6%E4%B9%A0%E7%AF%87(2)
published_at: '2024-04-18'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- hexo
- hexo-theme
- hexo-blog
- Straw
summary: Straw_blog
license: 版权归原作者所有
content_hash: sha256:27612cf8d9a1c8b2dfa89fb1fd990fe6f02d32c214e9d8695c83042c9b33bfd1
---

> **原文标题**：ios学习篇(2)
> **作者 / 博客**：Straw（[Straw](https://straw-233.github.io/)）
> **原文链接**：<https://straw-233.github.io/2024/04/18/ios%E5%AD%A6%E4%B9%A0%E7%AF%87(2)>
> **发布日期**：2024-04-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## ipa文件结构

​ ipa以压缩包的形式打开后进入payload中会有很多的文件存在，我们如何进行有效的辨别每个文件是什么，以快速找到对于逆向最有用二进制文件呢，先从ipa的结构入手。

​ 本文章将以一个开源的社交app为例子进行简单介绍

![1](./images/01.webp)

### Info.plist

​ Info.plist是一个应用的相关配置文件（类似于android的AndroidManifest.xml）

​ 可以用plist Editor来查看大致的相关配置信息，当然用vscode看也行不过比较难看

![2](./images/02.webp)

![3](./images/03.webp)

​ 后面还涉及一些权限啥的配置，不展开细讲

### _CodeSignature

- ipa包签名文件的存放文件夹

### .Iproj

- App所支持的语言文件

### Plugins

- 插件

![4](./images/04.webp)

​ 每个插件里的结构也类似

### Frameworks

- 当前应用使用的三方 Framework 或 Swift 动态库

  ![5](./images/05.webp)

### Source

- 资源文件

### Assets.car

- Assets.xcassts在编译过程中生成的最终展示文件，默认里面存放各种分辨率图片

### .bundle

- 调用一些其他的资源项目包

该文件多的话，会非常难逆

### mach-o

![6](./images/06.webp)

根据Info.plist里找，这就是就是我们需要进行逆向的文件

### .nib

.nib 文件是二进制的 plist 文件，其中保存了应用程序中 GUI 组件的位置信息和设置信息。这些文件是通过 Xcode 的 Interface Builder 创建的。Interface Builder 编辑.xib 文件的文本版本，然后再将这些文件打包成二进制格式。

### .storyboardc

- 模块化UI文件

### 其他资源文件

```
.xml、.json
.plist：项目中使用资源的.plist文件
.conf：相关的配置文件
.cer、.der、.p12：钥匙串文件
.wav：音频文件
.js、.html
.nib：Xcode自带的数据文件，包含一个窗口程序和应用程序委托对象
.sqlite：数据库文件
.txt：文本文件
.mom：Xcode创建的数据模型文件
```
