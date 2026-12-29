---
title: nvm切换版本后npm异常，yarn报错
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/9ee65bc7
published_at: '2024-01-19'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Bug
- nvm
- yarn
summary: 1. 前言前段时间接受了个项目，需要切换到14版本的node，结果再切回20的时候，npm等系列指令就用不了了，不知道什么原因，现给出解决方案。 2. 解决办法1. 卸载nvm及其node 你可以直接用控制面板的卸载程序，卸载nvm
  你也可以直接删除对应文件夹（路径为C:\Users\{username}\AppDat...
license: 版权归原作者所有
content_hash: sha256:0bd84c16c3f20ca151a2ca94ca8da73669f9497bc42f158df9e33405bd22763f
---

> **原文标题**：nvm切换版本后npm异常，yarn报错
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/9ee65bc7>
> **发布日期**：2024-01-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1. 前言

前段时间接受了个项目，需要切换到`14`版本的`node`，结果再切回`20`的时候，npm等系列指令就用不了了，不知道什么原因，现给出解决方案。

## 2. 解决办法

### 1. 卸载`nvm`及其`node`

1. 你可以直接用`控制面板`的`卸载程序`，卸载`nvm`
2. 你也可以直接删除对应文件夹（路径为`C:\Users\{username}\AppData\Roaming\nvm`），不过要把对应的环境变量删掉
3. 我这里推荐一个卸载软件，能把注册表也一起删掉。[Geek Uninstaller - Download](/go.html?u=aHR0cHM6Ly9nZWVrdW5pbnN0YWxsZXIuY29tL2Rvd25sb2Fk)

### 2. 重装`nvm`

我只用过`Windows`，所以这里只给出`Windows`的下载地址。[coreybutler/nvm-windows](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL2NvcmV5YnV0bGVyL252bS13aW5kb3dz)

![](./images/01.webp)

下载这个，一路安装下去就行（目前的电脑放不放在其他盘都一样，我一般放在`C盘`）

### 3. 下载所需`node`

查看`node`所有版本

```
nvm list available
```

下载对应版本

```
nvm install [版本号]
```

查看`node`版本号

```
node -v
```

`npm`应该也下载好了，查看`npm`版本

```
npm -v
```

如果报错了，类似于找不到`npm`命令的，就去官网下对应版本的`npm`。[Index of /download/release/ (nodejs.org)](/go.html?u=aHR0cHM6Ly9ub2RlanMub3JnL2Rvd25sb2FkL3JlbGVhc2Uv)

![](./images/02.webp)

下载完成后，解压重命名为`npm`，然后将该文件夹移动到`C:\Users\June\AppData\Roaming\nvm\v[版本号]\node_modules`下，然后进入bin目录，将`npm`和`npm.cmd`复制到`C:\Users\June\AppData\Roaming\nvm\v[版本号]`下。

![](./images/03.webp)

之后再输指令`npm -v`，应该就大功告成了。

### 4. `yarn`报错

以`管理员身份`打开`PowerShell`，输入`set-ExecutionPolicy RemoteSigned`，然后确认

**这种设置通常用于在允许本地脚本执行的同时，对于从网络或其他不受信任的来源获取的脚本进行一定程度的安全性验证。请确保在更改执行策略之前，仔细考虑潜在的安全风险，并确保只运行信任的脚本。**

![](./images/04.webp)

之后执行`get-ExecutionPolicy`，查看执行策略是否更改成功。

![](./images/05.webp)

关闭窗口就OK了

## 参考链接

[🔗 站外链接，请注意甄别

整理一下nvm的安装以及安装后node生效且npm不生效的问题_nvm 安装之后 npm 不是有效

CSDN博客](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3R1emkwMDdhL2FydGljbGUvZGV0YWlscy8xMjM3MjI0NTU%3D)

[🔗 站外链接，请注意甄别

yarn : 无法加载文件 C:\Program Files\nodejs\yarn.ps1，因为在此系统上禁止运行脚本

CSDN博客](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3FxXzMwMzc2Mzc1L2FydGljbGUvZGV0YWlscy8xMTYxMzk4NzA%3D)
