---
title: 华硕奥创扫描wsl文件导致容器自启的解决方案 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/1774538188818
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 一直以来，发现开机wsl中俩个kali容器就会自启动，本来以为是docker desktop的问题，排查很久发现原来是司马华硕奥创的问题。。。 两个容器开机就是
license: 版权归原作者所有
content_hash: sha256:ca94943e79f4aacc30249988f9a49851b9c6168a6a4d0069c4181d997f2f70b1
---

> **原文标题**：华硕奥创扫描wsl文件导致容器自启的解决方案 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/1774538188818>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一直以来，发现开机wsl中俩个kali容器就会自启动，本来以为是docker desktop的问题，排查很久发现原来是司马华硕奥创的问题。。。

两个容器开机就是running状态，哪怕`wsl --shutdown`后也会自启动

```cmd
PS C:\Users\1> wsl -l -v
  NAME                   STATE           VERSION
* xxxxx                  Stopped         2
  xxxxxxxxx              Stopped         2
  docker-desktop         Stopped         2
  xxxx                   Running         2
  docker-desktop-data    Stopped         2
  kali                   Running         2
```

这两台机子都是装了kex图形化的，猜测可能是win上的相关vnc进程在访问wsl？

随后排除了kex的原因

亦或是文件资源管理器在访问wsl?

explore访问wsl容器中文件并不是挂载访问，而是通过linux文件系统访问的，故会启动容器，但这种情况很快也排除

监控一下访问wsl文件系统的进程，发现ArmouryCrate.UserSessionHelper.exe这个司马东西一直在扫我的wsl

![屏幕截图 2026-03-26 200531](https://oss.n0o0b.com/img/202603262246795.png)

尝试去阻止，司马奥创比司马tx ACE还司马，瞎几把扫，还关不掉，删了exe影响功能，网上有说给exe设置防火墙阻止访问UNC：\\wsl.localhost\，不过它不是网络访问的，是基于linux文件系统调用。\\wsl.localhost\又不是NTFS文件系统也没法设置ACL权限…

继续分析司马玩意加载的dll，发现加载了一堆，也不知道又是哪个司马dll发起的访问

![屏幕截图 2026-03-26 214333](https://oss.n0o0b.com/img/202603262300729.png)

试着删了几个dll杀进程监控进程访问发现依旧在扫，于是让伟大AI写个批量修改dll名的脚本

```ps1
param(
    [string]$BaseDir = "C:\Program Files\ASUS\ARMOURY CRATE Service",
    [string[]]$Targets = @(
        "UserExperienceImprovement\ArmouryCrate.UserExperienceImprovement.dll",
        "ThrottleMonitorPlugin\ArmouryCrate.MonitorPlugin.dll",
        "ThrottleMonitorPlugin\ArmouryCrate.ThrottlePlugin.dll",
        "AC_FDSPlugin\ArmouryCrate.AC_FDSPlugin.dll",
        "FeaturedPlugin\ArmouryCrate.FeaturedPlugin.dll"
    ),
    [switch]$KillHelper
)

$ErrorActionPreference = "Stop"

$stateFile = Join-Path $PSScriptRoot "disabled-dlls.json"

function Stop-ArmouryHelper {
    $names = @(
        "ArmouryCrate.UserSessionHelper",
        "ArmouryCrate.Service",
        "ArmourySocketServer"
    )

    foreach ($name in $names) {
        Get-Process -Name $name -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
    }
}

if ($KillHelper) {
    Stop-ArmouryHelper
    Start-Sleep -Seconds 1
}

$state = @()
if (Test-Path $stateFile) {
    try {
        $state = Get-Content $stateFile -Raw | ConvertFrom-Json
        if ($null -eq $state) { $state = @() }
    } catch {
        $state = @()
    }
}

$changed = @()

foreach ($rel in $Targets) {
    $src = Join-Path $BaseDir $rel
    $dst = "$src.disabled"

    if (Test-Path $dst) {
        Write-Host "[SKIP] Already disabled: $rel"
        continue
    }

    if (-not (Test-Path $src)) {
        Write-Warning "[MISS] Not found: $src"
        continue
    }

    Rename-Item -Path $src -NewName ([System.IO.Path]::GetFileName($dst))
    Write-Host "[OK] Disabled: $rel"

    $entry = [pscustomobject]@{
        original = $src
        disabled = $dst
        time     = (Get-Date).ToString("s")
    }

    $state = @($state) + $entry
    $changed += $entry
}

$state | ConvertTo-Json -Depth 4 | Set-Content -Path $stateFile -Encoding UTF8

Write-Host ""
Write-Host "Changed: $($changed.Count)"
Write-Host "State file: $stateFile"
```

把几个可能的dll全改名

```powershell
PS ProcessMonitor> .\disable-armoury-plugin.ps1 -KillHelper
[OK] Disabled: UserExperienceImprovement\ArmouryCrate.UserExperienceImprovement.dll
警告: [MISS] Not found: C:\Program Files\ASUS\ARMOURY CRATE
Service\ThrottleMonitorPlugin\ArmouryCrate.MonitorPlugin.dll
[OK] Disabled: ThrottleMonitorPlugin\ArmouryCrate.ThrottlePlugin.dll
[OK] Disabled: AC_FDSPlugin\ArmouryCrate.AC_FDSPlugin.dll
[OK] Disabled: FeaturedPlugin\ArmouryCrate.FeaturedPlugin.dll

Changed: 4
State file: F:\Blue_Team\tools\ProcessMonitor\disabled-dlls.json
```

然后杀进程重启

![image-20260326230902559](https://oss.n0o0b.com/img/202603262309615.png)

发现进程监控空空如也，扫描戛然而止

![image-20260326230924593](https://oss.n0o0b.com/img/202603262309647.png)

缩小一下范围发现罪魁祸首ArmouryCrate.AC_FDSPlugin.dll，缺失发现没啥影响，就不用分析patch了
