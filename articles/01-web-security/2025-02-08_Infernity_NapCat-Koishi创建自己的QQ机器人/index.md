---
title: NapCat+Koishi创建自己的QQ机器人
author: Infernity
blog_name: Infernity's Blog
blog_url: https://infernity.top/
source_url: https://infernity.top/2025/02/08/NapCat-Koishi%E5%88%9B%E5%BB%BA%E8%87%AA%E5%B7%B1%E7%9A%84QQ%E6%9C%BA%E5%99%A8%E4%BA%BA
published_at: '2025-02-08'
archived_at: '2026-12-28'
category: 01-web-security
tags:
- other
summary: https://github.com/NapNeko/NapCatQQ 首先下载napcat，在releases页面下载win64无头的。 解压到一个文件夹后，打开NapCatWinBootMain.exe 然后在控制台会有这样一句
  102-07 12:24:18 [info] [NapCat] [WebUi] Web...
license: 版权归原作者所有
content_hash: sha256:73e1bac23ccda4921553fd49d4ee5ccac5ab7daa375d33fe7a029bfd9f7d85b5
---

> **原文标题**：NapCat+Koishi创建自己的QQ机器人
> **作者 / 博客**：Infernity（[Infernity's Blog](https://infernity.top/)）
> **原文链接**：<https://infernity.top/2025/02/08/NapCat-Koishi%E5%88%9B%E5%BB%BA%E8%87%AA%E5%B7%B1%E7%9A%84QQ%E6%9C%BA%E5%99%A8%E4%BA%BA>
> **发布日期**：2025-02-08 ｜ **归档日期**：2026-12-28
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

<https://github.com/NapNeko/NapCatQQ>

首先下载napcat，在releases页面下载win64无头的。

![image1](./images/01.webp)

解压到一个文件夹后，打开NapCatWinBootMain.exe

然后在控制台会有这样一句

```apache
02-07 12:24:18 [info] [NapCat] [WebUi] WebUi Local Panel Url: http://127.0.0.1:6099/webui?token=xxxx
```

这是webUI，进去之后输入token，然后扫码登录你创建的用来做QQ机器人的账号。

![image2](./images/02.webp)

进来就是这个样子。

然后再网络配置一栏，新建一个HTTP Server，token可以任意输入

![image3](./images/03.webp)

然后就可以在接口调试->http调试里来测试api了。这里的token是刚刚http server设置的token，比如来获取一下我大号的账号信息：

![image4](./images/04.webp)

![image5](./images/05.webp)

可以看到成功获取，一样的，在python里也可以使用api，比如这里发一条消息：

```python
import requests
import time

url = "http://127.0.0.1:3000"
token = "xxxx"
headers = {"Authorization": f"Bearer {token}"}
json = {
  "user_id": "1366400792",
  "message": [
  {
    "type": "text",
    "data": {
      "text": time.ctime()
    }
  }
]
}
requests.post(url+"/send_private_msg", json=json, headers=headers)
```

![image6](./images/06.webp)

是可以成功发送的。

## 接入Koishi框架

官方文档：<https://napneko.github.io/use/integration>

写的很详细了，这里不在赘述。

然后可以开启自动对话：

![image7](./images/07.webp)

## 图形化编写插件(命令)

在插件市场搜索blockly，这是一个可视化编程插件，可以很轻松地编写自己的插件。安装完成后记得启用。

配套b站教程：<https://www.bilibili.com/video/BV1uG4y1U7YG/?vd_source=cd1ee3d9c8c623012da5b159695424ee>

这里写个echo，然后返回echo后面的内容：

![image8](./images/08.webp)

编写完之后点击左下角编译插件，然后启用插件。然后来看看效果：

![image9](./images/09.webp)

## 搓代码编写插件

图形化就是垃圾，不如写代码一根

首先在电脑上装个yarn命令，github上有

<https://github.com/yarnpkg/yarn/releases/tag/v1.22.22>

然后运行`yarn install koishi`，然后在这个目录，`C:\Program Files\Koishi\koishi-app`运行`yarn install`，等全部安装好了，就可以运行`yarn setup [name]`，name是你自己的插件名字，我们假设你创建了一个叫 `example` 的插件。那么，你将看到下面的目录结构：

root

├── external

│ └── example

│ ├── src

│ │ └── index.ts

│ └── package.json

├── koishi.yml

└── package.json

然后你就可以在你自己的index.tx编写自己的插件了！

详细的指令开发，请查阅官方文档：

<https://koishi.chat/zh-CN/guide/basic/command.html>
