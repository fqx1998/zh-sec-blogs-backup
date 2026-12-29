---
title: 博客外链播放器-随机播放
author: seandictionary
blog_name: SeanBlog
blog_url: https://seandictionary.top/
source_url: https://seandictionary.top/articles/bo-ke-wai-lian-bo-fang-qi-sui-ji-bo-fang
published_at: '2024-11-30'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 之前在博客上放了首歌，后来发现想听的歌实在是太多了，但是放歌单又觉得臃肿，所以有了随机播放这个想法。 html <div id="random music" </div <script // 存储所有音乐的 ID const
  musicIds = 1843680436, 1954090536, 1413863166 ;
license: 版权归原作者所有
content_hash: sha256:737e6e4980392fe231098608d0e54278a659587ddeca68c34aa4ecd565fb5c7b
---

> **原文标题**：博客外链播放器-随机播放
> **作者 / 博客**：seandictionary（[SeanBlog](https://seandictionary.top/)）
> **原文链接**：<https://seandictionary.top/articles/bo-ke-wai-lian-bo-fang-qi-sui-ji-bo-fang>
> **发布日期**：2024-11-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

- 之前在博客上放了首歌，后来发现想听的歌实在是太多了，但是放歌单又觉得臃肿，所以有了随机播放这个想法。

```html
<div id="random-music"></div>
<script>
    // 存储所有音乐的 ID
    const musicIds = [
        1843680436,
        1954090536,
        1413863166
    ];

    // 随机选择一个 ID
    const randomId = musicIds[Math.floor(Math.random() * musicIds.length)];

    // 生成 iframe 并插入到页面
    const iframe = `<iframe frameborder="no" border="0" marginwidth="0" marginheight="0" width="200" height="86" src="//music.163.com/outchain/player?type=2&id=${randomId}&auto=0&height=66"></iframe>`;
    document.getElementById("random-music").innerHTML = iframe;
</script>
```

把整串代码放到博客小工具即可。

- 这里使用的是网易云的外链播放器，你可以手动调整宽高。把你需要随机播放的所有歌曲id放入列表即可。
