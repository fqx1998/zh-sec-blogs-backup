---
title: Spotify使用及拓展
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/a39a199
published_at: '2023-05-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Spotify
summary: 国内的音乐软件吃相不太好看，于是转战Spotify
license: 版权归原作者所有
content_hash: sha256:36e8f7ddb1f890abeb076f3beac111d519b46ffdfbbd900c29b4e44cef589027
---

> **原文标题**：Spotify使用及拓展
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/a39a199>
> **发布日期**：2023-05-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

小贴士

因为Spicetify插件老是会被更新覆盖掉，每次都要重新下插件，所以改用[SpotX-Official/SpotX](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL1Nwb3RYLU9mZmljaWFsL1Nwb3RY)

## 1. Spotify下载与使用

最近网易云音乐的会员忘记续费了，但充值活动还没到时间，就想着将就着听会，没想到歌单里蛮多想听的歌听不了，只能试听。

这不能忍，直接在网上找到了Spotify

### 注册

注册的时候，如果网络有问题，就换到美区代理

### 导入歌单

先导出歌单，再用这个网站创建歌单

[🔗 站外链接，请注意甄别

Convert Anything to a Spotify Playlist

Spotlistr](/go.html?u=aHR0cHM6Ly93d3cuc3BvdGxpc3RyLmNvbS8%3D)

#### QQ音乐

登陆网页端[QQ音乐](/go.html?u=aHR0cHM6Ly95LnFxLmNvbS8%3D)，找到想导出的歌单，复制地址栏的id后，填充到下面

![](./images/01.webp)

```
https://y.qq.com/musicmac/v6/playlist/detail.html?id=XXX
```

打开该网页后，打开控制台输入

```js
function getSongList() {
  var songList = Array.from(document.querySelectorAll(".songlist__item"));
  // 格式：序号. 歌手 - 歌名 - [专辑]
  const listText = songList.map((v) =>
    parseInt(v.getAttribute("ix")) + 1 + ". " +
    v.querySelector(".singer_name").innerText +
    " - " + v.querySelector(".mod_songname__name").innerText +
    " - [" + v.querySelector(".album_name").innerText + "]"
  ).reduce((s1, s2) => s1 + "\n" + s2);
  console.log(listText);
}
getSongList();
```

#### 网易云

登陆网页端[网易云音乐](/go.html?u=aHR0cHM6Ly9tdXNpYy4xNjMuY29tLw%3D%3D)，找到想导出的歌单，在控制台输入

```js
function getNetEaseSongList() {
  const getCleanText = (parent, selector) => {
    const el = parent.querySelector(selector).cloneNode(true);
    el.querySelectorAll(".soil").forEach(s => s.remove());
    return el.innerText.replace(/\s+/g, ' ').trim();
  };

  const listText = Array.from(document.querySelectorAll("tbody tr")).map(row => {
    const index = row.querySelector(".num").innerText;
    const song  = getCleanText(row, ".tt b");
    const singer = getCleanText(row, "td:nth-child(4) .text");
    const album  = getCleanText(row, "td:nth-child(5) .text");

    return `${index}. ${singer} - ${song} - [${album}]`;
  }).join("\n");

  console.log(listText);
}

getNetEaseSongList();
```

## 2. Spicetify使用

`Spicetify`可以对`Spotify`进行拓展，可以安装插件、更换主题等等

有两种下载办法

- 安装包：[spicetify/spicetify-cli: Command-line tool to customize Spotify client. Supports Windows, MacOS, and Linux. (github.com)](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL3NwaWNldGlmeS9zcGljZXRpZnktY2xp)
- 命令行：[Installation | Spicetify](/go.html?u=aHR0cHM6Ly9zcGljZXRpZnkuYXBwL2RvY3MvYWR2YW5jZWQtdXNhZ2UvaW5zdGFsbGF0aW9uLw%3D%3D)

  ```powershell
  iwr -useb https://raw.githubusercontent.com/spicetify/spicetify-cli/master/install.ps1 | iex
  ```

### 插件下载

![](./images/02.webp)

**歌词**，将指令复制到`PowerShell`即可

```powershell
Spicetify config custom_apps lyrics-plus
Spicetify apply
```

![](./images/03.webp)

**去广告**，点击`marketplace`，搜索`Adblock`，下载即可

**全屏**，点击`marketplace`，搜索`Full Screen`，下载即可

![](./images/04.webp)
