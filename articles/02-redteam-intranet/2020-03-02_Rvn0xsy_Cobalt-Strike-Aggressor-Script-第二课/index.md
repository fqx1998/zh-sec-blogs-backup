---
title: Cobalt Strike Aggressor Script （第二课）
author: Rvn0xsy
blog_name: 倾旋的博客
blog_url: https://payloads.online/
source_url: https://payloads.online/archivers/2020-03-02/5
published_at: '2020-03-02'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: '基础菜单 以popup当做修饰符号的函数体是菜单，一般是Cobalt Strike的菜单栏； 先构建一个简单的菜单： popup event_say { item("&Say", { # 函数体 }); separator();
  #分割线 } 一个菜单可以有多个item，也就是多个元素，元素中可以写动作代码，也可以写函...'
license: 版权归原作者所有
content_hash: sha256:be88755cc9502ecfb3e5e0cc06604d3bf571428eb7fa138356509d636b460474
---

> **原文标题**：Cobalt Strike Aggressor Script （第二课）
> **作者 / 博客**：Rvn0xsy（[倾旋的博客](https://payloads.online/)）
> **原文链接**：<https://payloads.online/archivers/2020-03-02/5>
> **发布日期**：2020-03-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2020.03.02·
倾旋

[![](./images/01.webp)](https://images.payloads.online/928c40c2-4f5f-11ec-83fc-00d861bf4abb.png)

## 基础菜单

以popup当做修饰符号的函数体是菜单，一般是Cobalt Strike的菜单栏；

先构建一个简单的菜单：

```
popup event_say {
        item("&Say", {
           # 函数体
        });
        separator(); #分割线
}
```

一个菜单可以有多个item，也就是多个元素，元素中可以写动作代码，也可以写函数。

```
popup event_say {
        item("&Say", {
            say();
        });
        separator();
}
```

紧接着还有一个重要的菜单函数：`menubar("Event-Say", "event_say");`

第一个参数是菜单名称，第二个是函数名称，这个函数通过参数将菜单名称与函数名绑定起来。

[![2020-03-01-11-43-30](./images/02.webp)](https://images.payloads.online/92da6cd4-4f5f-11ec-9f1d-00d861bf4abb.png)

## 日志函数

通过elog函数可以打印事件日志：

```
elog("something ...");
```

[![2020-03-01-11-43-38](./images/03.webp)](https://images.payloads.online/93151ca8-4f5f-11ec-8a98-00d861bf4abb.png)

我们可以封装一个函数，名为say：

```
sub say {
	elog("\c3Hello Everyone!");
}
```

`\c`是Cobalt Strike的彩色样式开关，类似的还有其他颜色：

[![2020-03-01-11-43-47](./images/04.webp)](https://images.payloads.online/937309da-4f5f-11ec-86b9-00d861bf4abb.png)

执行结果：

[![2020-03-01-11-43-53](./images/05.webp)](https://images.payloads.online/93bef9bc-4f5f-11ec-b54d-00d861bf4abb.png)

## 对话框-输入

```
dialog("Hello", # 对话框标题-字符串
%(name => "tom"),  # 对话框输入项及默认值-hashes
&callback); # 对话框点击完成后的回调函数
```

这里我实现了一个输入框，并将输入框的值通过elog打印出来：

```
sub say {
	elog("\c3Hello ".$1."!"); # 日志打印
}

menubar("Event-Say", "event_say"); # 注册菜单

popup event_say {
        item("&Say", {
            dialog_show($dialog); # 展示对话框
        });
        separator(); # 分割线
}

sub callback {
	say($3['name']); # $1 为 dialog的引用 $2 按钮的名称 $3 对话框输入的值，hashes类型
}

$dialog = dialog("Hello", %(name => "tom"), &callback);
drow_text($dialog, "name", "YourName:  ");
dbutton_action($dialog, "Go");
```

dialog的手册：https://cobaltstrike.com/aggressor-script/functions.html#dialog

当点击 菜单项时，弹出对话框：

[![2020-03-01-11-44-03](./images/06.webp)](https://images.payloads.online/940884d8-4f5f-11ec-9437-00d861bf4abb.png)

[![2020-03-01-11-44-10](./images/07.webp)](https://images.payloads.online/9451dc00-4f5f-11ec-bcca-00d861bf4abb.png)

[←Cobalt Strike Aggressor Script （第一课）](https://payloads.online/archivers/2020-03-02/4/)[SQL Server注入 - STUFF与XML Path→](https://payloads.online/archivers/2020-03-02/3/)
