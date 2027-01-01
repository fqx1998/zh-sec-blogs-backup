---
title: 从现在开始写点啥
author: darkray
blog_name: DarkRay's Blog
blog_url: https://www.blackh4t.org/
source_url: https://www.blackh4t.org/post/write-something-from-now-on
published_at: '2020-02-16'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 黑客
- 渗透测试
- 逆向工程
- darkray
- darkr4y
- 网络安全
- Kali
- Pentest
- ReverseEngine
- 黑帽子
- 信息安全
- 红队
summary: 问题是苦涩的，人生是短暂的.!
license: 版权归原作者所有
content_hash: sha256:ecc285943b0d0c09d2dd1a2d44f09f78e9fe1ddd63ea831b95d465f0d82d227c
---

> **原文标题**：从现在开始写点啥
> **作者 / 博客**：darkray（[DarkRay's Blog](https://www.blackh4t.org/)）
> **原文链接**：<https://www.blackh4t.org/post/write-something-from-now-on>
> **发布日期**：2020-02-16 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

忽然间收到域名商的邮件提醒，发现这个域名也马上快要到期了，才想起来还有一个Blog放这儿没怎么写过。
好像人到了一定年纪，怀旧这种行为就开始渐渐变得无法抑制，作为可能是国内较早的一批写Blog的用户，在大家似乎都热衷于`Baidu空间`之类的服务时候，已经开始使用基于ASP写的Z-blog架设独立博客，还在大多数Web还用ASP的时代，一切看起来好像都充满了希望，因为那时的我如此的年轻。随手抄起Webarchive，其中最早能找到最早关于自己博客记录的链接 <https://web.archive.org/web/20080102232012/http://www.darkray.cn/blog/post/SHOUYE.html> 上面也能看到最早的博客记录时间应该是2005年9月份，可是2005年的存档似乎没有能够保存下来，一转眼15年已经过去了，时间真是快，Time waits for no one (╥╯^╰╥)。

![image-20200216200141147](./images/01.webp)

2020年似乎冥冥之中就埋下了许多看起来有些沮丧的种子，Kobe的离去、新冠病毒的爆发在这个年初实在让人难以开心起来，好在一切都在慢慢变得好起来，希望是如此吧。到这里也想让Blog改头换面一下，撤下了原来使用的 Hexo 主题 [cactus-dark](https://github.com/ossu/cactus-dark)，打算自己动手写两笔CSS来做一个新的主题。早在大学刚开始接触PHP，再到改用WordPress作为博客系统的时候，一直都很喜欢`80sec`的[Blog主题](https://web.archive.org/web/20160530091733/http://www.80sec.com/)，于是也打算沿用其风格，写一个看起来较为简约的主题，就把主题起名叫`easyhack`吧。

本人不是专业的前端，所有关于CSS布局的知识几乎都是通过 [LearnLayout](http://zh.learnlayout.com/) 学习的，但好在安全从业者天生就有F12的调试直觉，所以写起来CSS倒也还顺手，不过不像各类已经有点搞不懂前端工具链那边现代了，我还是传统的直敲CSS代码。Hexo的主题有多个模板引擎可以使用，`easyhack`主要使用EJS的引擎，而且Hexo本身的[变量](https://hexo.io/docs/variables)要求得也不多，你现在看到的这样的主题样式应该能够满足大部分的需求了。在编写主题的过程中参考了《[Hexo主题开发](https://www.cnblogs.com/yyhh/p/11058985.html)》这篇文章，同时为了省事儿在文章内容部分的Markdown样式引用了[Github的样式](https://github.com/sindresorhus/github-markdown-css)，搜索也是使用的以前cactus主题使用过的[前端方案](https://github.com/wzpan/hexo-generator-search)，但看起来似乎存在点小Bug，后头如果有时间应该会再尝试修一修，最后目前还没有来得及写响应式布局，也许这个主题目测来看应该还会有一些调整吧，如此这般也算是给自己下一个学习前端知识的一点动力！~

现在使用静态博客编写文章其实也比较方便，结合比如基于Electron开发的Typora写东西起来确实感觉到很舒服，当然首先需要对你的Typora和Hexo做些小的配置，比如针对Hexo在`_config.yml`中替换永久链接：

```
permalink: :title/
```

然后修改Typora的配置，主要在`格式-图像-全局图像设置`中，把几个选项全部选中，然后选择复制到“指定路径”。下面这段是当时 Hexo 目录结构下的示例写法：

```
<hexo-source>/media/${filename}
```

同时在`格式-图像-设置图像根目录`中，修改路径为`source`目录，此时插入图片在Typora中显示和Hexo运行时均能正确显示图片了。

到本篇结束，理当立下一个Flag：接下里还是应该继续笔耕不辍，先扔几篇内网论坛发过的文章上来充数 ;)
