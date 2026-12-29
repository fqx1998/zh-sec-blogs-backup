---
title: vsphere8部署开箱即用win环境模板
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/8ac7.html
published_at: '2025-12-11'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 日常
- 运维
summary: 前言因工作需要，记录下vsphere8环境部署开箱即用windows系列环境可用于部署vcenter自定义虚机规范模板 server版本有手就行，ISO挂载正常安装完系统后关机，vcenter里右键转为模板即可 desktop版本win10
  挂载ISO到正常安装，一路下一步到直到OOBE界面，如图 在这个界面按shif...
license: 版权归原作者所有
content_hash: sha256:539b2576004c3e8a64b917de8693e20ae743d73d4f0c4e01293bbe5d18216151
---

> **原文标题**：vsphere8部署开箱即用win环境模板
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/8ac7.html>
> **发布日期**：2025-12-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

因工作需要，记录下vsphere8环境部署开箱即用windows系列环境可用于部署vcenter自定义虚机规范模板

# server版本

有手就行，ISO挂载正常安装完系统后关机，vcenter里右键转为模板即可

# desktop版本

## win10

1. 挂载ISO到正常安装，一路下一步到直到OOBE界面，如图

![image-20251211105714612](./images/01.webp)

在这个界面按shift+ctrl+f3进入审计（审核）模式

2. 审计模式里安装常用软件、补丁、vmtools、配置远程桌面，期间可以无限次重启，**不要**点sysprep弹窗的确定（嫌碍事的可以点取消）

![image-20251211110111467](./images/02.webp)

3. 下载OSOT工具扔审计模式的虚机里

<https://customerconnect.omnissa.com/downloads/info/slug/virtual_desktop_and_apps/os_optimization_tool/2506>

![image-20251211110023679](./images/03.webp)

4. 打开OSOT执行分析，优化选项按需配置【这一步操作前建议打个快照 后面部署失败可以节省时间】

![image-20251211110609311](./images/04.webp)

![image-20251211110624672](./images/05.webp)

5. 执行优化

![image-20251211110643231](./images/06.webp)

6. 执行完成

![image-20251211110834113](./images/07.webp)

7. 执行后提示可以拍快照后重启再次进入审计模式【也可以打个快照】
8. 再次打开OSOT，通用化，查看应答文件，启用编辑器，在OOBE节点添加

```xml
<SkipUserOOBE>true</SkipUserOOBE>
<SkipMachineOOBE>true</SkipMachineOOBE>
```

![image-20251211123343728](./images/08.webp)

然后保存，执行通用化

![image-20251211111421828](./images/09.webp)

9. 在这一步直接关机

![image-20251211112353991](./images/10.webp)

10. vcenter里转模板，套用虚拟机自定义规范，测试确认是否成功

![image-20251211123415955](./images/11.webp)

## WIN11免TPM安装

正常安装好win10进入操作系统**【非审计模式】**，然后挂载WIN11的ISO，进入**ISO内sources文件夹**，在这里开CMD，`setupprep.exe /product server`回车，**不**保留用户资料全新安装WIN11，然后安装好后进OOBE后，进审计模式，后续步骤参考WIN10

> 注意不要加`bypass`相关语句，否则会出问题

~~开机后需要手动执行OOBE操作，待探索自动化~~

已解决，自定义规范中管理员密码那里勾选登录2次，在执行通用化之前在`C:\ProgramData\Init\`写个批处理，内容如下

```bat
@echo off
setlocal EnableExtensions DisableDelayedExpansion

set "FlagDir=C:\ProgramData\Init"
set "FlagFile=%FlagDir%\console_reboot_done.flag"
set "LogFile=%FlagDir%\oobe_check.log"

if not exist "%FlagDir%" mkdir "%FlagDir%"

if exist "%FlagFile%" (
    exit /b 0
)

set "LoopCount=0"
call :Log "Script started (SYSTEM context). Version: Safe-Loop-Logoff-Final. Entering detection loop..."

:LoopCheck
set /a LoopCount+=1

qwinsta | find /i "defaultuser0" >nul
if not errorlevel 1 (
    call :Log "[Loop %LoopCount%] SAFETY WAIT: defaultuser0 session detected. Cleanup incomplete."
    goto :NextLoop
)

reg query "HKLM\SYSTEM\Setup" /v SystemSetupInProgress 2>nul | find /I "0x1" >nul
if not errorlevel 1 (
    call :Log "[Loop %LoopCount%] SAFETY WAIT: Registry SystemSetupInProgress=1."
    goto :NextLoop
)

