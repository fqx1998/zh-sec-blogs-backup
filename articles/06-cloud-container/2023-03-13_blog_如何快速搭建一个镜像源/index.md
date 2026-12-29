---
title: 如何快速搭建一个镜像源
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/03/%E5%A6%82%E4%BD%95%E5%BF%AB%E9%80%9F%E6%90%AD%E5%BB%BA%E4%B8%80%E4%B8%AA%E9%95%9C%E5%83%8F%E6%BA%90
published_at: '2023-03-13'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Linux
- 脚本
summary: 引言 其实不少开源镜像站给出了他们的开源代码，例如清华大学镜像管理器tunasync、中科大镜像Docker。…
license: 版权归原作者所有
content_hash: sha256:b68cb58279057879f5e4bd94823a4d07ee3497f1d98a327db63dc2dd84f789d0
---

> **原文标题**：如何快速搭建一个镜像源
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/03/%E5%A6%82%E4%BD%95%E5%BF%AB%E9%80%9F%E6%90%AD%E5%BB%BA%E4%B8%80%E4%B8%AA%E9%95%9C%E5%83%8F%E6%BA%90>
> **发布日期**：2023-03-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 引言

其实不少开源镜像站给出了他们的开源代码，例如[清华大学镜像管理器tunasync](https://github.com/tuna/tunasync)、[中科大镜像Docker](https://github.com/ustclug/ustcmirror-images)。
当时思考了很久，没有使用他们的代码，主要是认为，没什么必要，做一个简单的源没必要那么复杂，于是自己仿照着写了个Demo

### 实现

[Github-SZUmirrors](https://github.com/huangzheng2016/SZUmirrors)
暂时来说，我们使用的仓库只有少部分几个，同步方式较为单一，pypi为bandersnatch同步，其余系统软件源为rsync同步，这里借用了ustcmirror-images的rsync镜像，其实就是一句rsync指令和一些配置了
守护进程采用service实现，能够开机启动，也能查看状态
[![](./images/01.webp)](/wp-content/uploads/2023/03/wp_editor_md_09d79e1a9344a23b43e2d6429b80e5d0.jpg)
流程如下

```bash
service(守护进程)->python(分配进程)->docker(工作单元)
```

这里还需要加上一些前端，一些数据库之类的同步信息，不过作为demo已经足够了，剩下的需要的交给各位自己完善了
TODO：增加Docker反代

### 注意

1. bandersnatch同步python源时可以做一些设置，减小同步的大小（Python全部库同步下来要15T），下文范例为只同步100G以下包

```config
[plugins]
enabled =
    size_project_metadata
[size_project_metadata]
max_package_size = 100G
```

2. 要进行nginx调优，以提高负载量
   [Nginx调优可以参考此文档](https://www.cnblogs.com/zhichaoma/p/7989655.html)
   具体可以进行百度，唯一难以解决的问题时https中tls握手造成的高负载和高延迟（响应速度慢）情况。
   下图为对比
   [![](./images/02.webp)](/wp-content/uploads/2023/03/wp_editor_md_58879aac71ad033a99cac4afa62d23fd.jpg)
   [![](./images/03.webp)](/wp-content/uploads/2023/03/wp_editor_md_29cf3801f2c4554cf88139933f1b85af.jpg)
   效率上有将近十倍的区别，延迟也显著提升，不过好在公布在外网的时候https握手可以由转发机实现，并且可以一次握手传输多个包（链接复用？）
3. pypi可以给单独的域名指向pypi/web/simple方便访问，但是同时也要注意python只支持https形式访问
   虽然其他软件源http也行，但是https还是安全不少，性能却跟不上，也是恨头疼的一件事
