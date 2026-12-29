---
title: Blog Configuration(Github+Cloudflare+FixIt)
author: Z3n1th
blog_name: Z3n1th Blog
blog_url: https://z3n1th1.com/
source_url: https://z3n1th1.com/2024/12/blog-configurationgithub-cloudflare-fixit
published_at: '2024-12-23'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Miscellaneous
summary: Z3n1th blog
license: 版权归原作者所有
content_hash: sha256:5e374ad8aa8365b06f1eb0ada88f50f75c7f0cf604748120d9965e93ef8030c8
---

> **原文标题**：Blog Configuration(Github+Cloudflare+FixIt)
> **作者 / 博客**：Z3n1th（[Z3n1th Blog](https://z3n1th1.com/)）
> **原文链接**：<https://z3n1th1.com/2024/12/blog-configurationgithub-cloudflare-fixit>
> **发布日期**：2024-12-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在安装 hugo 之前记得去下载一下 go 的环境
<https://golang.google.cn/dl/>

## Hugo

在官方 github 仓库下载 hugo (在这里我选的是 extended 版本的,也适用于自定义更多功能)
<https://github.com/gohugoio/hugo>

![image.png](./images/01.webp)

下载完记得去添加环境变量,然后在终端输入以下命令,返回这样就代表成功了

```powershell
❯ hugo version
hugo v0.140.0-3f35721fb2c75a1f7cc5a7a14400b66e73d4b06e+extended windows/amd64 BuildDate=2024-12-17T14:20:55Z VendorInfo=gohugoio
```

## FixIt

我在这里选用的是 `Lruihao` 师傅开发的 `FixIt` 主题,文档写的很全面也有很多方式可以一步搭建,在这里我选择的是 `hugo` 模块的
<https://github.com/hugo-fixit/hugo-fixit-starter>
`hugo` 模块的如果一开始在构建新的 `repo` 报错 `The process /usr/bin/git failed with exit code 128` 的话可以去 `Workflow Permisson` 的权限选成 `Read and write permissions` 之后然后 `reload` 一下就可以了,然后就会默认和 `github pages` 关联好了,然后这里可以根据文档的把 repo 的源码下载下来然后本地修改和配置最后再推送上去就行

```bash
git clone --recursive https://github.com/<your_name>/<your_blog_repo>.git
hugo mod init github.com/<your_user>/<your_project>
```

**以这种方式，无需要在 `hugo.toml` 中配置 `theme = "FixIt"`**(仔细看文档)
还有这些很重要的命令

```bash
# 更新所有模块
hugo mod get -u
# 更新所有模块及其依赖
hugo mod get -u ./...
# 更新一个模块
hugo mod get -u github.com/hugo-fixit/FixIt
# 获取特定版本（例如 v0.3.2, @latest, @master, @dev）
hugo mod get github.com/hugo-fixit/[email protected]
```

其他配置很多具体的东西(主要看主题文档就行,我是参考了 [yuro](https://github.com/YuroGod) 的 `hugo.toml` ,真写歇逼了)

### Components

关于组件的添加则是可以通过跟主题部署形式一样的方式比如 hugo 就用 hugo 的下载,git 用 git 的下载,这里就可以用这样的方式,首先需要现在 `module.toml` 文件里面写入要导入的组件

```toml
# -------------------------------------------------------------------------------------
# Modules Configure
# See: https://gohugo.io/hugo-modules/configuration/#module-config-imports
# -------------------------------------------------------------------------------------

[[imports]]
  path = "github.com/hugo-fixit/FixIt"
[[imports]]
  path = "github.com/hugo-fixit/shortcode-docs-bookmark"
[[imports]]
    path = "github.com/hugo-fixit/cmpt-translate"

[hugoVersion]
  extended = true
  min = "0.153.2"
```

然后运行下列的命令(卡了很久最后问了下主题的作者 hhh,强推 FixIt 就因为不会的可以直接问)

```bash
hugo mod get -u github.com/hugo-fixit/cmpt-translate@main && hugo mod tidy
```

然后好像关于组件和最简单的构造的 demo 的作者写了个 [cli](https://github.com/hugo-fixit/fixit-cli) 也可以去测试下,可以从 FixIt 仓库获取最新配置并拆分成 config 目录,例如下列命令就会在执行的目录创建一个 `config/_default` 的目录,直接把把自己要改的配置放到生产配置中就行

```bash
npx fixit-cli split https://raw.githubusercontent.com/hugo-fixit/FixIt/refs/heads/main/hugo.toml
```

### Config

在作者的解答下重新了解一些关于 hugo 的知识,hugo 配置文件可以是 `hugo.toml` 或者旧版本的 `config.toml` 这种单一文件,也可以是一个 config 目录也就是包含了多个 `.toml` 配置文件

![image.png](./images/02.webp)

这是基于 Hugo 配置的[规则](https://gohugo.io/configuration/introduction/#configuration-directory),当然也在主题文档有写我没有细看(合并配置的地方)😇🥲,问 AI 解答是这样的

![50fcf6d539f3f28e16096f745b3d838b.png](./images/03.webp)

xxx.toml 就代表了 xxx 的部分,于是也可以直接在 xxx 文件写 `[customPartials]` 和配置

然后上文的组件的配置就是 `module.toml` 只是负责通过组件名称从 github 下载下来,主题里有个 `custom.html` 会读配置然后再去读每个组件的注入文件,就是readme写的那些文件,每个组件都不一样,然后配置那些文件其实就是组件的入口, `CSS JS` 初始化都在里面完成了,而组件的文件应该是默认下载在 go 的缓存目录

## Github

原本是用的主题文档里面的 `hugo` 模块进行快速安装的(根据个人需求小改了一部分)
<https://github.com/hugo-fixit/hugo-fixit-starter>
可以直接整个 `repo` 进行 `private` 然后访问也能看到(我记得我当时弄的时候是不行的),我的方法是套个 `cloudflare` 的 `cdn`,于是我就直接把 `github actions` 的部分在 `deploy.yml` 删掉了直接部署在 `cloudflare`

## Cloudflare

`Cloudflare` 占据我博客组成中很大的一部分(那我就多写一些),博客搭建的组成思路来源感谢[X1r0z](https://github.com/X1r0z) 师傅了,前提也是提了一嘴问他的博客的架构,个人不大喜欢动态网站也是可能宝塔或 `wordpress` 有漏洞(大部分是插件)就想到了静态网站,放在 `GitHub` 仓库又怕被墙,就想着放在云存储的地方,从原本 `oss` 转成 `cloudflare`，一是 R2 也有免费额度(作图床正常来说是够了，二是防 `ddos` 被恶意刷流量也能免费开防护, `Clouflare` 自带 `cdn`,R2 有免费额度,我选的 B 类，超过 1000w 次收钱(paypal 绑个国内借记卡就可以购买了)

|  | Free | Paid - Rates |
| --- | --- | --- |
| Storage | 10 GB / month | $0.015 / GB-month |
| Class A Operations | 1 million requests / month | $4.50 / million requests |
| Class B Operations | 10 million requests / month | $0.36 / million requests |

### R2

#### 创建 Bucket

点击 Bucket 列表，创建一个新的 Bucket，存储桶名字符合规范就行，可以根据面向的使用对象改相应的地区(如果面向大陆就选亚太区域)，

![ed0db58af9e1f7be0225b8506698cda.png](./images/04.webp)

#### 将 Bucket 绑定域名

绑定域名完可以通过域名来访问文件，填入一个域名，img.z3n1th1.com 是我自己定义的二级域名，这个可以按照自己喜好自定义，注意到状态为有效就是绑定成功(如果是正在初始化可以再刷新一下界面)

![7cf91a6db29501e5a99becb630363fd.png](./images/05.webp)

这个域名也可以支持自己定义二级域名

![3e4e378122b1ca5e9babcf180e18ea4.png](./images/06.webp)

![8d65fbdb299eb69f984ee4ae56d8167.png](./images/07.webp)

#### 设置 Bucket 允许公开访问

设置公开访问上传图片就可以在公网访问

![0de23839093593d9fda9749304589e2.png](./images/08.webp)

#### 创造 R2 的 API token

token 名字任意，记得把权限进行修改为管理员读写

![ed59fe4f3052c58eb4e831cfdfa103d.png](./images/09.webp)

![2c43584ed72161e3a161d4f3a1a0506.png](./images/10.webp)

### Workers and Pages

直接从 github 的仓库连接就行

![8e87433a513ccf6d6bf47a7cc368fd2.png](./images/11.webp)

![1453fbbbff5f4d6a9cd0aa5c5e30342.png](./images/12.webp)

这里只要注意如果 `hugo` 版本过低记得去环境变量去设置高版本就会避免报错,然后去部署就行了
<https://github.com/CaiJimmy/hugo-theme-stack/issues/290>

## PicList

先贴个官方文档 <https://piclist.cn/configure>
在 2.7.2 版本后的 PicList 内置了 S3 作为自带图床而不需要再下载插件使用，在初始化图床的时候之前记得保存好上面生成的 `API token` 的 `Access Key ID` 和 `Secret Access Key`(只会出现一次记得记录下来，在 PicList 的配置会用到,在 PicList 的配置中

```
图床配置名：任意自己起的名字
Access Key ID：前面 API token 生成的
Secret Access Key：前面 API token 生成的
设定 Bucket：R2 的 Bucket 名字
设定上传路径：有多种占位符，可以在官方文档看完整的占位符种类，可以是纯时间的{year}/{month}/{day}/{fullName}(我的是{year}/{month}/{md5}.{extName}
设定自定义节点：R2 的 S3 API
设定自定义域名： https://添加的自定义域名/ {储存桶名称}，一定要加储存桶名称不然上传图片后会报错看不到图片
```

![4d5fdcd161c84f92c86efa52c52795f.png](./images/13.webp)

![892cc2453934ad252deea8c42c10bbf.png](./images/14.webp)

## 后话

自己确实是一个有很重拖延症很爱咕咕的人，其中不乏有从 `oss` 到 `cloudflare` 的转换和 `PicList` (我发誓我在寒假期间真的想弄博客,但是 `PicList` 不支持 `S3` 插件我发了 `issue` 等作者更新,当然更新完我又没有想弄博客的心思也是后话,文章中有错误的部分敬请指正)

参考链接
<https://7walks.xyz/posts/create-a-website-using-hugo-n-cloudflare-pages/>
<https://www.haoyep.com/posts/windows-hugo-blog-cloudflare/>
<https://www.haoyep.com/posts/windows-hugo-blog-github/>
<https://akearer.top/post/how-to-setup-a-blog-with-hugo-and-cfpages/>