tasklist /FI "IMAGENAME eq sysprep.exe" 2>nul | find /I "sysprep.exe" >nul
if not errorlevel 1 (
    call :Log "[Loop %LoopCount%] SAFETY WAIT: Sysprep.exe running."
    goto :NextLoop
)

tasklist /FI "IMAGENAME eq setup.exe" 2>nul | find /I "setup.exe" >nul
if not errorlevel 1 (
    call :Log "[Loop %LoopCount%] SAFETY WAIT: Setup.exe running."
    goto :NextLoop
)

set "IsRealOOBE=0"
set "OOBESource=None"

tasklist /FI "IMAGENAME eq CloudExperienceHostBroker.exe" 2>nul | find /I "CloudExperienceHost" >nul
if not errorlevel 1 (
    set "IsRealOOBE=1"
    set "OOBESource=CloudExp"
) else (
    tasklist /FI "IMAGENAME eq msoobe.exe" 2>nul | find /I "msoobe" >nul
    if not errorlevel 1 (
        set "IsRealOOBE=1"
        set "OOBESource=msoobe"
    )
)

if "%IsRealOOBE%"=="0" (
    call :Log "[Loop %LoopCount%] No active OOBE process detected. Waiting..."
    goto :NextLoop
)

call :Log "[Loop %LoopCount%] OOBE Phase Confirmed via %OOBESource%."

set "ConsoleActive=0"
set "RDPActive=0"

qwinsta >> "%LogFile%"

qwinsta | findstr /I "console" | findstr /I /C:"Active" /C:"活动" /C:"运行中" /C:"作用中" | findstr /I "administrator" >nul
if not errorlevel 1 (
    set "ConsoleActive=1"
)

qwinsta | findstr /I "rdp-tcp" | findstr /I /C:"Active" /C:"活动" /C:"运行中" /C:"作用中" >nul
if not errorlevel 1 (
    set "RDPActive=1"
)

if "%RDPActive%"=="1" (
    call :Log "[Loop %LoopCount%] SUCCESS: RDP Active detected. Marking flag and exiting."
    echo RDP Detected > "%FlagFile%"
    exit /b 0
)

if "%ConsoleActive%"=="1" (
    call :Log "[Loop %LoopCount%] INTERVENTION: Admin on Console. Checking stability before logoff..."

    timeout /t 10 /nobreak >nul

    qwinsta | find /i "defaultuser0" >nul
    if not errorlevel 1 (
        call :Log "[Loop %LoopCount%] ABORT LOGOFF: defaultuser0 detected. Looping back."
        goto :NextLoop
    )

    reg query "HKLM\SYSTEM\Setup" /v SystemSetupInProgress 2>nul | find /I "0x1" >nul
    if not errorlevel 1 (
        goto :NextLoop
    )

    tasklist /FI "IMAGENAME eq sysprep.exe" 2>nul | find /I "sysprep.exe" >nul
    if not errorlevel 1 (
        goto :NextLoop
    )

    qwinsta | findstr /I "console" | findstr /I /C:"Active" /C:"活动" /C:"运行中" /C:"作用中" | findstr /I "administrator" >nul
    if not errorlevel 1 (
        call :Log "[Loop %LoopCount%] EXECUTE: Logging off Console Administrator..."

        set "TargetSessionID="
        for /f "tokens=3" %%i in ('qwinsta ^| findstr /I "console" ^| findstr /I "administrator"') do set "TargetSessionID=%%i"

        if defined TargetSessionID (
             logoff %TargetSessionID%
             call :Log "Logoff command sent to Session %TargetSessionID%. Continuing loop..."
        ) else (
             call :Log "ERROR: Failed to parse Session ID."
        )
        goto :NextLoop

    ) else (
        call :Log "[Loop %LoopCount%] CANCELLED: Console user logged out during wait."
    )
)

:NextLoop
timeout /t 5 /nobreak >nul
goto :LoopCheck

:Log
echo %date% %time% - %~1 >> "%LogFile%"
exit /b
```

然后新增计划任务

```bash
schtasks /create /tn "OOBE_Console_Check" /tr "C:\ProgramData\Init\RebootIfConsoleOOBE.bat" /sc onstart /ru SYSTEM /rl HIGHEST /f
```

执行通用化，转模板，部署测试，大约自动注销5次触发Windows重启后就可以RDP连进来进行远程配置使用了

## 自定义规范

自用的自定义规范

![image-20251211124419264](./images/12.webp)

![image-20251211123848949](./images/13.webp)

![image-20251211124433382](./images/14.webp)

![image-20251211124444523](./images/15.webp)
