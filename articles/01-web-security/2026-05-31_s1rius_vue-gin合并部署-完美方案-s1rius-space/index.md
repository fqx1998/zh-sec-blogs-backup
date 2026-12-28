---
title: vue gin合并部署(完美方案) | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2024/12/vue%20gin%E5%90%88%E5%B9%B6%E9%83%A8%E7%BD%B2
published_at: '2026-05-31'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: vue gin合并部署(完美方案)
license: 版权归原作者所有
content_hash: sha256:10036fcfbdc57379abd9b628eea16b887bdf71037d30684e1767d2f84c59cfb6
---

> **原文标题**：vue gin合并部署(完美方案) | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2024/12/vue%20gin%E5%90%88%E5%B9%B6%E9%83%A8%E7%BD%B2>
> **发布日期**：2026-05-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了一种Vue与Gin框架合并部署的完美方案，解决了前后端分离部署常见问题。文章详细说明了Vue项目中axios的配置方法，包括baseURL设置避免跨域问题、开发环境代理配置以及构建后dist目录自动复制到后端目录的流程。在Gin部分，重点讲解了如何使用embed功能处理前端静态文件，包括正确配置路由指向index.html、处理静态资源文件路径的技巧，特别强调了前端文件夹名与后端路由必须匹配的关键点，以避免出现空白页面问题。该方案实现了前后端统一域名端口部署，同时兼顾了开发调试的便利性。

vue gin合并部署(完美方案)

## 简介

目前 vue 与 gin 的项目基本都是前后端分离部署

二者合并部署的教程非常少，且各有各的问题

结合各个教程后 找到一种比较完美的合并部署方案

## vue

使用 axios 时进行如下配置

TypeScript

```typescript
const request = axios.create({
  baseURL: `${currentDomain}/api`,
  timeout: 5000,
  headers: { "Cache-Control": "no-cache" },
});
```

对 baseURL 进行设置是为了能够使用户请求时，前后端的域名端口完全一致，避免造成跨域（**必须**）

并且对于非域名部署的情况，能够方便地动态调整，避免写死 baseURL

headers 的设置是为了 vue dev 环境下，前后端的联调

同时

为了 dev 联调避免出现跨域问题，还应添加代理

TypeScript

```ts
export default defineConfig({
  // 其他参数
  server: {
    // port: 8080,
    // open: true,
    proxy: {
      "/api": {
        target: "http://localhost:5731",
        changeOrigin: true,
        // rewrite: (path) => path.replace(/^\/api/, ""), // 移除 /api 前缀 根据前后端代码 自行修改
      },
    },
  },
});
```

额外配置 build 后任务，将构建好的 dist 复制到后端目录下

JSON

```json
"scripts": {
    "dev": "vite",
    "build": "vite build && robocopy ./dist 后端路径/vue /e /z /r:0",
    "preview": "vite preview"
  },
```

方便一部送到位

## gin

CSS

```css
❯ tree
文件夹 PATH 列表
卷序列号为 AE05-588D
C:.
├─main.go
├─其他
└─vue /* 可改 */
    └─assets
```

main.go 添加 embed 和路由

Go

```go
//go:embed  vue/index.html
var indexHtml []byte

//go:embed  vue/*
var vue embed.FS

func main() {
	// 其他设置

    // 配置允许跨域 方便dev联调
	r.Use(cors.New(cors.Config{
		AllowOrigins:     []string{"*"}, // 允许的域名
		AllowMethods:     []string{"GET", "POST", "PUT", "DELETE"},
		AllowHeaders:     []string{"Origin", "Content-Type", "Authorization", "Cache-Control"},
		AllowCredentials: true,
	}))

	// 配置vue路由
	assets, _ := fs.Sub(vue, "vue/assets")
	r.StaticFS("/assets", http.FS(assets))
	icon, _ := fs.ReadFile(vue, "vue/favicon.ico")
	r.GET("/favicon.ico", func(c *gin.Context) { c.Data(200, "image/x-icon", icon) })
	r.NoRoute(func(c *gin.Context) {
		c.Data(200, "text/html; charset=utf-8", indexHtml)
	})

    // 其他路由
}
```

使用`r.NoRoute`将非后端路由全部导向 index.html，并由 index.html 获取 css、js 等

vue 中设置的 router 会被 build 进 js

通过 js 获取 url 来切换页面

对未使用 embed 的方法同理，参考代码自行设置

### embed

对于使用`embed`的

由于`StaticFS`和`embed`的底层代码逻辑

> 在前端根目录的文件一般不多，这里只有`index.html`和 icon 文件

可通过单独获取、或通过`fs.ReadFile`获取，分别参考`index.html`和`favicon.ico`

对于前端其他文件，需要通过`fs.Sub`下移到对应目录后才能通过`r.StaticFS("/assets", http.FS(assets))`配置路由，且前端文件夹名和后端路由必须相同，二者缺一不可，否则会出现空白页面，即请求 js 等文件不存在的，页面无法加载等情况

[#vue](/tags/vue/) [#gin](/tags/gin/) [#golang](/tags/golang/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2024/12/vue%20gin%E5%90%88%E5%B9%B6%E9%83%A8%E7%BD%B2/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
