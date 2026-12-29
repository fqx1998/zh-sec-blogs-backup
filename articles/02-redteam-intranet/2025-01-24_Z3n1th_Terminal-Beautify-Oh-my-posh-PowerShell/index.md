---
title: Terminal Beautify (Oh-my-posh && PowerShell)
author: Z3n1th
blog_name: Z3n1th Blog
blog_url: https://z3n1th1.com/
source_url: https://z3n1th1.com/2025/01/terminal-beautify-oh-my-posh-powershell
published_at: '2025-01-24'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Miscellaneous
summary: Z3n1th blog
license: 版权归原作者所有
content_hash: sha256:08f5a1592f8a10ff9423fdeff811c63e8847a97f1acc65fdfa4114a39df67cef
---

> **原文标题**：Terminal Beautify (Oh-my-posh && PowerShell)
> **作者 / 博客**：Z3n1th（[Z3n1th Blog](https://z3n1th1.com/)）
> **原文链接**：<https://z3n1th1.com/2025/01/terminal-beautify-oh-my-posh-powershell>
> **发布日期**：2025-01-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文首要遵循就是颜值即生产力的个人喜好😋

## PowerShell

当前 windows 自带的 PowerShell 版本实在是过于古老于是可以先更新一下 PowerShell 的版本,可以在 github release 找到最新版本,这里我直接用 winget 更新

```powershell
winget install --id Microsoft.Powershell --source winget
```

然后接下来我们需要把新版本的 PowerShell 令他默认开启,我是直接在 Windows Terminal 里面把自带的旧版本的配置文件删掉并且直接改成新的 PowerShell 就行

## Oh-my-posh

以前就用的 oh-my-posh,但是因为重装之后没了于是重新装一个并换个主题和字体,官方文档地址

<https://ohmyposh.dev/docs>

### Installation

我直接用 winget 的下载而已

```powershell
winget install JanDeDobbeleer.OhMyPosh -s winget
```

然后下载之后需要添加环境变量,默认的路径为 `C:\Users\xxx\AppData\Local\Programs\oh-my-posh\bin`,于是可以用命令行或者手动添加环境变量

```powershell
$env:Path += "C:\Users\Z3n1th\AppData\Local\Programs\oh-my-posh\bin" #只对当前对话作用

[System.Environment]::SetEnvironmentVariable('Path', $env:Path + ';C:\Users\Z3n1th\AppData\Local\Programs\oh-my-posh\bin', [System.EnvironmentVariableTarget]::Machine)
#需要分号来隔开,直接添加到系统变量而不是用户变量
```

关于 oh-my-posh 的更新则可以

```powershell
winget upgrade JanDeDobbeleer.OhMyPosh -s winget
```

### Fonts

关于字体的话这里直接建议用 [Nerd Fonts](https://www.nerdfonts.com/) 的然后我个人选择的是 JetBrains Mono 的,因为也可以避免遇到在终端中遇到特殊符号和表情显示不出来的问题,关于字体后面的 Mono NL Propo 的详细区别可以看下面的这篇文章

<https://www.cnblogs.com/Undefined443/p/17957490/FontPostfix>

我这里简单的写几个

- **PL**:专为 Powerline 符号设计,适合需要显示 Powerline 符号的终端或编辑器环境。
- **Mono**:等宽字体,无连字,适合代码编辑和终端等需要精准对齐的场景。
- **Pro**:比例字体,适合设计和文档编辑等需要美观排版的环境。

### Customize

安装字体和 oh-my-posh 后需要修改配置文件脚本,此文件类似于 `~/.zshrc` 会在启动 PowerShell 的时候自动执行,我们要用它引入 oh-my-posh 模块(如果下面命令报错那需要先去创建配置文件,使用 notepad 打开时即使没有该配置文件会在 `C:\Users\xxx\Documents\WindowsPowerShell` 下生成一个 `Microsoft.PowerShell\_profile.ps1`,这个问题也可能是 PowerShell 阻止运行本地脚本。将 PowerShell 设置为仅要求使用 `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine` 对远程脚本进行签名就可)

```powershell
notepad $Profile
. $PROFILE #使配置文件生效

New-Item -Path $PROFILE -Type File -Force #创造配置文件
```

然后配置文件内容这里给出示例

```powershell
oh-my-posh init pwsh --config $env:POSH_THEMES_PATH\kali.omp.json | Invoke-Expression # 设置主题为kali

Set-PSReadLineOption -PredictionSource History # 设置预测文本来源为历史记录

Set-PSReadlineKeyHandler -Key Tab -Function Complete # 设置 Tab 键补全
Set-PSReadLineKeyHandler -Key "Ctrl+d" -Function MenuComplete # 设置 Ctrl+d 为菜单补全和 Intellisense
Set-PSReadLineKeyHandler -Key "Ctrl+z" -Function Undo # 设置 Ctrl+z 为撤销

Set-PSReadLineKeyHandler -Key UpArrow -ScriptBlock {
[Microsoft.PowerShell.PSConsoleReadLine]::HistorySearchBackward()
[Microsoft.PowerShell.PSConsoleReadLine]::EndOfLine()
} # 设置向上键为后向搜索历史记录，并将光标移动到行尾

Set-PSReadLineKeyHandler -Key DownArrow -ScriptBlock {
[Microsoft.PowerShell.PSConsoleReadLine]::HistorySearchForward()
[Microsoft.PowerShell.PSConsoleReadLine]::EndOfLine()
} # 设置向下键为前向搜索历史纪录，并将光标移动到行尾
```

#### Plugins

##### PSReadLine

关于上面示例提到的 [PSReadLine](https://github.com/PowerShell/PSReadLine) 是有关命令的补全的,我们需要先下载该组件然后再在 PROFILE 文件里面进行修改

```powershell
Install-Module PSReadLine #the latest stable version
Install-Module PSReadLine -AllowPrerelease -Force #the latest prerelease version
```

本文参考了 [GZTime](https://github.com/GZTimeWalker) 师傅和 [zysgmzb](https://github.com/zysgmzb) 师傅的文章链接

<https://blog.gzti.me/posts/2021/ab4aad48/index.html>

<https://zysgmzb.club/index.php/archives/171>
