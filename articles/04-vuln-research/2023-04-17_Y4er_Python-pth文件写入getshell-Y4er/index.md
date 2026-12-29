---
title: Python pth文件写入getshell | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/python-pth-file-write-getshell
published_at: '2023-04-17'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- python
- RCE
summary: python的site模块支持"Site-specific configuration hook"的功能，这个功能点本身是用来将特定路径加入模块搜索路径。该模块在初始化期间自动导入。
license: 版权归原作者所有
content_hash: sha256:47c31ad1185798741233cce0ed35756b8b6e0a941e8e15d60303ccf6e147e243
---

> **原文标题**：Python pth文件写入getshell | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/python-pth-file-write-getshell>
> **发布日期**：2023-04-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# Python pth文件写入getshell

python的site模块支持"Site-specific configuration hook"的功能，这个功能点本身是用来将特定路径加入模块搜索路径。该模块在初始化期间自动导入。

Y4er2023年4月17日1 分钟阅读

[#python](/tags/python/)[#RCE](/tags/RCE/)

<https://www.sonarsource.com/blog/pretalx-vulnerabilities-how-to-get-accepted-at-every-conference/>

在这篇文章中学到的，记一下。

python的site模块支持”Site-specific configuration hook”的功能，这个功能点本身是用来将特定路径加入模块搜索路径。该模块在初始化期间自动导入。

![image.png](./images/01.webp)

`sys.prefix`和`sys.exec_prefix`在`C:/Python`，那么创建路径为`C:\Python\Lib\site-packages\1.pth`的pth文件，然后其内容为

```
c:/windows/temp/
```

那么在新的python进程中，temp路径将被添加到sys.path中

![image.png](./images/02.webp)

在site.py的实现中，有这么一段

```python
for n, line in enumerate(f):
    if line.startswith("#"):
        continue
    if line.strip() == "":
        continue
    try:
        if line.startswith(("import ", "import\t")):
            exec(line)
            continue
        line = line.rstrip()
        dir, dircase = makepath(sitedir, line)
        if not dircase in known_paths and os.path.exists(dir):
            sys.path.append(dir)
            known_paths.add(dircase)
```

当pth文件内容以`import` 或者`import\t`开头时，会执行这一行。

那么当pth文件内容为

```python
import os;os.system("calc")
```

新启动python进程则会执行calc命令。

![image.png](./images/03.webp)

本地测试执行notepad时`os.system`会卡死python进程，最好用`os.popen`或者subprocess执行

文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。

[← 上一篇**MessagePack-CSharp Typeless Mode Deserialization RCE**](/posts/messagepack-csharp-typeless-mode-deserialization-rce/)

[下一篇 →**VMware vROPS RCE of java bean**](/posts/vmware-vrops-rce-of-java-bean/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年5月26日2 分钟阅读

## [Moxa MXsecurity 硬编码认证绕过/SSH伪shell命令注入](/posts/mxsecurity-command-injection-and-hardcoded-credential/)

登录ssh 用admin用户登录只有一个cli程序，不是bash，需要挂载vmdk修改/etc/shadow文件，改掉user1用户的密码。

[#bypass](/tags/bypass/)[#python](/tags/python/)[#jwt](/tags/jwt/)[#RCE](/tags/RCE/)

[→](/posts/mxsecurity-command-injection-and-hardcoded-credential/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年10月26日2 分钟阅读

## [Apache ActiveMQ RCE](/posts/apache-activemq-rce/)

这里可以调用任意类的一个string类型的有参公有构造函数，很容易想到ClassPathXmlApplicationContext。

[#ActiveMQ](/tags/ActiveMQ/)[#RCE](/tags/RCE/)

[→](/posts/apache-activemq-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年9月26日1 分钟阅读

## [CVE-2023-42793 JetBrains TeamCity 权限绕过](/posts/cve-2023-42793-jetbrains-teamcity-auth-bypass-rce/)

唯一作用就是从RequestInterceptors对象中拿到myPreHandlingDisabled字段值，然后移除掉//RPC2。

[#TeamCity](/tags/TeamCity/)[#JetBrains](/tags/JetBrains/)[#CVE](/tags/CVE/)[#RCE](/tags/RCE/)

[→](/posts/cve-2023-42793-jetbrains-teamcity-auth-bypass-rce/)
