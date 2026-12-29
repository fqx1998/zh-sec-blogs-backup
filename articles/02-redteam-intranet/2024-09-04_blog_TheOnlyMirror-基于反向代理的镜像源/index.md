---
title: 【TheOnlyMirror】基于反向代理的镜像源
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2024/09/%E3%80%90theonlymirror%E3%80%91%E5%9F%BA%E4%BA%8E%E5%8F%8D%E5%90%91%E4%BB%A3%E7%90%86%E7%9A%84%E9%95%9C%E5%83%8F%E6%BA%90
published_at: '2024-09-04'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Golang
- MISC
- Web
- 工具
- 渗透
summary: 最近在写项目，发现我要下载的东西怎么啥都被GFW了（github源码和发布文件/docker镜像/go工具链等…
license: 版权归原作者所有
content_hash: sha256:b93510648e1e58de0fc0ab84fa274bef328fd2fd88c861dfdf773cedb8e83470
---

> **原文标题**：【TheOnlyMirror】基于反向代理的镜像源
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2024/09/%E3%80%90theonlymirror%E3%80%91%E5%9F%BA%E4%BA%8E%E5%8F%8D%E5%90%91%E4%BB%A3%E7%90%86%E7%9A%84%E9%95%9C%E5%83%8F%E6%BA%90>
> **发布日期**：2024-09-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在写项目，发现我要下载的东西怎么啥都被GFW了（github源码和发布文件/docker镜像/go工具链等）
镜像源没有，加速站没有，仅存几个可用的被边写边封，后来决定自己写了个反向代理的镜像站供工程使用
正文有提供给读者测试的一个小站，也可以用作小型生产环境，我自己已经完全依赖自己的镜像源了，尽可能维持稳定吧，要是炸了我服务SLA也炸了

## 项目地址

https://github.com/huangzheng2016/TheOnlyMirror
既然镜像源太占空间，那为什么不能用反代源呢！
但加速代理域名那么多，为什么不尝试用同一个域名，代理所有的镜像源呢？
原理为不同应用请求镜像源时的UA/PATH/HOST/HEADER会有相应的特征，从而确定请求的镜像源。
如果采用Docker+Nginx反代方式部署，请务必打开HTTP/2支持

## 使用教程

镜像源地址：https://mirrors.0e7.cn

```shell
# Docker 换源
tee /etc/docker/daemon.json <<-'EOF'
{
  "registry-mirrors": ["https://mirrors.0e7.cn"]
}
EOF

# Linux 换源，仅作参考
sed -i "s/http.kali.org/mirrors.0e7.cn/g" /etc/apt/sources.list

# Python 换源
pip config set global.index-url https://mirrors.0e7.cn
pip install -i https://mirrors.0e7.cn -r requirements.txt

# Golang 换源
$ export GO111MODULE=on
$ export GOPROXY=https://mirrors.0e7.cn

# Node 换源
npm config set registry https://mirrors.0e7.cn

# 代理下载 github 文件
curl -O https://mirrors.0e7.cn/github.com/huangzheng2016/TheOnlyMirror/archive/master.zip
wget https://mirrors.0e7.cn/raw.githubusercontent.com/huangzheng2016/TheOnlyMirror/main/README.md
```
