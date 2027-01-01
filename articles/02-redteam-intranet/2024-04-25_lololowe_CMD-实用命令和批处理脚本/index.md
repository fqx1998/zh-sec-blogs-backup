---
title: CMD 实用命令和批处理脚本
author: lololowe
blog_name: lololowe的博客
blog_url: https://blog.lololowe.com/
source_url: https://blog.lololowe.com/posts/f153
published_at: '2024-04-25'
archived_at: '2027-01-02'
category: 02-redteam-intranet
tags:
- Windows
- CMD
- lololowe
- 计算机网络
- 渗透测试
- 网络安全
summary: 推荐个 CMD 命令补全工具 clink：https://github.com/chrisant996/clink 1. 批处理文件自动请求UAC权限将以下代码写在批处理开头以实现运行时自动请求UAC权限： 123456789@echo
  offif not "%1"=="
license: 版权归原作者所有
content_hash: sha256:46413bb4e9d7b46e09c450f06f271273cd98c4affe2e6bc73548bdac2444c2c1
---

> **原文标题**：CMD 实用命令和批处理脚本
> **作者 / 博客**：lololowe（[lololowe的博客](https://blog.lololowe.com/)）
> **原文链接**：<https://blog.lololowe.com/posts/f153>
> **发布日期**：2024-04-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[环境配置](/categories/%E7%8E%AF%E5%A2%83%E9%85%8D%E7%BD%AE/)[Windows](/tags/Windows/)[CMD](/tags/CMD/)lololowe2024-04-252026-11-18

推荐个 CMD 命令补全工具 clink：<https://github.com/chrisant996/clink>

### 1. 批处理文件自动请求UAC权限

将以下代码写在批处理开头以实现运行时[自动请求UAC权限](/go.html?url=aHR0cHM6Ly9zdGFja292ZXJmbG93LmNvbS9xdWVzdGlvbnMvMTg5NDk2Ny9ob3ctdG8tcmVxdWVzdC1hZG1pbmlzdHJhdG9yLWFjY2Vzcy1pbnNpZGUtYS1jbWQtZmlsZQ)：

```cmd
@echo off
if not "%1"=="am_admin" (
    powershell -Command "Start-Process -Verb RunAs -FilePath '%0' -ArgumentList 'am_admin'"
    exit /b
)

:: 业务逻辑代码写在下面

pause
```

### 2. 禁用UAC

```cmd
reg add "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v "ConsentPromptBehaviorAdmin" /t reg_dword /d 0 /F

reg add "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v "EnableLUA" /t reg_dword /d 0 /F

reg add "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System" /v "PromptOnSecureDesktop" /t reg_dword /d 0 /F
```

### 3. 打开文件资源管理器时打开此电脑

```cmd
REG ADD "HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v LaunchTo /t REG_DWORD /d 1 /f
```

### 4. 开启文件扩展名显示

```cmd
reg add HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced /v HideFileExt /t REG_DWORD /d 0 /f
```

### 5. 开启”显示隐藏的文件、文件夹和驱动器”

```cmd
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v Hidden /t REG_DWORD /d 1 /f
```

### 6. 开启任务栏时钟精确到秒

```cmd
reg add "HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v ShowSecondsInSystemClock /t REG_DWORD /d 1 /f
```

### 7. 隐藏资源管理器的快速访问

```cmd
reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer" /v HubMode /t REG_DWORD /d 1 /f
taskkill /f /im explorer.exe & explorer.exe
```

### 8. 关闭”隐藏受保护的操作系统文件

```cmd
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v ShowSuperHidden /t REG_DWORD /d 1 /f
```

### 9. 关闭Windows 10安全中心”实时保护”:

```cmd
REG ADD "HKLM\SOFTWARE\Policies\Microsoft\Windows Defender\Real-Time Protection" /v DisableRealtimeMonitoring /t REG_DWORD /d 1 /f
```

### 10. 开启Windows 10安全中心”实时保护”

```cmd
REG DELETE "HKLM\SOFTWARE\Policies\Microsoft\Windows Defender\Real-Time Protection" /v DisableRealtimeMonitoring /f
```

### 11. 启用剪贴板历史记录:

```cmd
cmd /c "REG ADD HKEY_CURRENT_USER\Software\Microsoft\Clipboard /v "EnableClipboardHistory" /t REG_DWORD /d 1"
```

### 12. 开启 RDP 服务

```cmd
REG ADD HKLM\SYSTEM\CurrentControlSet\Control\Terminal" "Server /v fDenyTSConnections /t REG_DWORD /d 00000000 /f
```

### 13. 防火墙放行 RDP 流量

```cmd
netsh advfirewall firewall add rule name="Allow Remote Desktop" action=allow dir=in protocol=TCP localport=3389
```

### 14. 关闭防火墙

```cmd
netsh advfirewall set allprofiles state off
```

### 15. 查看防火墙状态

```cmd
netsh advfirewall show allprofiles
```

### 16. 开启移动热点

```cmd
powershell -ExecutionPolicy Bypass "$connectionProfile = [Windows.Networking.Connectivity.NetworkInformation,Windows.Networking.Connectivity,ContentType=WindowsRuntime]::GetInternetConnectionProfile(); $tetheringManager = [Windows.Networking.NetworkOperators.NetworkOperatorTetheringManager,Windows.Networking.NetworkOperators,ContentType=WindowsRuntime]::CreateFromConnectionProfile($connectionProfile); $tetheringManager.StartTetheringAsync();"
```

### 17. 修改Windows暂停更新时间为5000天

简洁版：

```cmd
reg add “HKLM\SOFTWARE\Microsoft\WindowsUpdate\UX\Settings” /v “FlightSettingsMaxPauseDays” /t REG_DWORD /d “5000” /f
```

实用版：

```cmd
@echo off
setlocal enabledelayedexpansion
title Windows 更新暂停限制修改工具

:: ================= 自动请求管理员权限 =================
:check_Permissions
    net session >nul 2>&1
    if %errorLevel% == 0 (
        goto :ADMIN_START
    ) else (
        echo 正在请求管理员权限...
        powershell -Command "Start-Process '%~0' -Verb RunAs"
        exit /b
    )
:ADMIN_START
:: ======================================================

:MENU
cls
echo ========================================
echo       Windows 更新暂停时间修改工具
echo ========================================
echo.
echo  [1] 开启自定义暂停 (设置为 5000 天)
echo  [2] 恢复系统默认 (清除自定义限制)
echo  [3] 立即打开 "Windows 更新" 设置页面
echo  [4] 退出
echo.
set /p choice=请输入选项 [1-4]:

if "%choice%"=="1" goto ENABLE
if "%choice%"=="2" goto DISABLE
if "%choice%"=="3" goto OPEN_SETTING
if "%choice%"=="4" exit
goto MENU

:ENABLE
echo.
echo 正在写入注册表...
reg add "HKLM\SOFTWARE\Microsoft\WindowsUpdate\UX\Settings" /v "FlightSettingsMaxPauseDays" /t REG_DWORD /d "5000" /f >nul 2>&1
if %errorLevel% equ 0 (
    echo [成功] 已将最大暂停时间修改为 5000 天。
    echo [提示] 修改后，请手动进入设置页面选择具体的暂停日期。
) else (
    echo [失败] 写入注册表时出错。
)
pause
goto MENU

:DISABLE
echo.
echo 正在恢复默认设置...
reg delete "HKLM\SOFTWARE\Microsoft\WindowsUpdate\UX\Settings" /v "FlightSettingsMaxPauseDays" /f >nul 2>&1
if %errorLevel% equ 0 (
    echo [成功] 已恢复系统默认限制。
) else (
    echo [提示] 注册表项不存在或已是默认状态。
)
pause
goto MENU

:OPEN_SETTING
echo.
echo 正在启动 Windows 更新设置...
start ms-settings:windowsupdate
echo [完成] 请在打开的窗口中操作。
timeout /t 2 >nul
goto MENU
```

### 18. DISM 修复系统映像

```cmd
:: 快速检查系统映像是否被损坏，并且这个损坏是否可以被修复
DISM.exe /Online /Cleanup-image /Checkhealth

:: 深度扫描系统映像，检查是否存在损坏的组件
DISM.exe /Online /Cleanup-image /Scanhealth

:: 自动修复找到的系统映像中的损坏组件
DISM.exe /Online /Cleanup-image /Restorehealth
```

### 19. 去除快捷方式小箭头

```cmd
:; 去除小箭头
reg add "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\Shell Icons" /v 29 /d "%systemroot%\system32\imageres.dll,197" /t reg_sz /f
taskkill /f /im explorer.exe
attrib -s -r -h "%userprofile%\AppData\Local\iconcache.db"
del "%userprofile%\AppData\Local\iconcache.db" /f /q
start explorer
pause

:: 恢复小箭头
reg delete "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\Shell Icons" /v 29 /f
taskkill /f /im explorer.exe
attrib -s -r -h "%userprofile%\AppData\Local\iconcache.db"
del "%userprofile%\AppData\Local\iconcache.db" /f /q
start explorer
pause
```

### 20. 切换投影模式

```cmd
DisplaySwitch [1-4]

:: 1 = /仅电脑屏幕
:: 2 = /复制
:: 3 =  /扩展
:: 4 =  仅第二屏幕
```

### 21. 删除Chrome被托管状态

> 官方说明：[https://support.google.com/chrome/a/answer/9844476?hl=zh-Hans#zippy=%2Cwindows](/go.html?url=aHR0cHM6Ly9zdXBwb3J0Lmdvb2dsZS5jb20vY2hyb21lL2EvYW5zd2VyLzk4NDQ0NzY_aGw9emgtSGFucyN6aXBweT0lMkN3aW5kb3dz)

```cmd
:: 删除注册表项
reg delete "HKEY_CURRENT_USER\Software\Google\Chrome" /f
reg delete "HKEY_CURRENT_USER\Software\Policies\Google\Chrome" /f
reg delete "HKEY_LOCAL_MACHINE\Software\Google\Chrome" /f
reg delete "HKEY_LOCAL_MACHINE\Software\Policies\Google\Chrome" /f
reg delete "HKEY_LOCAL_MACHINE\Software\Policies\Google\Update" /f
reg delete "HKEY_LOCAL_MACHINE\Software\WOW6432Node\Google\Enrollment" /f

:: 在注册表项中删除名为 CloudManagementEnrollmentToken 的值
reg delete "HKEY_LOCAL_MACHINE\Software\WOW6432Node\Google\Update\ClientState\{430FD4D0-B729-4F61-AA34-91526481799D}" /v CloudManagementEnrollmentToken /f

:: 删除 Google 更新写入缓存的云政策的目录
rmdir /s /q "%ProgramFiles(x86)%\Google\Policies"
```

### 22. 允许/禁止被Ping

```cmd
:: 禁止被Ping
netsh advfirewall firewall add rule name="禁止入站的IPv4回显请求" protocol=icmpv4:8,any dir=in action=block

:: 允许被Ping
netsh advfirewall firewall delete rule name="禁止入站的IPv4回显请求"
netsh advfirewall firewall add rule name="允许入站的IPv4回显请求" protocol=icmpv4:8,any dir=in action=allow
```

### 23. 家庭版W11激活本地组策略编辑器

新建`.bat`批处理文件，复制以下内容，保存后以管理员身份运行：

```cmd
@echo off
pushd "%~dp0"
dir /b C:\Windows\servicing\Packages\Microsoft-Windows-GroupPolicy-ClientExtensions-Package~3*.mum >List.txt
dir /b C:\Windows\servicing\Packages\Microsoft-Windows-GroupPolicy-ClientTools-Package~3*.mum >>List.txt
for /f %%i in ('findstr /i . List.txt 2^>nul') do dism /online /norestart /add-package:"C:\Windows\servicing\Packages\%%i"
gpedit.msc
pause
```

### 24. 清除图标缓存

解决快捷方式等图标显示空白的问题：

```cmd
dir "%localappdata%\Iconcache.db" /A:H
powershell Remove-Item -Path "%localappdata%\IconCache.db" -Force
taskkill /F /IM explorer.exe & start explorer.exe
```

### 25. 屏幕打印网络信息

平时打开vmware的windows虚拟机时，做的第一件事就是打开cmd敲`ipconfig`查看IP地址，然后再到物理机上访问虚拟机的相关服务。但这样就略微繁琐，其实可以直接新建一个`.bat`文件，填入以下内容，以后直接双击运行即可打印网络信息：

```cmd
@echo off
powershell ipconfig /all
pause
```

### 26. 停用Windows 11的Defender

首先到Windows Defender中关闭所有防护功能，然后新建`.reg`文件，内容如下：

```bat
Windows Registry Editor Version 5.00

; 关闭 Microsoft Defender

[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender]
"DisableAntiSpyware"=dword:00000001
"DisableRealtimeMonitoring"=dword:00000001
"DisableAntiVirus"=dword:00000001
"DisableSpecialRunningModes"=dword:00000001
"DisableRoutinelyTakingAction"=dword:00000001
"ServiceKeepAlive"=dword:00000001

[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Real-Time Protection]
"DisableBehaviorMonitoring"=dword:00000001
"DisableOnAccessProtection"=dword:00000001
"DisableRealtimeMonitoring"=dword:00000001
"DisableScanOnRealtimeEnable"=dword:00000001

[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Signature Updates]
"ForceUpdateFromMU"=dword:00000001

[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Spynet]
"DisableBlockAtFirstSeen"=dword:00000001
```

双击运行即可关闭Windows 11的Defender，无需重启：

![alt text](./images/01.webp)

并且任务管理器中的[Antimalware Service Executable](https://github.com/B-r-a-v-e-9/Disable-Antimalware-Executable)服务也会被禁用。

如果需要重新开启，则要再次修改`.reg`文件中的内容如下：

```c
Windows Registry Editor Version 5.00

; 删除 Microsoft Defender 相关设置

[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender]
"DisableAntiSpyware"=-
"DisableRealtimeMonitoring"=-
"DisableAntiVirus"=-
"DisableSpecialRunningModes"=-
"DisableRoutinelyTakingAction"=-
"ServiceKeepAlive"=-

[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Real-Time Protection]
"DisableBehaviorMonitoring"=-
"DisableOnAccessProtection"=-
"DisableRealtimeMonitoring"=-
"DisableScanOnRealtimeEnable"=-

[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Signature Updates]
"ForceUpdateFromMU"=-

[HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows Defender\Spynet]
"DisableBlockAtFirstSeen"=-
```

保存并运行即可重新开启Windows 11的Defender。

> 如果需要彻底删除Windows Defender，推荐参考此项目：<https://github.com/ionuttbara/windows-defender-remover>

### 27. 允许空密码登录本机RDP服务

```cmd
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Lsa" /v LimitBlankPasswordUse /t REG_DWORD /d 0 /f
```

### 28. 循环杀死程序

安装了奥创中心的华硕电脑在升级OBS时，由于asus_framework.exe进程占用OBS的文件，会出现一下警告:

```
OBS files are being used by the following applications
ASUS NodeJS Web Framework
Please close these applications to continue setup.
```

终止asus_framework.exe进程后又会立即启动，会导致OBS升级失败，虽然可以在进程管理器中不停的手动终止asus_framework.exe进程，但这样太麻烦了，因此可新建一个批处理脚本，循环kill掉asus_framework.exe进程，脚本如下：

```cmd
@echo off
chcp 65001 >nul

if not "%1"=="am_admin" (
    powershell -Command "Start-Process -Verb RunAs -FilePath '%~f0' -ArgumentList 'am_admin'"
    exit /b
)

:loop
tasklist | findstr /i asus_framework.exe >nul
if %errorlevel%==0 (
    echo 正在杀死 asus_framework.exe 进程...
    taskkill /f /im asus_framework.exe >nul
) else (
    echo 未检测到 asus_framework.exe 进程。
)
ping -n 2 -w 300 0.0.0.1 >nul
goto loop
```

### 29. 下载文件

使用Windows原生命令下载远程文件:

```cmd
:: certutil容易被ban
certutil -urlcache -f https://files.lololowe.com/calc.exe calc.exe
curl https://files.lololowe.com/calc.exe -o calc.exe
powershell -c "invoke-webrequest -uri https://files.lololowe.com/calc.exe -outfile calc.exe"
bitsadmin /rawreturn /transfer getfile http://www.haiyangtop.cn/calc.exe %CD%\calc.exe
```

新建一个`download.js`文件，代码如下：

```js
var s = WScript.Arguments;var g=new ActiveXObject("ADODB.Stream");var x = new ActiveXObject("Microsoft.XMLHTTP");x.Open ("GET",s(0).toLowerCase(),0);x.Send();g.Mode=3;g.Type=1;g.Open();g.Write(x.ResponseBody);g.SaveToFile (s(1).toLowerCase(),2);
```

运行下载:

```cmd
cscript download.js https://files.lololowe.com/calc.exe calc.exe
```

### 30. 关闭 Chrome 右上角“有新版可用”提示

```cmd
reg add "HKLM\SOFTWARE\Policies\Google\Chrome" /v AutoUpdateCheckPeriodMinutes /t REG_DWORD /d 0 /f
```

以上操作会导致Chrome变为托管状态(由组织管理)，如果需要恢复，则执行以下命令：

```cmd
reg delete "HKLM\SOFTWARE\Policies\Google\Chrome" /v AutoUpdateCheckPeriodMinutes /f
```

### 31. 禁用传递优化

防止后台偷跑流量：

```cmd
reg add "HKLM\SYSTEM\CurrentControlSet\Services\DoSvc" /v Start /t REG_DWORD /d 4 /f
```

[引用地址

![favicon](https://blog.csdn.net/favicon.ico)

完全禁用传递优化服务

CSDN](/go.html?url=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3FxXzQyMzcyNTM3L2FydGljbGUvZGV0YWlscy8xMzA5MTQxNzI)

### 32. 修改本机MTU值

管理员权限运行CMD，执行以下命令将MTU值修改为1492（PPPOE拨号推荐实用1492）：

```cmd
netsh interface ipv4 set subinterface "WLAN" mtu=1492 store=persistent
netsh interface ipv4 show subinterfaces
```

[引用地址

![favicon](./images/02.webp)

什么是MTU值？MTU值要设置成多少？

知乎](/go.html?url=aHR0cHM6Ly96aHVhbmxhbi56aGlodS5jb20vcC8xNDQ3NTM5ODk2MQ)

如何使用ping命令测试当前网络的MTU值？

以太网的默认MTU值为1500字节，1500字节包含了20字节IP头和8字节ICMP头，因此ICMP数据部分可为1472（1500-8-20）字节。可以使用以下命令测试：

```cmd
ping qq.com -f -l 1472
```

![alt text](./images/03.webp)

需要分片，说明MTU值小于1500字节，可以尝试逐渐减小数据部分的大小，直到不需要分片为止。

但是由于当前网络为PPPoE拨号，因此MTU中还包含了PPPoE头的8字节，所以ICMP数据部分可设置为1464（1500-8-20-8）字节：

```cmd
ping qq.com -f -l 1464
```

![alt text](./images/04.webp)

不需要分片，说明MTU值为1492字节，可以将本机MTU值设置为1492字节。

### 33. win11右键菜单恢复win10风格

Win11切换经典右键菜单：

```cmd
reg add "HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32" /f /ve
taskkill /f /im explorer.exe & start explorer.exe
```

Win11恢复回新右键菜单：

```cmd
reg delete "HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}" /f
taskkill /f /im explorer.exe & start explorer.exe
```

### 34. mrs文件转txt

```cmd
@echo off
setlocal EnableDelayedExpansion

:: ================== 配置区 ==================
:: mihomo.exe 下载：https://github.com/MetaCubeX/mihomo/releases
:: mihomo.exe 的位置
set MIHOMO=mihomo.exe
:: 如果不在当前目录，示例：
:: set MIHOMO=C:\tools\mihomo\mihomo.exe

:: =============================================

if "%~1"=="" (
    echo.
    echo 使用方法:
    echo   %~nx0  文件名.mrs
    echo   例如:
    echo     %~nx0  fakeip-filter.mrs
    echo     %~nx0  cn.mrs
    echo.
    echo 支持 domain 和 ipcidr 两种类型
    echo.
    pause
    exit /b 1
)

set "INPUT=%~1"
set "OUTPUT=%~dpn1.txt"

if not exist "%INPUT%" (
    echo 错误：文件 "%INPUT%" 不存在
    pause
    exit /b 1
)

if not exist "%MIHOMO%" (
    echo 错误：找不到 mihomo.exe
    echo 请把 mihomo.exe 放到当前目录，或修改脚本中的 MIHOMO 变量
    pause
    exit /b 1
)

echo.
echo 正在转换的文件: %INPUT%
echo 输出将生成:     %OUTPUT%
echo.

echo 请选择规则类型 (behavior):
echo   1 = domain     （域名规则，例如 fakeip-filter.mrs、google.mrs）
echo   2 = ipcidr     （IP/CIDR 规则，例如 cn.mrs、geoip 相关的）
echo.
set /p CHOICE=请输入 1 或 2 并按回车:

if "!CHOICE!"=="1" (
    set BEHAVIOR=domain
) else if "!CHOICE!"=="2" (
    set BEHAVIOR=ipcidr
) else (
    echo.
    echo 错误：请输入 1 或 2
    pause
    exit /b 1
)

echo.
echo 选择的类型: !BEHAVIOR!
echo 正在执行转换...
echo.

"%MIHOMO%" convert-ruleset !BEHAVIOR! mrs "%INPUT%" "%OUTPUT%"

if errorlevel 1 (
    echo.
    echo ┌──────────────────────────────────────────────┐
    echo │               转换失败！                     │
    echo └──────────────────────────────────────────────┘
    echo 可能的原因：
    echo  1. mihomo 版本太旧 （建议 v1.18.7 或更高）
    echo  2. 选择了错误的 behavior 类型
    echo  3. .mrs 文件损坏或不是有效的规则集
    echo.
    echo 建议：
    echo  - 如果是域名规则，请选 1
    echo  - 如果是 IP/CIDR 规则，请选 2
    echo  - 可以尝试另一个类型再跑一次
    echo.
    pause
    exit /b 1
)

echo.
echo ┌──────────────────────────────────────────────┐
echo │              转换成功！                      │
echo └──────────────────────────────────────────────┘
echo 输出文件：%OUTPUT%
echo.
pause
```

### 35. 允许映射网络驱动器为webdav

```cmd
:: 允许webdav使用基本认证
reg add "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\WebClient\Parameters" /v "BasicAuthLevel" /t REG_DWORD /d 2 /f

:: 允许webdav上传大于50MB的文件
reg add "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\WebClient\Parameters" /v "FileSizeLimitInBytes" /t REG_DWORD /d 4294967295 /f

:: 设置webclient服务为自动启动
sc config WebClient start= auto
sc qc WebClient

:: 重启webclient服务
net stop webclient && net start webclient
```

### 36. 修复win11切换窗口后自动实用中文输入法bug

创建RestartCtfmon.cmd文件并加入任务计划程序，每次登录时自动运行以下命令即可修复win11切换窗口后自动使用中文输入法的bug：

```cmd
:: 重启ctfmon.exe进程
taskkill /f /im ctfmon.exe & start ctfmon.exe
```

方法来自知乎评论区：[https://zhuanlan.zhihu.com/p/1920615781705704498](/go.html?url=aHR0cHM6Ly96aHVhbmxhbi56aGlodS5jb20vcC8xOTIwNjE1NzgxNzA1NzA0NDk4)

### 37. 解决无法开启移动热点

保存为clean-hotspot.ps1运行即可，脚本会自动检测并清理所有匹配的无线虚拟适配器，之后再手动开启热点即可。

```powershell
# 直接获取所有匹配名称的设备，不加任何状态或在线过滤
$devices = Get-PnpDevice | Where-Object { $_.FriendlyName -like "*Wi-Fi Direct Virtual Adapter*" }

if ($devices) {
    Write-Host "检测到以下虚拟适配器，准备开始清理..." -ForegroundColor Cyan

    foreach ($dev in $devices) {
        Write-Host "正在卸载: $($dev.FriendlyName) (ID: $($dev.InstanceId))" -ForegroundColor Yellow
        # 强制移除设备
        pnputil /remove-device $dev.InstanceId /force
    }

    Write-Host "正在重新扫描硬件改动..." -ForegroundColor Cyan
    pnputil /scan-devices

    # 尝试刷新热点服务状态
    Get-Service "icssvc" -ErrorAction SilentlyContinue | Restart-Service -Force

    Write-Host "清理完成！" -ForegroundColor Green
} else {
    Write-Host "依然未发现匹配项，请尝试在管理员权限下运行 Get-PnpDevice 确认名称是否完全一致。" -ForegroundColor Red
}
```

### 38. 自动安装CA证书

将指定的证书文件自动安装到 Windows 系统的“受信任的根证书颁发机构”存储区中，替换`CERT_FILE`为实际的证书文件路径后运行即可：

```cmd
@echo off

set CERT_FILE="替换为实际的证书文件路径"

certutil -addstore -user -f "Root" %CERT_FILE%

if %errorlevel% neq 0 (
    echo Certificate installation failed.
) else (
    echo Certificate successfully installed.
)

pause
```

### 39. 禁用智能多宿主名称解析

防止DNS泄露：

```cmd
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows NT\DNSClient" /v DisableSmartNameResolution /t REG_DWORD /d 1 /f
ipconfig /flushdns
```

### 40. 禁用开始菜单搜索框的网页建议

```cmd
reg add "HKCU\Software\Policies\Microsoft\Windows\Explorer" /v DisableSearchBoxSuggestions /t REG_DWORD /d 1 /f
taskkill /f /im explorer.exe >nul 2>&1
start explorer.exe
```

### 41. 开关自动隐藏任务栏

![alt text](./images/05.webp)

用cmd运行。

开启：

```cmd
powershell -NoProfile -Command "$p='HKCU:SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\StuckRects3'; $v=(Get-ItemProperty -Path $p).Settings; $v[8]=3; Set-ItemProperty -Path $p -Name Settings -Value $v; Stop-Process -f -ProcessName explorer"
```

关闭：

```cmd
powershell -NoProfile -Command "$p='HKCU:SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\StuckRects3'; $v=(Get-ItemProperty -Path $p).Settings; $v[8]=2; Set-ItemProperty -Path $p -Name Settings -Value $v; Stop-Process -f -ProcessName explorer"
```

### 42. 运行窗口显示历史记录

修复Windows运行窗口(Win+R)不显示历史记录：

```cmd
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced" /v "Start_TrackProgs" /t REG_DWORD /d 1 /f
```

网页教程：[https://iknow.lenovo.com.cn/detail/201516](/go.html?url=aHR0cHM6Ly9pa25vdy5sZW5vdm8uY29tLmNuL2RldGFpbC8yMDE1MTY)
