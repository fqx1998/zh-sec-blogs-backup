---
title: 如何使用 CC Switch 将主流 Agent 接入自己的 api
author: 康可, yanxisishi@gmail.com
blog_name: 康可ing
blog_url: https://blog.yanxisishi.top/
source_url: https://blog.yanxisishi.top/2026/agent-api
published_at: '2026-12-22'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 以接入 Deepseek api 为例讲讲使用 CC Switch 给主流 Agent 接入自己的 api。
license: 版权归原作者所有
content_hash: sha256:ce6906ab48ac98fa488f5c06addb73bc4ac13f5895e7d9b146878cfda470a729
---

> **原文标题**：如何使用 CC Switch 将主流 Agent 接入自己的 api
> **作者 / 博客**：康可, yanxisishi@gmail.com（[康可ing](https://blog.yanxisishi.top/)）
> **原文链接**：<https://blog.yanxisishi.top/2026/agent-api>
> **发布日期**：2026-12-22 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 以 Deepseek api 为例。

## Claude Code

### 1. 安装环境

先检查 Node.js、npm 和 Git 环境，打开 PowerShell 并执行：

powershell

自动换行复制

```powershell
node -v
npm -v
git --version
```

如果已经安装过了，预期会输出版本号：

![image-20261222164451547](./images/01.webp)

如果没有安装过，可以继续在 PowerShell 中依次执行：

powershell

自动换行复制

```powershell
winget install --id OpenJS.NodeJS.LTS -e
```

> Node.js 安装时会自带 npm。

powershell

自动换行复制

```powershell
winget install --id Git.Git -e
```

安装完成后，关闭并重新打开 PowerShell，再次执行上面的检查命令，如果均能正常输出版本号，则说明环境安装成功。

### 2. 安装 Claude Code

环境安装完成后，在 PowerShell 中执行以下命令，全局安装 Claude Code。

powershell

自动换行复制

```powershell
npm install -g @anthropic-ai/claude-code --allow-scripts=@anthropic-ai/claude-code
```

安装完成后，执行以下命令检查版本。

powershell

自动换行复制

```powershell
claude --version
```

![image-20261222171237266](./images/02.webp)

如果能够正常输出版本号，则说明 Claude Code 安装成功。

### 3. 安装 CC Switch

为了方便后续管理 API 和切换模型，这里使用 CC Switch 进行配置，可以前往 [GitHub Releases](https://github.com/farion1231/cc-switch/releases/latest) 下载对应的安装包进行安装。

Windows 用户一般下载文件名以 `-Windows.msi` 结尾的安装包即可，ARM 架构的电脑则选择 `-Windows-arm64.msi`。

![image-20261222171528160](./images/03.webp)

下载后双击运行完成安装：

![image-20261222172236952](./images/04.webp)

### 4. 配置 API

首先进入 [DeepSeek 开放平台](https://platform.deepseek.com/)，登录账号，在 API Keys 页面创建一个 API Key，并复制保存，例如 `sk-********************************`。

打开 CC Switch，在左侧选择 Claude Code，选择「直连」模式，然后点击右上角的「添加供应商」，在供应商列表中搜索并选择 **DeepSeek**。

![image-20261222172954081](./images/05.webp)

选择 DeepSeek 后，CC Switch 会自动填入请求地址和模型配置，只需要填写刚刚创建的 API Key。

| 配置项 | 内容 |
| --- | --- |
| 名称 | DeepSeek |
| API Key | 自己创建的 API Key，例如 `sk-********************************` |
| 请求地址 | `https://api.deepseek.com/anthropic` |

自动换行

![image-20261222173622704](./images/06.webp)

模型映射可以按自己的需求填写（其实按默认的也完全可以，同时也更推荐使用 deepseek-flash），例如：

![image-20261222173656513](./images/07.webp)

填写完成后，点击「添加」，会返回 Claude Code 的直连页面。

找到 DeepSeek 并点击「切换」，当供应商显示「使用中」时，说明配置已经生效。

![image-20261222173846419](./images/08.webp)

### 5. 测试 API

进入自己的项目目录并打开 PowerShell，然后执行：

powershell

自动换行复制

```powershell
claude
```

启动后，随便发送一条消息，如果能够正常收到回复，则说明 DeepSeek API 接入成功。

![image-20261222183719252](./images/09.webp)

## ZCode

### 1. 安装 ZCode

进入 [ZCode 官网](https://zcode.z.ai/cn/docs/install)，下载对应操作系统的安装包，下载后双击运行，按照提示完成安装。

![image-20261222175344461](./images/10.webp)

### 2. 安装 CC Switch

如果前面已经安装过 CC Switch，可以跳过这一步。如果没有安装，可以前往 [GitHub Releases](https://github.com/farion1231/cc-switch/releases/latest) 下载对应的安装包进行安装。

Windows 用户一般下载文件名以 `-Windows.msi` 结尾的安装包即可，ARM 架构的电脑则选择 `-Windows-arm64.msi`。

![image-20261222171528160](./images/03.webp)

下载后双击运行完成安装：

![image-20261222172236952](./images/04.webp)

### 3. 配置 API

首先进入 [DeepSeek 开放平台](https://platform.deepseek.com/)，登录账号，在 API Keys 页面创建一个 API Key，并复制保存，例如 `sk-********************************`。

打开 CC Switch，在左侧选择 Zcode，然后点击右上角的「添加供应商」，在供应商列表中搜索并选择 **DeepSeek**。

![image-20261222175650886](./images/11.webp)

选择 DeepSeek 后，CC Switch 会自动填入请求地址和模型配置，只需要填写刚刚创建的 API Key，同时供应商标识可以写成 `deepseek`（自定义）。

![image-20261222180131313](./images/12.webp)

![image-20261222180158354](./images/13.webp)

填写完成后，点击「添加」，会返回左侧 Zcode 主页面。

![image-20261222180342327](./images/14.webp)

显示「已添加 · 1」，说明 DeepSeek 供应商已经成功添加。

### 4. 测试 API

打开 Zcode，选择 **「浏览器授权登录」**，使用智谱账号完成登录，如果没有账号可以注册一个。

打开后在选择模型处，将默认的 Start Plan 换成刚刚配置的 DeepSeek。

![image-20261222180754404](./images/15.webp)

然后随便发送一条消息，如果能够正常收到回复，则说明 DeepSeek API 接入成功。

![image-20261222180933970](./images/16.webp)

## Codex

Codex 有桌面版和 CLI 两种使用方式，桌面版可以通过图形界面进行操作，CLI 则是在终端中使用。两者可以按自己的需求选择安装，并且共用一份配置文件，配置一次 API 即可。本文统一使用 DeepSeek API Key 进行模型调用。

### 1. 安装 Codex

#### 桌面版

目前 Codex 已集成在 ChatGPT 桌面端中，可以进入 [ChatGPT 官网](https://chatgpt.com/download/) 下载 Windows 版进行安装。

安装完成后，可以先打开一次桌面端，随后关闭应用，继续进行下面的 API 配置。

#### CLI

先确定已经安装过 Node.js 和 npm，没有安装过的可以参考上面 Claude Code 的环境安装部分。

在 PowerShell 中执行以下命令，全局安装 Codex CLI。

powershell

自动换行复制

```powershell
npm install -g @openai/codex@latest
```

安装完成后，执行以下命令检查版本。

powershell

自动换行复制

```powershell
codex --version
```

![](./images/17.webp)

如果能够正常输出版本号，则说明 Codex CLI 安装成功。

### 2. 安装 CC Switch

如果前面已经安装过 CC Switch，可以跳过这一步。如果没有安装，可以前往 [GitHub Releases](https://github.com/farion1231/cc-switch/releases/latest) 下载对应的安装包进行安装。

Windows 用户一般下载文件名以 `-Windows.msi` 结尾的安装包即可，ARM 架构的电脑则选择 `-Windows-arm64.msi`。

![image-20261222171528160](./images/03.webp)

下载后双击运行完成安装：

![image-20261222172236952](./images/04.webp)

### 3. 配置 API

首先进入 [DeepSeek 开放平台](https://platform.deepseek.com/)，登录账号，在 API Keys 页面创建一个 API Key，并复制保存。

打开 CC Switch，在左侧选择 Codex，选择「直连」模式，然后点击右上角的「添加供应商」，在供应商列表中搜索并选择 **DeepSeek**。

![image-20261222182532595](./images/18.webp)

选择 DeepSeek 后，CC Switch 会自动填入请求地址和模型配置，只需要填写自己的 API Key。

![image-20261222182904264](./images/19.webp)

如果除了 deepseek-flash 还想加入 deepseek-v4-pro，可以点击选择模型，然后勾选 deepseek-v4-pro 并点击应用。

![image-20261222183022948](./images/20.webp)

![image-20261222183104924](./images/21.webp)

填写完成后，点击「添加」，会返回 Codex 的直连页面。

找到 DeepSeek 并点击「切换」，当供应商显示「使用中」时，说明配置已经生效。

![image-20261222183145477](./images/22.webp)

> Codex CLI 和桌面版共用 `~/.codex/config.toml`，所以配置一次即可。切换供应商后，两个客户端都会读取新的配置。

### 4. 测试 API

#### 桌面版

完成 API 配置后，重新打开桌面端，在侧栏选择 Codex，打开一个项目并新建对话。

然后随便发送一条消息，如果能够正常收到回复，则说明 Codex 桌面版已接入 DeepSeek API。

![image-20261222183404427](./images/23.webp)

#### CLI

进入自己的项目目录并打开 PowerShell，然后执行：

powershell

自动换行复制

```powershell
codex
```

启动后随便发送一条消息，如果能够正常收到回复，则说明 Codex CLI 接入 DeepSeek API 成功。

![image-20261222183607763](./images/24.webp)
