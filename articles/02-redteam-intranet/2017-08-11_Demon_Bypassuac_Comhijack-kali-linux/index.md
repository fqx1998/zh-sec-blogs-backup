---
title: Bypassuac_Comhijack ---kali linux
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/bypassuac-comhijack.html
published_at: '2017-08-11'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- windows
- ATT&CK
- Metasploit
summary: 前天看了一个国外大牛的视频，觉得很有意思。就决定和你们分享一下 https://www.youtube.com/watch?v=HNRrmfuTRCY https://securityonline.info/metasploit-add-com-class-id-hijack-method-bypassing-uac-...
license: 版权归原作者所有
content_hash: sha256:7f1648b16df71f7ede1005e8b334ba8b585ee542d9c84805ee5f77f528a446df
---

> **原文标题**：Bypassuac_Comhijack ---kali linux
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/bypassuac-comhijack.html>
> **发布日期**：2017-08-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前天看了一个国外大牛的视频，觉得很有意思。就决定和你们分享一下
 <https://www.youtube.com/watch?v=HNRrmfuTRCY>
 <https://securityonline.info/metasploit-add-com-class-id-hijack-method-bypassing-uac-windows-x86-x64-7810200820122016/>

## UAC

简称 用户帐户控制， UAC 是Windows Vista中引入了通过防止程序的管理权限，除非批准的用户提供额外的安全功能。以下是用户在尝试运行程序或访问需要许可的Windows的一部分时可能看到的UAC确认对话框的图片。

Metasploit模块
 <https://raw.githubusercontent.com/OJ/metasploit-framework/6ee5d83a157e7887c262ffa42b89ab061e7e8d8c/modules/exploits/windows/local/bypassuac_comhijack.rb>

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454208280.jpg)

该模块将通过在HKCU配置单元中创建COM处理程序注册表项来绕过Windows UAC。当加载某些高完整性流程时，将引用这些注册表项，从而导致加载用户控制的DLL的进程。这些DLL包含导致高级会话的有效载荷。有效负载调用后清除注册表项的修改。该模块需要有效负载的架构来匹配操作系统，但目前的低权限Meterpreter会话架构可能不同。如果在单独的进程中启动有效负载后指定EXE :: Custom，您的DLL应该调用ExitProcess（）。该模块通过目标上的cmd.exe调用目标二进制文件。因此，如果cmd.exe访问受到限制，则此模块将无法正常运行。

（以上引用大神文章）

## 视频演示：

1.下载bypassuac_comhijack.rb

```
 curl -o bypassuac_comhijack.rb https://raw.githubusercontent.com/OJ/metasploit-framework/6ee5d83a157e7887c262ffa42b89ab061e7e8d8c/modules/exploits/windows/local/bypassuac_comhijack.rb

```

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502438764029.jpg)

&nbsp;
&nbsp;
&nbsp;
2.将下载的bypassuac_comhijack.rb 剪贴到msf 中
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502438764029.jpg)

&nbsp;

3. 需要的到一个Meterprerter的会话

比如我这里使用我个人的脚本,第三个得到Meterprerter的会话。
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454345346.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454478100.jpg)

&nbsp;

3.使用bypassuac_comhijack
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454553056.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454631936.jpg)

&nbsp;
看到需要设置的是会话序列号，我这里设置 session 为 1，并且执行payload的时候，会报错，让我们看看需要更改的地方？
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454757164.jpg)

&nbsp;
因为目标虚拟机win10镜像本身是x64架构的，所以我们这里需要更改payload
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454854556.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454868195.jpg)

&nbsp;
并且更改端口

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502454885362.jpg)

&nbsp;
（PS:如果目标机是32位的话，不用更改PAYLOAD 只需更改端口即可）

4.得到session 2
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502455024735.jpg)

&nbsp;
这里可以看到 我getuid的时候 是demon 用户
当我getsystem的时候 ，得到了system权限。
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1502455140138.jpg)
