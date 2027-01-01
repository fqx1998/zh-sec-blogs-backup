---
title: 一行代码物理致盲蓝队
author: Theme PaperMod
blog_name: EndlessParadox
blog_url: https://blog.endlessparadox.com/
source_url: https://blog.endlessparadox.com/posts/202404/%E4%B8%80%E8%A1%8C%E4%BB%A3%E7%A0%81%E7%89%A9%E7%90%86%E8%87%B4%E7%9B%B2%E8%93%9D%E9%98%9F
published_at: '2024-04-19'
archived_at: '2027-01-01'
category: 07-blueteam-defense
tags: []
summary: 昨天我在学习反调试，参考https://anti-debug.checkpoint.com/techniques/interactive.html这个大佬写的，这是一个窗口切换代码 BOOL Switch() { HDESK
  hNewDesktop = CreateDesktopA( "test", NULL, NUL...
license: 版权归原作者所有
content_hash: sha256:0ec01830207b123483ae02e8f8b86beafb64e1a60424a3d08887b60883a7f292
---

> **原文标题**：一行代码物理致盲蓝队
> **作者 / 博客**：Theme PaperMod（[EndlessParadox](https://blog.endlessparadox.com/)）
> **原文链接**：<https://blog.endlessparadox.com/posts/202404/%E4%B8%80%E8%A1%8C%E4%BB%A3%E7%A0%81%E7%89%A9%E7%90%86%E8%87%B4%E7%9B%B2%E8%93%9D%E9%98%9F>
> **发布日期**：2024-04-19 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

昨天我在学习反调试，参考https://anti-debug.checkpoint.com/techniques/interactive.html这个大佬写的，这是一个窗口切换代码

```c
BOOL Switch()
{
    HDESK hNewDesktop = CreateDesktopA(
        "test",
        NULL,
        NULL,
        0,
        DESKTOP_CREATEWINDOW | DESKTOP_WRITEOBJECTS | DESKTOP_SWITCHDESKTOP,
        NULL);
    if (!hNewDesktop)
        return FALSE;

    return SwitchDesktop(hNewDesktop);
}
```

编译之后以运行，整个物理机就gg了，全白屏，为了演示效果大概像这样，不知道为什么虚拟机是黑的，不过效果都一样：

![](./images/01.webp)

据我所知，一旦进入这种窗口切换模式，外面的蓝队想返回桌面变得近乎不可能，虽然后台的程序一切正常，不过除非危机关头，差一点到核心内网，要擦除工具后门遗留的数据等等，不要使用。

### 排查思考

目前来说只有重启系统才能恢复到正常，不过有些APT勒索组织要是把这玩意加入进启动项，那就是噩梦的开始了，物理机一般用F8可以进入安全启动模式，安全启动模式只会加载系统核心的组件，方便我们排查这类恶意的程序，但是虚拟机似乎没有很好的办法进入安全启动模式，按照官方文档F8依然没办法进去，一般我们要登陆进去才能去启动安全模式，但是登陆进去瞬间黑屏的话非常难受

### 其他可能都方法

一般企业可能有下方执行命令的系统，可以直接下发命令去删除这类启动项计划任务，或者这台虚拟机不止一个账户，用其他账户登陆也可能不受影响，也直接利用135、445端口的那种横向技巧也能登陆进来，不过现在就3389开着多似乎也不是一个好主意。。。。

### 完

![](./images/02.webp)
