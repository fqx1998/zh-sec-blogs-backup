---
title: 记一次误操作删除了mysql容器以及后续的补救措施
author: 枫叶
blog_name: 枫叶
blog_url: https://blog.aqcoder.cn/
source_url: https://blog.aqcoder.cn/posts/acf7fe48
published_at: '2022-12-30'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Docker
summary: 前几天想配置一下mysql容器的载挂目录，查了下资料后也照着做了，删除容器，运行容器，一切就这么自然而然，唯独没有备份数据。直到两天后我登不上图床那一刻我才发现数据库没了！
license: 版权归原作者所有
content_hash: sha256:344a2f4487ea105632716dd65c5e83dd57ba9a4b9dd5592e485330fbd2393377
---

> **原文标题**：记一次误操作删除了mysql容器以及后续的补救措施
> **作者 / 博客**：枫叶（[枫叶](https://blog.aqcoder.cn/)）
> **原文链接**：<https://blog.aqcoder.cn/posts/acf7fe48>
> **发布日期**：2022-12-30 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 起因

前几天想配置一下mysql容器的载挂目录，查了下资料后也照着做了，删除容器，运行容器，一切就这么自然而然，唯独没有备份数据。直到两天后我登不上图床那一刻我才发现数据库没了！

## 补救

先看看[issues](https://github.com/lsky-org/lsky-pro/issues?page=2&q=%E6%95%B0%E6%8D%AE%E5%BA%93)有没有类似情况的，哦没有

找一下[掘金](https://juejin.cn/post/6960543146874765320)上的文章，和我的情况大抵相同，也是删除了容器，尝试了下，找到了被我的删除的数据卷：

```shell
cd /var/lib/docker/volumes
du -sh *
```

![volumes数据卷.png](./images/01.png)

寻找和删除时间相似且大小比较大的数据卷：

![寻找有价值的数据.png](./images/02.png)

最后锁定了af5开头的，后面照着操作新建一个目录，创建一个容器并载挂新建目录上，再将sf5开头的数据卷复制到新建目录上：

```shell
cp -r /var/lib/docker/volumes/af50bb0f2381c8051c125b0510f78a34fe2d60fa3d5a1e718f400a213c31a66b/_data/* ./
```

复制的时候一直提示覆盖，需要临时禁用别名：

```shell
unalias cp
```

最后用`docker exec -it xxx /bin/bash`命令进到容器，连接mysql后能找到`lsky`数据库，就是`show tables;`的时候提示没有权限。

![权限不足.png](./images/03.webp)

用命令`chown -R mysql:mysql /var/lin/mysql`加了权限后，查询数据时提示说表不存在：

![恢复失败.png](./images/04.webp)

后来我想到是不是应该将数据卷的拥有者和组一起复制进新建目录的，毕竟网上说改成`mysql`可能过时了，我也是兜兜转转了好久才明白权限的问题：

```shell
cp -rp /var/lib/docker/volumes/af50bb0f2381c8051c125b0510f78a34fe2d60fa3d5a1e718f400a213c31a66b/_data/* ./
```

`-p`选项是除复制文件的内容外，还把修改时间和访问权限也复制到新文件中。

最后查询数据成功：

![查询数据成功.png](./images/05.png)

用navicat导出了表结构和数据，重新导入了最新创建的mysql，登录图床成功：

![登录成功.png](./images/06.webp)

## 总结

删除容器前请再好好想想，有没有较为重要的数据没有备份好，特别是数据库方面的，一定要做好备份，毕竟数据无价。
