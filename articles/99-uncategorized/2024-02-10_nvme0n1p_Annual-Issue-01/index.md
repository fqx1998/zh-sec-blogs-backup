---
title: Annual Issue 01
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/annual-issue-01
published_at: '2024-02-10'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 年鉴
- 技术
summary: 超级大的更新
license: 版权归原作者所有
content_hash: sha256:fd7ef6a2221b582b497d85bff2e1011748f691b0b777812de1de8f19f1796b2d
---

> **原文标题**：Annual Issue 01
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/annual-issue-01>
> **发布日期**：2024-02-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

打算从现在开始认真运营这个站点了！于是开始写年鉴，记录博客的改动🤔。~~虽然本站运行时间才几天（（~~

### 完全重构

在很早以前，本站是用Hugo/Hexo的纯静态网站。静态网站确实很香可以直接托管然后推送，但是~~都已经4202年了~~再用纯静态感觉说不太过去。正好放寒假了没事做，看到很多推友用Astro写的网站，于是看了看文档，照着眼馋很久的[VOID主题](https://blog.imalan.cn/archives/247/)和[mikusa大佬](https://www.himiku.com/)的博客糊了三四天糊出来了一个勉强算是动态博客的东西（

为什么说是动态博客呢？因为本站~~用了redis缓存~~接入了notion的api，文章和友链都是动态，从notion直接获取！当然为了防止notionAPi的速率限制接入了redis作缓存速率限制。代码仓库在<https://github.com/lbr77/blog-by-astro>。

### 插件补全

#### ExSearch

exsearch是作者给VOID做的一个比较好看的搜索插件。

由于前端几乎是完全照搬的我只需要适配后端就行了。

后端是一个加上了所有页面信息的索引，只需要稍加修改就可以了。可以看直接看[代码](https://github.com/lbr77/blog-by-astro/blob/main/src/pages/action/exsearch.ts)

#### VOID

主题自带的插件，添加了几个功能比如投票（点赞），还有几个记不清楚了就没写（

同样也是只用搞定后端就行了。去看[代码](https://github.com/lbr77/blog-by-astro/blob/main/src/pages/action/void.ts)吧！

#### Copyright

添加文末版权信息。这个在typecho中也是单独的一个插件，由于没有插件这种东西我同样给他整合了。[代码](https://github.com/lbr77/blog-by-astro/blob/main/src/components/Copyright.astro)

#### 代码框复制按钮

参考[mikusa-annually-issue](https://www.himiku.com/archives/mikusa-annual-issue-5.html#:~:text=%E4%BA%86%E5%A6%82%E4%B8%8B%E5%8A%9F%E8%83%BD%E3%80%82-,%E4%BB%A3%E7%A0%81%E6%A1%86%E5%A4%8D%E5%88%B6%E6%8C%89%E9%92%AE,-%E4%BC%97%E6%89%80%E5%91%A8%E7%9F%A5%EF%BC%8C%E5%88%9D%E4%B9%8B%E9%9F%B3)的内容完成。astro中css是在作用域中渲染起作用的。所以需要加上is:global标签来保证复制的样式位于全局作用域中。

#### hitokoto

早期写博客也很喜欢的一个东西（

到现在还能用上真是太好了

```javascript
function loadHitokoto(){
            fetch("https://v1.hitokoto.cn")
                .then(response => response.json())
                .then(data => {
                    $("#hitokoto_text")[0].innerText = `${data.hitokoto} —— 「${data.from}」`;
                }).catch((e)=>{
                console.log(e);
                $("#hitokoto_text")[0].innerText = `祈祷失败了...的说`
            });
}
```

### 总而言之

总之本站今年开始就要步入正轨了！~~希望不要咕咕咕~~

明年再见！
