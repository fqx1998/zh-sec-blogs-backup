---
title: 一加12 刷氧OS 14 (Oneplus 12 convert oxygenOS)
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/aa3f.html
published_at: '2024-02-29'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- 日常
summary: 前提条件： 1. 氧OS刷机包 大侠阿木网盘 https://yun.daxiaamu.com/OnePlus_Roms/%E4%B8%80%E5%8A%A0OnePlus%2012/%E6%B0%A7OS%20CPH2581_14.0.0.404(EX01)%20A.57_GLO/
  1. `adb`套件https:/...
license: 版权归原作者所有
content_hash: sha256:f60c60010d1e551c66eb3e59bfedc5c8a6e5649b40cfd491a8033013cacec477
---

> **原文标题**：一加12 刷氧OS 14 (Oneplus 12 convert oxygenOS)
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/aa3f.html>
> **发布日期**：2024-02-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 前提条件：
>
> ```
> 1. 氧OS刷机包 大侠阿木网盘 https://yun.daxiaamu.com/OnePlus_Roms/%E4%B8%80%E5%8A%A0OnePlus%2012/%E6%B0%A7OS%20CPH2581_14.0.0.404(EX01)%20A.57_GLO/
> 1. `adb`套件https://yun.daxiaamu.com/files/Tool/adb%E5%92%8Cfastboot%E5%B7%A5%E5%85%B7/
> 1. `payload.bin` 解包工具https://github.com/ssut/payload-dumper-go
> 1. 一加驱动和`fastboot`驱动https://yun.daxiaamu.com/files/Tool/adb%E5%92%8Cfastboot%E9%A9%B1%E5%8A%A8/
> 1. 电脑+手机
> ```

# 步骤

## 1. 解锁OEM+BL锁

1. 设置->关于本机->版本信息->版本号敲几次进开发者
2. 设置->其他设置->开发者选项->OEM解锁和USB调试勾上
3. 手机连电脑，允许USB调试
4. `cmd`进入`adb`目录，`adb devices`有设备后执行`adb reboot bootloader`，同目录执行`fastboot flashing unlock`，然后音量上下选`unlock`，电源确认**这一步会清空所有资料 做好备份**
5. 手机重启后快速设置下，参考1、2、3步骤，然后关机，关机状态下按电源+音量下进`fastboot`

## 2.刷氧OS

1. 氧OS刷机包解压后找到`Payload.bin`，复制到一个随便目录
2. 用`payload.bin`解包工具提取到任意目录
3. 上一步提取的文件复制到`FTH`目录（需新建），附录脚本同级目录下新建`bin\FTH`文件夹，`adb`套件所有复制到这里，此时目录结构类似如下

   > X.bat【脚本】
   >
   > FTH【目录】
   >
   > bin【目录】
   >
   > |—-FTH【目录】
4. 复制附录脚本代码保存到和FTH同级目录下，命名为任意文件名`.bat`
5. 运行脚本

## 附录

脚本

```bat
@echo off
color 4f
title FTH PHONE 1902
echo.**********************************************************************
echo.
echo.            Oneplus 12 - convert from Color OS to Oxygen OS
echo.                     Script by FTH PHONE 1902
echo.
@echo off

cd %~dp0
set fastboot=bin\FTH\fastboot.exe
if not exist "%fastboot%" echo "%fastboot%" not found. & pause & exit /B 1
set file=vendor_boot
echo.************************      START FLASH     ************************
echo.  *******************      REBOOT FASTBOOTD     *******************
"%fastboot%" -aa
"%fastboot%" reboot fastboot
pause
for %%G in (FTH\*.img) do (
    echo FTH flashing %%~nG
    "%fastboot%" flash "%%~nG" "%%G"
)
echo.********************** FTH FLASHING **************************
if exist FTH\%file%.zip (
    echo.
    "C:\Program Files\WinRAR\WinRAR.exe" x -p%password% FTH\%file%.zip FTH\
    echo. ****************** WELLCOME TO FTH *********************
    "%fastboot%" flash %file% FTH\%file%.img
    echo.  *********************** FASTBOOT AGAIN ***************************
    del /f /q FTH\%file%.img
)
pause
"%fastboot%" reboot fastboot
echo.**************************** FOMAT DATA ******************************
pause
"%fastboot%" -w
"%fastboot%" reboot
echo.**********************************************************************
echo.
echo.
echo.
echo.
echo.
echo.
echo.
echo.**********************************************************************
echo.  Select ENGLISH
echo. FOMAT DATA - ENTER CODE
pause
exit
```
