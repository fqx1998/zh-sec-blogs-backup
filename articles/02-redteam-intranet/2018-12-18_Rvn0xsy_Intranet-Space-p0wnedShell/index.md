---
title: Intranet Space - p0wnedShell
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2018-12-18/2
published_at: '2018-12-18'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: 0x00 p0wnedShell p0wnedShell is an offensive PowerShell Runspace Post Exploitation host application written in C#
  that does not rely on powershell.exe but runs...
license: 版权归原作者所有
content_hash: sha256:27ec28ea46b14c37005e6708f5d58628aab89bf25f3a3647863e972d98bdb8c6
---

> **原文标题**：Intranet Space - p0wnedShell
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2018-12-18/2>
> **发布日期**：2018-12-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2018.12.18·
倾旋

## 0x00 p0wnedShell

p0wnedShell is an offensive PowerShell Runspace Post Exploitation host application written in C# that does not rely on powershell.exe but runs PowerShell commands and functions within a PowerShell run space environment (.NET). It has a lot of offensive PowerShell modules and binaries included making the process of Post Exploitation easier.

Github : <https://github.com/Cn33liz/p0wnedShell>

## 0x01 p0wnedShell 功能

- PowerSploit Invoke-Shellcode
- PowerSploit Invoke-ReflectivePEInjection
- PowerSploit Invoke-Mimikatz
- PowerSploit Invoke-TokenManipulation
- PowerSploit PowerUp
- PowerSploit PowerView
- HarmJ0y’s Invoke-Psexec
- Besimorhino’s PowerCat
- Nishang Invoke-PsUACme
- Nishang Invoke-Encode
- Nishang Get-PassHashes
- Nishang Invoke-CredentialsPhish
- Nishang Port-Scan
- Nishang Copy-VSS
- Kevin Robertson Invoke-Inveigh
- Kevin Robertson Tater
- FuzzySecurity Invoke-MS16-032

## 0x02 编译

```c#
public static bool AutoMasq = true;

public static string masqBinary = @"C:\Windows\Notepad.exe";
```

如果AutoMasq为false，则不会进行进程注入，若为true，则会进行进程注入，伪装成C:\Windows\Notepad.exe.

需要Microsoft Visual Studio编译。

## 0x03 Let’s Try!

[![try](./images/01.webp)](https://images.payloads.online/3ea11d48-4f5f-11ec-a1dd-00d861bf4abb.jpg)

随便选择一个：13

[![try](./images/02.webp)](https://images.payloads.online/3eedd76e-4f5f-11ec-8055-00d861bf4abb.jpg)

会自动生成一个msf设置实例，根据提示设置一个监听器就好，最后按回车，就能获得会话。

[![try](./images/03.webp)](https://images.payloads.online/3f317e1a-4f5f-11ec-929b-00d861bf4abb.jpg)

## 0x04 总结

这个工具的优点就是加载powershell的行为不容易被AV查杀，但是编码只编码了一次，可能会被静态扫描到。

可以加一些反沙箱的功能，防止被传入云端。

还有一点就是不支持bypass uac，需要手动实现。

[←Intranet Space - Dns Tunneling](https://payloads.online/archivers/2018-12-18/6/)[Intranet Space - Empire→](https://payloads.online/archivers/2018-12-18/1/)
